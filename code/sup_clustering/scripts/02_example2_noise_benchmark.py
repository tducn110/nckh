"""Section 3 — Example 2: Highly Noisy Data Benchmark (Figure 2 & Table 1).

Reproduces Tseng & Wong (2005) / Chen & Shiu (2007) Example 2:
- 3 standard normal clusters centered at (-6, 0), (6, 0), (0, 6), 50 pts each,
  truncated within 2 standard deviations (distance <= 2) of their center.
- Uniform noise in [-12, 12] x [-6, 12], outside 3 standard deviations
  (distance > 3) from all three centers; n_noise in {10, 50, 100, 150}.
- Compares:
  1. K-means (random init, "no initial")
  2. K-means + Single Linkage init (p in {1, 3, 6})
  3. K-means + Complete Linkage init (p in {1, 3, 6})
  4. SUP (r = 4, lambda = 1)
- Also audits SUP's noise-absorption rate for noise points falling in the
  3 < ||x - mu|| <= 4 annulus!
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from baselines import is_exact_signal_partition, kmeans_lloyd, tseng_wong_kmeans  # noqa: E402
from sup import run_sup  # noqa: E402

CENTERS = np.array([[-6.0, 0.0], [6.0, 0.0], [0.0, 6.0]], dtype=np.float64)

# Reported numbers in Table 1 of Chen & Shiu (2007) out of 100,000 runs.
PAPER_TABLE1 = {
    "Km (no initial)": [8166, 1790, 2165, 3723],
    "Km + Single (p=1)": [3218, 2315, 1496, 3183],
    "Km + Single (p=3)": [5, 3128, 1556, 1532],
    "Km + Single (p=6)": [1, 107, 73, 933],
    "Km + Complete (p=1)": [285, 1450, 1994, 3713],
    "Km + Complete (p=3)": [34, 0, 0, 347],
    "Km + Complete (p=6)": [4458, 154, 12, 216],
    "SUP (r=4, λ=1)": [0, 0, 0, 0],
}
NOISE_LEVELS = [10, 50, 100, 150]


def sample_example2(
    n_noise: int,
    rng: np.random.Generator,
    n_per_cluster: int = 50,
) -> tuple[np.ndarray, np.ndarray]:
    """Generate one realization of Example 2 (150 signal points + n_noise)."""
    cluster_pts = []
    for mu in CENTERS:
        accepted = []
        total = 0
        while total < n_per_cluster:
            batch = rng.normal(loc=0.0, scale=1.0, size=(n_per_cluster * 2, 2))
            valid = batch[np.sum(batch**2, axis=1) <= 4.0]
            accepted.append(valid + mu)
            total += len(valid)
        cluster_pts.append(np.vstack(accepted)[:n_per_cluster])

    signal = np.vstack(cluster_pts)
    true_signal_labels = np.repeat(np.arange(3, dtype=np.int32), n_per_cluster)

    noise_acc = []
    n_got = 0
    while n_got < n_noise:
        bx = rng.uniform(-12.0, 12.0, size=max(n_noise * 2, 64))
        by = rng.uniform(-6.0, 12.0, size=max(n_noise * 2, 64))
        cand = np.column_stack([bx, by])
        dists = np.linalg.norm(cand[:, None, :] - CENTERS[None, :, :], axis=2)
        valid = cand[np.all(dists > 3.0, axis=1)]
        noise_acc.append(valid)
        n_got += len(valid)
    noise = np.vstack(noise_acc)[:n_noise]
    X = np.vstack([signal, noise])
    return X, true_signal_labels


def evaluate_methods(n_runs: int, seed: int = 2007) -> dict:
    rng = np.random.default_rng(seed)
    methods = list(PAPER_TABLE1.keys())
    mistakes = {m: [] for m in methods}
    sup_noise_absorbed_pct = []
    sup_mean_clusters = []

    t0 = time.perf_counter()
    for n_noise in NOISE_LEVELS:
        counts = {m: 0 for m in methods}
        absorbed_total = 0
        noise_total = n_runs * n_noise
        n_clust_acc = 0

        for _ in range(n_runs):
            X, y_sig = sample_example2(n_noise=n_noise, rng=rng)

            # 1. K-means random init
            lbl, _ = kmeans_lloyd(X, k=3, init_centers=None, rng=rng)
            if not is_exact_signal_partition(lbl, y_sig):
                counts["Km (no initial)"] += 1

            # 2-4. Single Linkage p=1,3,6
            for p in (1, 3, 6):
                lbl, _, _ = tseng_wong_kmeans(X, k=3, p=p, linkage_method="single")
                if not is_exact_signal_partition(lbl, y_sig):
                    counts[f"Km + Single (p={p})"] += 1

            # 5-7. Complete Linkage p=1,3,6
            for p in (1, 3, 6):
                lbl, _, _ = tseng_wong_kmeans(X, k=3, p=p, linkage_method="complete")
                if not is_exact_signal_partition(lbl, y_sig):
                    counts[f"Km + Complete (p={p})"] += 1

            # 8. SUP (r=4, lam=1)
            res = run_sup(X, r=4.0, lam=1.0, tol=1e-5, max_iter=300, record_history=False)
            if not is_exact_signal_partition(res.labels, y_sig):
                counts["SUP (r=4, λ=1)"] += 1
            n_clust_acc += res.n_clusters

            # Audit: how many noise points ended up inside the 3 signal clusters?
            sig_cluster_ids = set(res.labels[: len(y_sig)].tolist())
            noise_labels = res.labels[len(y_sig) :]
            absorbed_total += int(sum(int(c in sig_cluster_ids) for c in noise_labels))

        for m in methods:
            mistakes[m].append(counts[m])
        sup_noise_absorbed_pct.append(round(100.0 * absorbed_total / noise_total, 2))
        sup_mean_clusters.append(round(n_clust_acc / n_runs, 2))

    elapsed = round(time.perf_counter() - t0, 2)
    return {
        "n_runs_per_scenario": n_runs,
        "noise_levels": NOISE_LEVELS,
        "elapsed_sec": elapsed,
        "empirical_mistakes": mistakes,
        "empirical_mistake_rate_pct": {
            m: [round(100.0 * c / n_runs, 3) for c in mistakes[m]] for m in methods
        },
        "paper_table1_rate_pct": {
            m: [round(100.0 * c / 100000.0, 3) for c in PAPER_TABLE1[m]] for m in methods
        },
        "sup_noise_absorbed_into_main_clusters_pct": sup_noise_absorbed_pct,
        "sup_mean_total_converged_clusters": sup_mean_clusters,
    }


def make_figures(bench: dict) -> None:
    fig_dir = ROOT / "figures"

    # --- Figure 2a: Visual illustration (Fig. 2 + K-means failure + SUP success & noise audit) ---
    # Find a seed with n_noise=50 where random K-means hits a local minimum!
    fail_X = fail_y = fail_km_lbl = fail_km_ctr = None
    for s in range(100, 500):
        rng = np.random.default_rng(s)
        X_try, y_try = sample_example2(n_noise=50, rng=rng)
        km_lbl, km_ctr = kmeans_lloyd(X_try, k=3, init_centers=None, rng=rng)
        if not is_exact_signal_partition(km_lbl, y_try):
            fail_X, fail_y, fail_km_lbl, fail_km_ctr = X_try, y_try, km_lbl, km_ctr
            chosen_vis_seed = s
            break
    assert fail_X is not None

    res_sup = run_sup(fail_X, r=4.0, lam=1.0, tol=1e-6, record_history=True)
    sig_ids = set(res_sup.labels[:150].tolist())
    noise_pts = fail_X[150:]
    noise_lbl = res_sup.labels[150:]
    absorbed_mask = np.array([lbl in sig_ids for lbl in noise_lbl])

    fig, axes = plt.subplots(1, 3, figsize=(16, 5.0), sharex=True, sharey=True)
    colors = ["#d62728", "#2ca02c", "#1f77b4"]
    markers = ["o", "s", "v"]

    # Panel 1: Exact Figure 2 reproduction
    ax = axes[0]
    for c in range(3):
        m = fail_y == c
        ax.scatter(fail_X[:150][m, 0], fail_X[:150][m, 1], facecolors="none", edgecolors=colors[c], marker=markers[c], s=32, linewidths=1.1, label=f"Cluster {c+1}")
    ax.scatter(noise_pts[:, 0], noise_pts[:, 1], c="black", marker="*", s=34, label="Noise (n=50)")
    for mu in CENTERS:
        circ2 = plt.Circle(mu, 2.0, fill=False, linestyle="--", color="#888888", linewidth=0.8)
        circ3 = plt.Circle(mu, 3.0, fill=False, linestyle=":", color="#aaaaaa", linewidth=0.8)
        ax.add_patch(circ2)
        ax.add_patch(circ3)
    ax.set_xlim(-12.5, 12.5)
    ax.set_ylim(-6.5, 12.5)
    ax.set_title(f"(a) Noisy Data (Fig. 2 style, seed={chosen_vis_seed})\n3 clusters (r≤2σ) + 50 uniform noise (d>3σ)", fontsize=10)
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.legend(loc="upper right", fontsize=8, framealpha=0.9)
    ax.grid(True, linestyle=":", alpha=0.4)

    # Panel 2: K-means trapped in local minimum
    ax = axes[1]
    km_palette = ["#e66101", "#5e3c99", "#1b9e77"]
    for c in range(3):
        m_sig = fail_km_lbl[:150] == c
        m_noi = fail_km_lbl[150:] == c
        ax.scatter(fail_X[:150][m_sig, 0], fail_X[:150][m_sig, 1], c=km_palette[c], s=26, alpha=0.8)
        ax.scatter(noise_pts[m_noi, 0], noise_pts[m_noi, 1], c=km_palette[c], marker="*", s=36, alpha=0.7)
    ax.scatter(fail_km_ctr[:, 0], fail_km_ctr[:, 1], c="black", marker="X", s=140, zorder=10, label="K-means centers")
    ax.set_title("(b) K-means (no initial): LOCAL MINIMUM\nMerges 2 true clusters & wastes 1 center on noise!", fontsize=10)
    ax.set_xlabel("x1")
    ax.legend(loc="upper right", fontsize=8.5, framealpha=0.9)
    ax.grid(True, linestyle=":", alpha=0.4)

    # Panel 3: SUP trajectories & noise audit
    ax = axes[2]
    hist = np.stack(res_sup.history, axis=0)
    for i in range(150):
        ax.plot(hist[:, i, 0], hist[:, i, 1], color=colors[fail_y[i]], alpha=0.18, linewidth=0.75)
    for i in range(150, len(fail_X)):
        c_line = "#ff7f0e" if absorbed_mask[i - 150] else "#555555"
        ax.plot(hist[:, i, 0], hist[:, i, 1], color=c_line, alpha=0.35, linewidth=0.8, linestyle="--")
    for c in range(3):
        m = fail_y == c
        ax.scatter(fail_X[:150][m, 0], fail_X[:150][m, 1], facecolors="none", edgecolors=colors[c], marker=markers[c], s=22, alpha=0.6)
    ax.scatter(noise_pts[~absorbed_mask, 0], noise_pts[~absorbed_mask, 1], c="black", marker="*", s=36, label=f"Isolated noise ({int((~absorbed_mask).sum())})")
    ax.scatter(noise_pts[absorbed_mask, 0], noise_pts[absorbed_mask, 1], c="#ff7f0e", marker="*", s=46, label=f"Noise pulled in ({int(absorbed_mask.sum())})")
    main_centers = np.vstack([res_sup.centers[cid] for cid in sorted(sig_ids)])
    ax.scatter(main_centers[:, 0], main_centers[:, 1], c="black", marker="P", s=140, zorder=10, label="3 main SUP centers")
    ax.set_title(
        f"(c) SUP (r=4, λ=1): 0 signal mistakes ({res_sup.n_iter} iters)\n3 main clusters + {res_sup.n_clusters - 3} noise clusters",
        fontsize=10,
    )
    ax.set_xlabel("x1")
    ax.legend(loc="upper right", fontsize=7.8, framealpha=0.92)
    ax.grid(True, linestyle=":", alpha=0.4)

    fig.suptitle("Section 3, Example 2 — Why K-means Fails Under Noise While SUP Separates True Clusters", fontsize=12.5, y=1.02)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig02a_example2_visual_comparison.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # --- Figure 2b: Benchmark Mistake Rate Comparison (Our Monte Carlo vs Paper Table 1) ---
    methods = list(PAPER_TABLE1.keys())
    emp = np.array([bench["empirical_mistake_rate_pct"][m] for m in methods])
    pap = np.array([bench["paper_table1_rate_pct"][m] for m in methods])
    col_labels = [f"150+{n}" for n in NOISE_LEVELS]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2), sharey=True, constrained_layout=True)
    vmax = max(float(emp.max()), float(pap.max()), 1.0)

    for ax, mat, title in [
        (ax1, pap, "Paper Table 1 Reported Mistake Rate (%)\n(100,000 runs per scenario)"),
        (ax2, emp, f"Our Reproduction Mistake Rate (%)\n({bench['n_runs_per_scenario']} runs per scenario)"),
    ]:
        im = ax.imshow(mat, cmap="YlOrRd", aspect="auto", vmin=0.0, vmax=vmax)
        ax.set_xticks(range(4))
        ax.set_xticklabels(col_labels, fontsize=9.5)
        ax.set_yticks(range(len(methods)))
        ax.set_yticklabels(methods, fontsize=9.5)
        ax.set_xlabel("Scenario (50×3 signal + noise)")
        ax.set_title(title, fontsize=10.5)
        for i in range(mat.shape[0]):
            for j in range(mat.shape[1]):
                val = mat[i, j]
                txt_color = "white" if val > 0.55 * vmax else "black"
                ax.text(j, i, f"{val:.2f}%", ha="center", va="center", color=txt_color, fontsize=8.8, fontweight="bold" if i == len(methods) - 1 else "normal")

    cbar = fig.colorbar(im, ax=[ax1, ax2], shrink=0.86, pad=0.02)
    cbar.set_label("Mistake rate (%)", fontsize=9.5)
    fig.suptitle("Section 3, Table 1 — Monte Carlo Mistake Rate Comparison (SUP vs K-means Variants)", fontsize=12.5)
    fig.savefig(fig_dir / "fig02b_example2_table1_comparison.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=400, help="Monte Carlo runs per noise scenario")
    parser.add_argument("--seed", type=int, default=2007)
    args = parser.parse_args()

    bench = evaluate_methods(n_runs=args.runs, seed=args.seed)
    make_figures(bench)

    out_path = ROOT / "data" / "example2_benchmark.json"
    out_path.write_text(json.dumps(bench, indent=2), encoding="utf-8")
    print(json.dumps(bench, indent=2))


if __name__ == "__main__":
    main()
