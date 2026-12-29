"""Section 3 — Example 1: Role of radius r in determining number of clusters.

Reproduces Figure 1 from Chen & Shiu (2007):
- 9 bivariate normal subgroups BVN(mu_i, I_2 / 25), 20 points each (N = 180)
- Organized into 3 macro-groups of 3 subgroups each
- SUP with (r=0.6, lam=1) -> 9 clusters; (r=2.0, lam=1) -> 3 clusters
- Adds multi-scale sweep over r and lambda + multi-seed robustness audit.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from sup import run_sup  # noqa: E402
from baselines import is_exact_signal_partition  # noqa: E402

MEANS = np.array(
    [
        # Macro-group 0 (red)
        [0.0, 0.0],
        [2.0, 0.0],
        [1.0, 1.0],
        # Macro-group 1 (green)
        [6.0, 0.0],
        [8.0, 0.0],
        [7.0, 1.0],
        # Macro-group 2 (blue)
        [3.0, 3.0],
        [5.0, 3.0],
        [4.0, 4.0],
    ],
    dtype=np.float64,
)


def sample_example1(seed: int = 2007, n_per_subgroup: int = 20) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sample 9 subgroups from BVN(mu_i, I_2 / 25) -> std = 0.2."""
    rng = np.random.default_rng(seed)
    std = 1.0 / 5.0  # sqrt(1/25)
    pts = [rng.normal(loc=mu, scale=std, size=(n_per_subgroup, 2)) for mu in MEANS]
    X = np.vstack(pts)
    sub_labels = np.repeat(np.arange(9), n_per_subgroup)
    macro_labels = sub_labels // 3
    return X, sub_labels, macro_labels


def main() -> None:
    fig_dir = ROOT / "figures"
    data_dir = ROOT / "data"
    fig_dir.mkdir(exist_ok=True)
    data_dir.mkdir(exist_ok=True)

    # Pick a representative seed where r=0.6 yields exact 9 clusters and r=2.0 yields exact 3 clusters.
    chosen_seed = None
    for s in range(2007, 2050):
        X_try, sub_try, macro_try = sample_example1(seed=s)
        res_9 = run_sup(X_try, r=0.6, lam=1.0, tol=1e-7, record_history=False)
        res_3 = run_sup(X_try, r=2.0, lam=1.0, tol=1e-7, record_history=False)
        if (
            res_9.n_clusters == 9
            and res_3.n_clusters == 3
            and is_exact_signal_partition(res_9.labels, sub_try)
            and is_exact_signal_partition(res_3.labels, macro_try)
        ):
            chosen_seed = s
            break
    assert chosen_seed is not None, "Could not find representative seed."

    X, sub_labels, macro_labels = sample_example1(seed=chosen_seed)
    res_r06 = run_sup(X, r=0.6, lam=1.0, tol=1e-7, record_history=True)
    res_r20 = run_sup(X, r=2.0, lam=1.0, tol=1e-7, record_history=True)

    # Multi-seed audit across 100 random datasets to check r=0.6 vs r=2.0 stability.
    n_trials = 100
    exact_9_r06 = 0
    exact_9_r08 = 0
    exact_3_r20 = 0
    k_counts_r06: list[int] = []
    k_counts_r20: list[int] = []
    for s in range(n_trials):
        Xs, subs, macros = sample_example1(seed=10000 + s)
        r06 = run_sup(Xs, r=0.6, lam=1.0, tol=1e-6, record_history=False)
        r08 = run_sup(Xs, r=0.8, lam=1.0, tol=1e-6, record_history=False)
        r20 = run_sup(Xs, r=2.0, lam=1.0, tol=1e-6, record_history=False)
        k_counts_r06.append(r06.n_clusters)
        k_counts_r20.append(r20.n_clusters)
        if r06.n_clusters == 9 and is_exact_signal_partition(r06.labels, subs):
            exact_9_r06 += 1
        if r08.n_clusters == 9 and is_exact_signal_partition(r08.labels, subs):
            exact_9_r08 += 1
        if r20.n_clusters == 3 and is_exact_signal_partition(r20.labels, macros):
            exact_3_r20 += 1

    # --- Figure 1a: Exact Fig. 1 reproduction + trajectories for r=0.6 and r=2.0 ---
    macro_colors = ["#d62728", "#2ca02c", "#1f77b4"]
    sub_markers = ["o", "s", "^"]

    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.8), sharex=True, sharey=True)

    # Panel 1: Original data (matching Figure 1 of the paper)
    ax = axes[0]
    for g in range(9):
        mask = sub_labels == g
        ax.scatter(
            X[mask, 0],
            X[mask, 1],
            facecolors="none",
            edgecolors=macro_colors[g // 3],
            marker=sub_markers[g % 3],
            s=36,
            linewidths=1.1,
        )
    ax.set_title(f"(a) Original Data (Fig. 1, seed={chosen_seed})\n9 subgroups in 3 macro-groups (N=180)", fontsize=10.5)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-1, 5)
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.grid(True, linestyle=":", alpha=0.4)

    # Helper to draw trajectories
    def plot_trajectories(ax, res, title):
        hist = np.stack(res.history, axis=0)  # (T+1, N, 2)
        for i in range(X.shape[0]):
            c = macro_colors[macro_labels[i]]
            ax.plot(hist[:, i, 0], hist[:, i, 1], color=c, alpha=0.22, linewidth=0.8)
        for g in range(9):
            mask = sub_labels == g
            ax.scatter(
                X[mask, 0],
                X[mask, 1],
                facecolors="none",
                edgecolors=macro_colors[g // 3],
                marker=sub_markers[g % 3],
                s=22,
                alpha=0.55,
                linewidths=0.9,
            )
        ax.scatter(
            res.centers[:, 0],
            res.centers[:, 1],
            c="black",
            marker="*",
            s=140,
            zorder=10,
            label=f"Converged centers (K={res.n_clusters})",
        )
        ax.set_title(title, fontsize=10.5)
        ax.set_xlabel("x1")
        ax.grid(True, linestyle=":", alpha=0.4)
        ax.legend(loc="upper right", fontsize=8.5, framealpha=0.9)

    plot_trajectories(
        axes[1],
        res_r06,
        f"(b) SUP: r=0.6, λ=1 -> K={res_r06.n_clusters} clusters\n(converged in {res_r06.n_iter} iters, exact 9/9)",
    )
    plot_trajectories(
        axes[2],
        res_r20,
        f"(c) SUP: r=2.0, λ=1 -> K={res_r20.n_clusters} clusters\n(converged in {res_r20.n_iter} iters, exact 3/3)",
    )

    fig.suptitle("Section 3, Example 1 — Multi-Scale Clustering Controlled by Proximity Radius r", fontsize=12.5, y=1.02)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig01a_example1_multiscale.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # --- Figure 1b: Sweep r & lambda + convergence rate ---
    r_grid = np.linspace(0.2, 4.5, 44)
    lambdas = [0.5, 1.0, 2.0]
    sweep_results: dict[str, list[int]] = {}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.6))
    for lam in lambdas:
        ks = []
        for r_val in r_grid:
            res = run_sup(X, r=float(r_val), lam=lam, tol=1e-6, max_iter=600, record_history=False)
            ks.append(res.n_clusters)
        sweep_results[f"lam={lam}"] = ks
        ax1.plot(r_grid, ks, marker="o", markersize=3.5, linewidth=1.6, label=f"λ = {lam}")

    ax1.axhline(9, color="#666666", linestyle="--", linewidth=1.0, alpha=0.7)
    ax1.axhline(3, color="#666666", linestyle="--", linewidth=1.0, alpha=0.7)
    ax1.axhline(1, color="#666666", linestyle=":", linewidth=1.0, alpha=0.7)
    ax1.axvline(0.6, color="#d62728", linestyle="-.", linewidth=1.0, alpha=0.75, label="Paper r=0.6")
    ax1.axvline(2.0, color="#1f77b4", linestyle="-.", linewidth=1.0, alpha=0.75, label="Paper r=2.0")
    ax1.set_yscale("log")
    ax1.set_yticks([1, 3, 9, 30, 100])
    ax1.get_yaxis().set_major_formatter(plt.ScalarFormatter())
    ax1.set_xlabel("Cutoff radius r")
    ax1.set_ylabel("Number of converged clusters K (log scale)")
    ax1.set_title("(a) Multi-scale Cluster Hierarchy vs. r and λ", fontsize=10.5)
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.legend(loc="upper right", fontsize=8.5)

    # Panel 2: Convergence curve (max displacement per step)
    ax2.semilogy(
        range(1, len(res_r06.max_disp_history) + 1),
        res_r06.max_disp_history,
        marker="o",
        markersize=3,
        label=f"r=0.6, λ=1 ({res_r06.n_iter} iters)",
    )
    ax2.semilogy(
        range(1, len(res_r20.max_disp_history) + 1),
        res_r20.max_disp_history,
        marker="s",
        markersize=3,
        label=f"r=2.0, λ=1 ({res_r20.n_iter} iters)",
    )
    ax2.set_xlabel("Iteration t")
    ax2.set_ylabel(r"$\max_i \|X_i^{(t)} - X_i^{(t-1)}\|_2$")
    ax2.set_title("(b) Convergence Speed (Max Point Displacement)", fontsize=10.5)
    ax2.grid(True, which="both", linestyle=":", alpha=0.5)
    ax2.legend(fontsize=9)

    fig.suptitle("Example 1 — Sensitivity to (r, λ) and Empirical Convergence Rate", fontsize=12.5, y=1.02)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig01b_example1_r_lambda_sensitivity.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    summary = {
        "chosen_seed": chosen_seed,
        "r06_n_clusters": res_r06.n_clusters,
        "r06_n_iter": res_r06.n_iter,
        "r06_exact_9_subgroups": is_exact_signal_partition(res_r06.labels, sub_labels),
        "r20_n_clusters": res_r20.n_clusters,
        "r20_n_iter": res_r20.n_iter,
        "r20_exact_3_macrogroups": is_exact_signal_partition(res_r20.labels, macro_labels),
        "multiseed_trials": n_trials,
        "multiseed_r06_exact9_rate": exact_9_r06 / n_trials,
        "multiseed_r06_k_min_median_max": [
            int(min(k_counts_r06)),
            float(np.median(k_counts_r06)),
            int(max(k_counts_r06)),
        ],
        "multiseed_r08_exact9_rate": exact_9_r08 / n_trials,
        "multiseed_r20_exact3_rate": exact_3_r20 / n_trials,
        "multiseed_r20_k_min_median_max": [
            int(min(k_counts_r20)),
            float(np.median(k_counts_r20)),
            int(max(k_counts_r20)),
        ],
    }
    (data_dir / "example1_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
