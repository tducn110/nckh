"""Section 5 — Image Segmentation with SUP (Step-by-Step Pipeline & Ablations).

Reproduces and audits Chen & Shiu (2007) Section 5 on real images from the
Berkeley Segmentation Dataset (BSDS300/BSDS500):
  - Primary image: bsds_143090.jpg (coastal rock island, water, sky — close to Fig. 3)
  - Secondary image: bsds_295087.jpg (natural rock arch, tree, blue sky)

Produces 4 stage-by-stage figures:
  - fig04a_stage1_rgb_yuv_features.png     : RGB -> YUV decomposition & (x/3, y/3) scale analysis
  - fig04b_stage2_sup_iterative_evolution.png : SUP evolution over iterations t=0,1,3,7,15,final
  - fig04c_stage3_param_ablation_and_metric.png : (r, lam) grid, L1 vs L2, and K-means comparison
  - fig04d_stage4_cluster_regions_and_second_image.png : Recolored segments, cluster maps & edges on both BSDS images
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from baselines import kmeans_lloyd  # noqa: E402
from sup import run_sup  # noqa: E402


# Standard ITU-R BT.601 RGB <-> YUV conversion on 8-bit [0, 255] scale.
def rgb_to_yuv(rgb: np.ndarray) -> np.ndarray:
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    Y = 0.299 * R + 0.587 * G + 0.114 * B
    U = -0.14713 * R - 0.28886 * G + 0.436 * B
    V = 0.615 * R - 0.51499 * G - 0.10001 * B
    return np.stack([Y, U, V], axis=-1)


def yuv_to_rgb(yuv: np.ndarray) -> np.ndarray:
    Y, U, V = yuv[..., 0], yuv[..., 1], yuv[..., 2]
    R = Y + 1.13983 * V
    G = Y - 0.39465 * U - 0.58060 * V
    B = Y + 2.03211 * U
    return np.clip(np.stack([R, G, B], axis=-1), 0.0, 255.0)


def load_bsds_image(path: Path, size: tuple[int, int] = (96, 64)) -> np.ndarray:
    """Load RGB image as float64 array of shape (H, W, 3) in [0, 255]."""
    img = Image.open(path).convert("RGB").resize(size, Image.Resampling.LANCZOS)
    return np.asarray(img, dtype=np.float64)


def build_pixel_features(rgb: np.ndarray, xy_scale: float = 3.0) -> tuple[np.ndarray, np.ndarray]:
    """Construct Section 5 5D feature vectors: (x / 3, y / 3, Y, U, V)."""
    H, W, _ = rgb.shape
    yuv = rgb_to_yuv(rgb)
    yy, xx = np.mgrid[0:H, 0:W]
    feats = np.column_stack(
        [
            (xx / xy_scale).ravel(),
            (yy / xy_scale).ravel(),
            yuv[..., 0].ravel(),
            yuv[..., 1].ravel(),
            yuv[..., 2].ravel(),
        ]
    )
    return feats, yuv


def features_to_rgb_image(feats: np.ndarray, H: int, W: int) -> np.ndarray:
    yuv_flat = feats[:, 2:5].reshape(H, W, 3)
    return yuv_to_rgb(yuv_flat) / 255.0


def label_map_to_rgb(label_map: np.ndarray) -> np.ndarray:
    """Color discrete cluster IDs with a deterministic distinct palette + 1px dark edges."""
    rng = np.random.default_rng(7)
    n_lbl = int(label_map.max()) + 1
    # Use tab20 for the 20 largest clusters, muted random colors for smaller clusters
    tab20 = plt.cm.tab20(np.linspace(0, 1, 20))[:, :3]
    palette = np.zeros((max(n_lbl, 20), 3), dtype=np.float64)
    palette[:20] = tab20
    if n_lbl > 20:
        palette[20:n_lbl] = rng.uniform(0.25, 0.85, size=(n_lbl - 20, 3))
    colored = palette[label_map]
    # 1-pixel right/bottom boundary only (crisp thin contours)
    edge = np.zeros_like(label_map, dtype=bool)
    edge[:-1, :] |= label_map[:-1, :] != label_map[1:, :]
    edge[:, :-1] |= label_map[:, :-1] != label_map[:, 1:]
    colored[edge] = colored[edge] * 0.25
    return colored


def main() -> None:
    data_dir = ROOT / "data"
    fig_dir = ROOT / "figures"
    fig_dir.mkdir(exist_ok=True)

    img1_path = data_dir / "bsds_143090.jpg"
    img2_path = data_dir / "bsds_295087.jpg"
    assert img1_path.exists() and img2_path.exists(), "BSDS500 images missing in data/."

    # Use 96x64 (exact 3:2 BSDS aspect ratio, N = 6,144 pixels) for fast exact sparse SUP.
    rgb1 = load_bsds_image(img1_path, size=(96, 64))
    rgb2 = load_bsds_image(img2_path, size=(96, 64))
    H, W, _ = rgb1.shape

    feats1, yuv1 = build_pixel_features(rgb1, xy_scale=3.0)
    feats2, yuv2 = build_pixel_features(rgb2, xy_scale=3.0)

    # ------------------------------------------------------------------
    # Stage 1 Figure: RGB -> YUV decomposition & feature scale check
    # ------------------------------------------------------------------
    orig_full = np.asarray(Image.open(img1_path).convert("RGB"), dtype=np.float64)
    full_H, full_W, _ = orig_full.shape
    full_yuv = rgb_to_yuv(orig_full)
    full_yy, full_xx = np.mgrid[0:full_H, 0:full_W]

    stds_raw = [
        float(full_xx.std()),
        float(full_yy.std()),
        float(full_yuv[..., 0].std()),
        float(full_yuv[..., 1].std()),
        float(full_yuv[..., 2].std()),
    ]
    stds_scaled = [
        float((full_xx / 3.0).std()),
        float((full_yy / 3.0).std()),
        float(full_yuv[..., 0].std()),
        float(full_yuv[..., 1].std()),
        float(full_yuv[..., 2].std()),
    ]

    fig, axes = plt.subplots(1, 5, figsize=(17.5, 3.6))
    axes[0].imshow(rgb1 / 255.0)
    axes[0].set_title(f"(a) Original RGB\nBSDS 143090 ({W}×{H})", fontsize=9.8)
    axes[0].axis("off")

    axes[1].imshow(yuv1[..., 0], cmap="gray", vmin=0, vmax=255)
    axes[1].set_title(f"(b) Y (Luma)\nrange [{yuv1[...,0].min():.0f}, {yuv1[...,0].max():.0f}]", fontsize=9.8)
    axes[1].axis("off")

    axes[2].imshow(yuv1[..., 1], cmap="coolwarm", vmin=-112, vmax=112)
    axes[2].set_title(f"(c) U (Chroma-B)\nrange [{yuv1[...,1].min():.0f}, {yuv1[...,1].max():.0f}]", fontsize=9.8)
    axes[2].axis("off")

    axes[3].imshow(yuv1[..., 2], cmap="coolwarm", vmin=-157, vmax=157)
    axes[3].set_title(f"(d) V (Chroma-R)\nrange [{yuv1[...,2].min():.0f}, {yuv1[...,2].max():.0f}]", fontsize=9.8)
    axes[3].axis("off")

    ax = axes[4]
    names = ["x", "y", "Y", "U", "V"]
    idx = np.arange(5)
    w_bar = 0.36
    ax.bar(idx - w_bar / 2, stds_raw, width=w_bar, color="#888888", label="Raw (481×321)")
    ax.bar(idx + w_bar / 2, stds_scaled, width=w_bar, color="#1f77b4", label="Scaled (x/3, y/3)")
    ax.set_xticks(idx)
    ax.set_xticklabels(names)
    ax.set_ylabel("Std dev (8-bit scale)")
    ax.set_title("(e) Why Scale x, y by 1/3?\nMatches std(x/3,y/3) ≈ std(Y)", fontsize=9.5)
    ax.legend(fontsize=7.8, loc="upper right")
    ax.grid(True, axis="y", linestyle=":", alpha=0.4)

    fig.suptitle("Section 5, Stage 1 — Pixel Feature Representation: (x/3, y/3, Y, U, V)", fontsize=12.5, y=1.04)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig04a_stage1_rgb_yuv_features.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Stage 2 & 3 Runs: Literal paper (r=5, lam=15), Swapped (r=15, lam=5),
    # Macro (r=18, lam=15), L2 comparison, and K-means comparison
    # ------------------------------------------------------------------
    configs = [
        ("paper_literal_r5_lam15_L1", 5.0, 15.0, "manhattan", True),
        ("swapped_r15_lam5_L1", 15.0, 5.0, "manhattan", False),
        ("macro_r18_lam15_L1", 18.0, 15.0, "manhattan", True),
        ("macro_r18_lam15_L2", 18.0, 15.0, "euclidean", False),
    ]

    run_outputs: dict[str, dict] = {}
    results_obj = {}

    for key, r_val, lam_val, metric, rec_hist in configs:
        t0 = time.perf_counter()
        res = run_sup(
            feats1,
            r=r_val,
            lam=lam_val,
            metric=metric,
            tol=0.05,
            max_iter=65,
            merge_tol=1.0,
            record_history=rec_hist,
            use_sparse=True,
        )
        dt = round(time.perf_counter() - t0, 2)
        results_obj[key] = res
        run_outputs[key] = {
            "r": r_val,
            "lam": lam_val,
            "metric": metric,
            "n_iter": res.n_iter,
            "converged": res.converged,
            "n_clusters": res.n_clusters,
            "top5_cluster_sizes": res.counts[:5].tolist(),
            "elapsed_sec": dt,
        }
        print(f"Ran {key}: iters={res.n_iter}, K={res.n_clusters}, conv={res.converged} ({dt}s)")

    # K-means baseline (k=5) on the same 5D features for visual comparison
    km_rng = np.random.default_rng(2007)
    km_lbl, km_ctr = kmeans_lloyd(feats1, k=5, rng=km_rng)
    km_recolored = features_to_rgb_image(km_ctr[km_lbl], H, W)

    # ------------------------------------------------------------------
    # Stage 2 Figure: Iterative Evolution of SUP (macro_r18_lam15_L1)
    # ------------------------------------------------------------------
    res_evo = results_obj["macro_r18_lam15_L1"]
    hist_evo = res_evo.history
    assert hist_evo is not None
    T_evo = len(hist_evo) - 1
    snap_iters = sorted(set([0, 1, 3, 6, min(12, T_evo), T_evo]))
    while len(snap_iters) < 6:
        snap_iters.append(T_evo)
    snap_iters = snap_iters[:6]

    fig, axes = plt.subplots(2, 3, figsize=(15.0, 8.2))
    for ax, t in zip(axes.flat[:5], snap_iters[:5]):
        img_t = features_to_rgb_image(hist_evo[t], H, W)
        ax.imshow(img_t)
        ax.set_title(f"Iteration t = {t}", fontsize=10.5, pad=6)
        ax.axis("off")

    # 6th panel: Final converged image + spatial cluster centers overlaid
    ax = axes.flat[5]
    img_final = features_to_rgb_image(hist_evo[T_evo], H, W)
    ax.imshow(img_final)
    # Plot centers of top 15 largest clusters back in pixel coordinates (x = 3*f0, y = 3*f1)
    top_n = min(15, res_evo.n_clusters)
    cx = res_evo.centers[:top_n, 0] * 3.0
    cy = res_evo.centers[:top_n, 1] * 3.0
    ax.scatter(cx, cy, c="yellow", edgecolors="black", s=45, linewidths=0.9, label=f"Top {top_n} cluster centers")
    status_lbl = "Converged" if res_evo.converged else "Stopped"
    ax.set_title(f"{status_lbl} t = {T_evo} (K = {res_evo.n_clusters} clusters)", fontsize=10.5, pad=6)
    ax.legend(loc="lower right", fontsize=8.2, framealpha=0.85)
    ax.axis("off")

    fig.suptitle("Section 5, Stage 2 — Step-by-Step SUP Image Evolution (r=18, λ=15, L1 Manhattan)", fontsize=12.8, y=0.98)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.02, hspace=0.20, wspace=0.05)
    fig.savefig(fig_dir / "fig04b_stage2_sup_iterative_evolution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Stage 3 Figure: Parameter Ablation (r, lam), L1 vs L2, & K-means
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(2, 3, figsize=(15.4, 8.6))
    panels = [
        (rgb1 / 255.0, "(a) Original BSDS 143090\n(96×64 = 6,144 pixels)"),
        (
            features_to_rgb_image(results_obj["paper_literal_r5_lam15_L1"].final_points, H, W),
            f"(b) Paper Literal: r=5, λ=15, L1\nK={results_obj['paper_literal_r5_lam15_L1'].n_clusters} (fine-scale / tiles)",
        ),
        (
            features_to_rgb_image(results_obj["swapped_r15_lam5_L1"].final_points, H, W),
            f"(c) Swapped: r=15, λ=5, L1\nK={results_obj['swapped_r15_lam5_L1'].n_clusters} ({results_obj['swapped_r15_lam5_L1'].n_iter} iters)",
        ),
        (
            features_to_rgb_image(results_obj["macro_r18_lam15_L1"].final_points, H, W),
            f"(d) Larger Radius: r=18, λ=15, L1\nK={results_obj['macro_r18_lam15_L1'].n_clusters} ({results_obj['macro_r18_lam15_L1'].n_iter} iters, flat regions)",
        ),
        (
            features_to_rgb_image(results_obj["macro_r18_lam15_L2"].final_points, H, W),
            f"(e) Euclidean Metric: r=18, λ=15, L2\nK={results_obj['macro_r18_lam15_L2'].n_clusters} (larger L2 ball merges more!)",
        ),
        (
            km_recolored,
            "(f) K-means Baseline (k=5, 5D feats)\nRequires fixed k; cuts artificial straight borders",
        ),
    ]
    for ax, (im_arr, title) in zip(axes.flat, panels):
        ax.imshow(im_arr)
        ax.set_title(title, fontsize=10, pad=6)
        ax.axis("off")

    fig.suptitle("Section 5, Stage 3 — Ablation of (r, λ), Distance Metric (L1 vs L2), and K-means Baseline", fontsize=12.8, y=0.98)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.89, bottom=0.02, hspace=0.26, wspace=0.05)
    fig.savefig(fig_dir / "fig04c_stage3_param_ablation_and_metric.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # ------------------------------------------------------------------
    # Stage 4 Figure: Second BSDS image (295087 rock arch) + Region Map
    # ------------------------------------------------------------------
    t0 = time.perf_counter()
    res_img2 = run_sup(
        feats2,
        r=18.0,
        lam=15.0,
        metric="manhattan",
        tol=0.05,
        max_iter=65,
        merge_tol=1.0,
        record_history=False,
        use_sparse=True,
    )
    dt2 = round(time.perf_counter() - t0, 2)
    run_outputs["bsds_295087_r18_lam15_L1"] = {
        "r": 18.0,
        "lam": 15.0,
        "metric": "manhattan",
        "n_iter": res_img2.n_iter,
        "converged": res_img2.converged,
        "n_clusters": res_img2.n_clusters,
        "top5_cluster_sizes": res_img2.counts[:5].tolist(),
        "elapsed_sec": dt2,
    }
    print(f"Ran bsds_295087: iters={res_img2.n_iter}, K={res_img2.n_clusters}, conv={res_img2.converged} ({dt2}s)")

    fig, axes = plt.subplots(2, 3, figsize=(15.4, 8.6))
    for row, (name, rgb, res) in enumerate(
        [
            ("BSDS 143090 (Rock Island & Lake)", rgb1, res_evo),
            ("BSDS 295087 (Rock Arch & Sky)", rgb2, res_img2),
        ]
    ):
        seg_rgb = features_to_rgb_image(res.final_points, H, W)
        lbl_map = res.labels.reshape(H, W)
        cluster_vis = label_map_to_rgb(lbl_map)

        axes[row, 0].imshow(rgb / 255.0)
        axes[row, 0].set_title(f"{name}\nOriginal ({W}×{H})", fontsize=10, pad=6)
        axes[row, 0].axis("off")

        axes[row, 1].imshow(seg_rgb)
        axes[row, 1].set_title(f"SUP Segmented (r=18, λ=15, L1)\nRecolored YUV (K={res.n_clusters}, {res.n_iter} iters)", fontsize=10, pad=6)
        axes[row, 1].axis("off")

        axes[row, 2].imshow(cluster_vis)
        axes[row, 2].set_title(f"Discrete Cluster Label Map\n({res.n_clusters} regions with 1px contours)", fontsize=10, pad=6)
        axes[row, 2].axis("off")

    fig.suptitle("Section 5, Stage 4 — Final SUP Segmentation & Cluster Maps on Two BSDS500 Scenes", fontsize=12.8, y=0.98)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.89, bottom=0.02, hspace=0.26, wspace=0.05)
    fig.savefig(fig_dir / "fig04d_stage4_cluster_regions_and_second_image.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    summary = {
        "image_size_used": [W, H],
        "n_pixels": H * W,
        "full_bsds_143090_stds_raw_xyYUV": [round(v, 2) for v in stds_raw],
        "full_bsds_143090_stds_scaled_xy3_YUV": [round(v, 2) for v in stds_scaled],
        "runs": run_outputs,
    }
    (data_dir / "section5_segmentation_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
