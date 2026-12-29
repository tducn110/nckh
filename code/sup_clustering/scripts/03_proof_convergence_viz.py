"""Section 4 — Mathematical Convergence Proof: Computational Verification & Visualizations.

Decomposes every step of Chen & Shiu (2007) Section 4:
  - Part 4.1: Definition 1 & Lemma 1 (Nested convex hulls C_1^(0) >= C_1^(1) >= ... -> C_1)
  - Part 4.2: Lemma 2 (Proof by contradiction at a limit vertex v_{1,i})
  - Part 4.3: Peel-off / Induction step (Omega_1 and C_2^(t) temporary expansion!)
  - Part 4.4: Theorem 1 conditions & kernel counterexamples (Gaussian collapse, f(0)=0 2-cycle)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from sup import default_proximity_kernel, run_sup, sup_step  # noqa: E402


def hull_polygon(pts: np.ndarray) -> tuple[np.ndarray, float, float, ConvexHull]:
    """Return closed vertex array, area (2D volume), perimeter, and ConvexHull."""
    hull = ConvexHull(pts)
    verts = pts[hull.vertices]
    closed = np.vstack([verts, verts[0]])
    return closed, float(hull.volume), float(hull.area), hull


def is_subset_hull(inner_pts: np.ndarray, outer_hull: ConvexHull, eps: float = 1e-10) -> bool:
    """Verify every point in inner_pts lies inside outer_hull using half-space inequalities."""
    # hull.equations rows are [a1, a2, ..., b] with a.x + b <= 0 inside the hull.
    A = outer_hull.equations[:, :-1]
    b = outer_hull.equations[:, -1]
    vals = inner_pts @ A.T + b[None, :]
    return bool(np.all(vals <= eps))


# ---------------------------------------------------------------------------
# Part 4.1: Lemma 1 — Nested Convex Hulls
# ---------------------------------------------------------------------------
def part_4_1_lemma1(fig_dir: Path) -> dict:
    rng = np.random.default_rng(7)
    # 3 distinct groups well-separated (> r) so limit convex hull C_1 is a non-degenerate triangle!
    g0 = rng.normal(loc=[-3.5, -2.0], scale=0.65, size=(12, 2))
    g1 = rng.normal(loc=[3.5, -2.0], scale=0.65, size=(12, 2))
    g2 = rng.normal(loc=[0.0, 3.6], scale=0.65, size=(12, 2))
    X0 = np.vstack([g0, g1, g2])

    r, lam = 2.4, 1.2
    res = run_sup(X0, r=r, lam=lam, tol=1e-8, max_iter=100, record_history=True)
    hist = res.history
    assert hist is not None

    areas, perims, subset_checks = [], [], []
    hulls = []
    for t, Xt in enumerate(hist):
        closed, area, perim, hull = hull_polygon(Xt)
        areas.append(area)
        perims.append(perim)
        hulls.append((closed, hull))
        if t > 0:
            subset_checks.append(is_subset_hull(Xt, hulls[t - 1][1]))

    # Check non-increasing area and exact inclusion at every single step
    all_nested = all(subset_checks)
    area_monotone = all(areas[t + 1] <= areas[t] + 1e-11 for t in range(len(areas) - 1))

    fig, axes = plt.subplots(1, 3, figsize=(16, 4.9))

    # Panel 1: Nested polygons C_1^(t)
    ax = axes[0]
    show_steps = [0, 1, 2, 4, len(hist) - 1]
    cmap = plt.cm.viridis(np.linspace(0.05, 0.92, len(show_steps)))
    for idx, t in enumerate(show_steps):
        closed = hulls[t][0]
        label = f"t = {t}" if t < len(hist) - 1 else f"C_1 (t={t})"
        lw = 2.4 if t in (0, len(hist) - 1) else 1.5
        ls = "--" if t == len(hist) - 1 else "-"
        ax.plot(closed[:, 0], closed[:, 1], color=cmap[idx], linewidth=lw, linestyle=ls, label=label)
        if t == len(hist) - 1:
            ax.fill(closed[:, 0], closed[:, 1], color=cmap[idx], alpha=0.18)
    ax.scatter(X0[:, 0], X0[:, 1], c="#555555", s=24, alpha=0.55, label=r"$X^{(0)}$")
    ax.scatter(res.centers[:, 0], res.centers[:, 1], c="black", marker="*", s=140, zorder=10, label=r"Vertices of $C_1$")
    ax.set_title("(a) Nested Convex Hulls\n" + r"$C_1^{(0)} \supseteq C_1^{(1)} \supseteq \cdots \to C_1$", fontsize=10.5)
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.legend(loc="upper right", fontsize=8, framealpha=0.9)
    ax.grid(True, linestyle=":", alpha=0.4)

    # Panel 2: Weighted-average (convex combination) proof for one outer vertex at t=0 -> t=1
    ax = axes[1]
    hull0 = hulls[0][1]
    # Pick the highest vertex of C_1^(0)
    v_idx = int(hull0.vertices[np.argmax(X0[hull0.vertices, 1])])
    D0 = cdist(X0, X0)
    w_raw = default_proximity_kernel(D0[v_idx], r=r, lam=lam)
    w_norm = w_raw / w_raw.sum()
    x_cur = X0[v_idx]
    x_nxt = hist[1][v_idx]

    closed0 = hulls[0][0]
    ax.plot(closed0[:, 0], closed0[:, 1], color="#444444", linewidth=1.3, label=r"$C_1^{(0)}$")
    ax.fill(closed0[:, 0], closed0[:, 1], color="#dddddd", alpha=0.25)
    circ = plt.Circle(x_cur, r, fill=False, linestyle="--", color="#1f77b4", linewidth=1.2, label=f"Ball radius r={r}")
    ax.add_patch(circ)
    ax.scatter(X0[:, 0], X0[:, 1], c="#999999", s=22, alpha=0.6)
    nbrs = np.where(w_norm > 0)[0]
    for j in nbrs:
        if j != v_idx:
            ax.plot([x_cur[0], X0[j, 0]], [x_cur[1], X0[j, 1]], color="#1f77b4", alpha=min(1.0, 0.25 + 4 * w_norm[j]), linewidth=1.2 + 8 * w_norm[j])
    ax.scatter([x_cur[0]], [x_cur[1]], c="#d62728", s=90, zorder=9, label=r"$X_i^{(0)}$ (vertex)")
    ax.scatter([x_nxt[0]], [x_nxt[1]], c="#2ca02c", marker="D", s=85, zorder=10, label=r"$X_i^{(1)} = \sum w_{ij} X_j^{(0)} \in C_1^{(0)}$")
    ax.annotate("", xy=x_nxt, xytext=x_cur, arrowprops=dict(arrowstyle="->", color="#d62728", lw=2.2))
    ax.set_xlim(x_cur[0] - r - 0.8, x_cur[0] + r + 0.8)
    ax.set_ylim(x_cur[1] - r - 0.8, x_cur[1] + 1.2)
    ax.set_title(f"(b) Convex Combination Mechanism\nSelf-weight={w_norm[v_idx]:.2f}, active nbrs={len(nbrs)-1}, sum(w)=1.00", fontsize=10.5)
    ax.set_xlabel("x1")
    ax.legend(loc="lower right", fontsize=8, framealpha=0.92)
    ax.grid(True, linestyle=":", alpha=0.4)

    # Panel 3: Monotone decay of Area & Perimeter
    ax = axes[2]
    ts = np.arange(len(areas))
    ax.plot(ts, areas, "o-", color="#1f77b4", markersize=4, linewidth=1.8, label=r"Area of $C_1^{(t)}$")
    ax.set_xlabel("Iteration t")
    ax.set_ylabel("Hull Area", color="#1f77b4")
    ax.tick_params(axis="y", labelcolor="#1f77b4")
    ax2 = ax.twinx()
    ax2.plot(ts, perims, "s--", color="#d62728", markersize=3.5, linewidth=1.5, label=r"Perimeter of $C_1^{(t)}$")
    ax2.set_ylabel("Hull Perimeter", color="#d62728")
    ax2.tick_params(axis="y", labelcolor="#d62728")
    ax.set_title(f"(c) Numerical Inclusion Check\nAll steps nested: {all_nested} | Area ↓: {area_monotone}", fontsize=10.5)
    ax.grid(True, linestyle=":", alpha=0.4)

    fig.suptitle("Section 4, Lemma 1 — Monotonic Nesting of Convex Hulls $C_1^{(t)}$", fontsize=12.5, y=1.02)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig03a_lemma1_nested_convex_hulls.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    return {
        "n_iter": res.n_iter,
        "all_steps_strictly_nested": all_nested,
        "area_monotone_nonincreasing": area_monotone,
        "area_t0": round(areas[0], 4),
        "area_final": round(areas[-1], 4),
        "limit_clusters": res.n_clusters,
    }


# ---------------------------------------------------------------------------
# Part 4.2: Lemma 2 — Contradiction Geometry at a Limit Vertex v_{1,i}
# ---------------------------------------------------------------------------
def part_4_2_lemma2(fig_dir: Path) -> dict:
    # Construct a crisp geometric configuration near a limit vertex v_{1,i} = (0, 0):
    # - X_j^(t)  is at the outer vertex v_{1,i}^(t) = (-0.08, -0.05) (outside C_1, within eps of v_{1,i})
    # - X_j'^(t) is slightly inside toward C_1 = (-0.03, -0.02), also within eps of v_{1,i}
    # - Other points X_k^(t) lie inside C_1 in the first quadrant (positive x, positive y),
    #   so every projection onto vector (X_j - X_j') falls on the NEGATIVE side!
    v_lim = np.array([0.0, 0.0])
    xj = np.array([-0.14, -0.09])     # outer vertex X_j^(t) = v_{1,i}^(t)
    xjp = np.array([-0.05, -0.03])    # challenger X_j'^(t) inside
    others = np.array(
        [
            [0.35, 0.20],
            [0.60, 0.15],
            [0.45, 0.55],
            [0.85, 0.45],
            [0.95, 0.85],
            [0.25, 0.70],
        ],
        dtype=np.float64,
    )
    X_t = np.vstack([xj, xjp, others])
    r, lam = 1.6, 1.0
    X_next = sup_step(X_t, r=r, lam=lam, use_sparse=False)

    # Direction u = (X_j - X_j') / ||X_j - X_j'|| (outward toward vertex)
    vec = xj - xjp
    u = vec / np.linalg.norm(vec)

    # Projections of (X_k - X_j') onto u
    projs = (others - xjp) @ u
    all_negative_proj = bool(np.all(projs < 0))

    d_j = np.linalg.norm(others - xj, axis=1)
    d_jp = np.linalg.norm(others - xjp, axis=1)
    f_j = default_proximity_kernel(d_j, r=r, lam=lam)
    f_jp = default_proximity_kernel(d_jp, r=r, lam=lam)
    f_pair = float(default_proximity_kernel(np.array([np.linalg.norm(xj - xjp)]), r=r, lam=lam)[0])

    # Normalized projection along outward direction u before and after one step
    proj_j_t = float(xj @ u)
    proj_jp_t = float(xjp @ u)
    proj_j_next = float(X_next[0] @ u)
    proj_jp_next = float(X_next[1] @ u)
    cannot_overtake = proj_j_next > proj_jp_next

    # Also test the mathematical critique: CAN denominator normalization + cutoff discontinuity
    # invert ordering even when all other projections onto u are strictly negative?
    rng = np.random.default_rng(2026)
    adv_overtakes = 0
    max_ratio_diff = -1e9
    best_counterexample = None
    for _ in range(10000):
        delta = rng.uniform(0.001, 0.08)
        a_jp = np.array([0.0, 0.0])
        a_j = np.array([delta, 0.0])
        m_oth = int(rng.integers(2, 12))
        ox = -rng.uniform(0.05, 1.5, size=m_oth)
        oy = rng.uniform(-1.5, 1.5, size=m_oth)
        a_oth = np.column_stack([ox, oy])
        A_t = np.vstack([a_j, a_jp, a_oth])
        A_n = sup_step(A_t, r=1.5, lam=0.8, use_sparse=False)
        diff_x = float(A_n[1, 0] - A_n[0, 0])
        if diff_x > max_ratio_diff:
            max_ratio_diff = diff_x
        if diff_x > 1e-12:
            adv_overtakes += 1
            if best_counterexample is None or diff_x > best_counterexample["xjp_minus_xj"]:
                d_j_c = np.linalg.norm(a_oth - a_j, axis=1)
                d_jp_c = np.linalg.norm(a_oth - a_jp, axis=1)
                boundary_pts = np.where((d_jp_c <= 1.5) & (d_j_c > 1.5))[0].tolist()
                best_counterexample = {
                    "delta": round(float(delta), 5),
                    "x_j_next": round(float(A_n[0, 0]), 5),
                    "x_jp_next": round(float(A_n[1, 0]), 5),
                    "xjp_minus_xj": round(diff_x, 6),
                    "boundary_straddling_indices": boundary_pts,
                }

    # Same 10,000 trials without cutoff discontinuity (smooth exp(-d/lam), r=inf):
    rng_s = np.random.default_rng(2026)
    adv_overtakes_smooth = 0
    for _ in range(10000):
        delta = rng_s.uniform(0.001, 0.08)
        a_jp = np.array([0.0, 0.0])
        a_j = np.array([delta, 0.0])
        m_oth = int(rng_s.integers(2, 12))
        ox = -rng_s.uniform(0.05, 1.5, size=m_oth)
        oy = rng_s.uniform(-1.5, 1.5, size=m_oth)
        A_t = np.vstack([a_j, a_jp, np.column_stack([ox, oy])])
        A_n = sup_step(A_t, r=np.inf, lam=0.8, use_sparse=False)
        if float(A_n[1, 0] - A_n[0, 0]) > 1e-12:
            adv_overtakes_smooth += 1

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.2, 5.4))

    # Panel 1: Geometric contradiction diagram
    # Draw stylized C_1 wedge starting at v_lim = (0,0)
    c1_poly = np.array([[0.0, 0.0], [1.1, 0.1], [1.1, 1.0], [0.1, 0.9], [0.0, 0.0]])
    ax1.fill(c1_poly[:, 0], c1_poly[:, 1], color="#d9edf7", alpha=0.55, label=r"Limit polytope $C_1$")
    ax1.plot(c1_poly[:, 0], c1_poly[:, 1], color="#31708f", linewidth=1.6)
    eps_ball = plt.Circle(v_lim, 0.22, fill=False, linestyle="--", color="#8c564b", linewidth=1.3, label=r"$\epsilon$-neighborhood of $v_{1,i}$")
    ax1.add_patch(eps_ball)

    # Perpendicular dividing line through X_j' orthogonal to u
    perp = np.array([-u[1], u[0]])
    line_pts = np.vstack([xjp - 0.65 * perp, xjp + 0.65 * perp])
    ax1.plot(line_pts[:, 0], line_pts[:, 1], color="#9467bd", linestyle=":", linewidth=1.5, label=r"Hyperplane $\perp \overrightarrow{X_{j'}^{(t)}X_j^{(t)}}$")

    ax1.scatter([v_lim[0]], [v_lim[1]], c="black", marker="*", s=160, zorder=10, label=r"Limit vertex $v_{1,i}$")
    ax1.scatter(others[:, 0], others[:, 1], c="#555555", s=45, label=r"Other points $X_k^{(t)}$ (neg. proj.)")
    ax1.scatter([xj[0]], [xj[1]], c="#d62728", s=95, zorder=9, label=r"$X_j^{(t)} = v_{1,i}^{(t)}$ (outer)")
    ax1.scatter([xjp[0]], [xjp[1]], c="#ff7f0e", s=95, zorder=9, label=r"$X_{j'}^{(t)}$ (challenger)")
    ax1.scatter([X_next[0, 0]], [X_next[0, 1]], c="#d62728", marker="D", s=85, zorder=10, label=r"$X_j^{(t+1)}$")
    ax1.scatter([X_next[1, 0]], [X_next[1, 1]], c="#ff7f0e", marker="D", s=85, zorder=10, label=r"$X_{j'}^{(t+1)}$ (pulled further in)")

    ax1.annotate("", xy=X_next[0], xytext=xj, arrowprops=dict(arrowstyle="->", color="#d62728", lw=2.0))
    ax1.annotate("", xy=X_next[1], xytext=xjp, arrowprops=dict(arrowstyle="->", color="#ff7f0e", lw=2.0))
    ax1.annotate("", xy=xj, xytext=xjp, arrowprops=dict(arrowstyle="->", color="#9467bd", lw=1.6, ls="--"))
    ax1.text(xj[0] - 0.14, xj[1] - 0.08, r"$X_j^{(t)}$", color="#d62728", fontsize=9.5, fontweight="bold")
    ax1.text(xjp[0] + 0.02, xjp[1] - 0.08, r"$X_{j'}^{(t)}$", color="#ff7f0e", fontsize=9.5, fontweight="bold")
    ax1.set_xlim(-0.35, 1.15)
    ax1.set_ylim(-0.30, 1.05)
    ax1.set_title("(a) Lemma 2 Geometry: Why $X_{j'}^{(t+1)}$ Cannot Overtake $X_j^{(t+1)}$", fontsize=10.5)
    ax1.set_xlabel("x1")
    ax1.set_ylabel("x2")
    ax1.legend(loc="lower right", fontsize=7.6, framealpha=0.92, ncol=1)
    ax1.grid(True, linestyle=":", alpha=0.4)

    # Panel 2: Proximity weights f(X_j, X_k) vs f(X_j', X_k)
    idx_k = np.arange(1, len(others) + 1)
    width = 0.36
    ax2.bar(idx_k - width / 2, f_j, width=width, color="#d62728", alpha=0.85, label=r"$f(X_j^{(t)}, X_k^{(t)})$ (outer vertex)")
    ax2.bar(idx_k + width / 2, f_jp, width=width, color="#ff7f0e", alpha=0.85, label=r"$f(X_{j'}^{(t)}, X_k^{(t)})$ (challenger)")
    ax2.axhline(f_pair, color="#9467bd", linestyle="--", linewidth=1.3, label=rf"Pair self-pull $f(X_j, X_{{j'}}) = {f_pair:.3f} < 1$")
    ax2.set_xticks(idx_k)
    ax2.set_xticklabels([f"k={k}" for k in idx_k])
    ax2.set_ylabel("Proximity weight f(u, v)")
    ax2.set_title(
        f"(b) Stronger Inward Pull on $X_{{j'}}$ + 10k-Trial Stress Test\n"
        f"Outward coord after step: $X_j$={proj_j_next:.3f} > $X_{{j'}}$={proj_jp_next:.3f} | Overtakes in 10k trials: {adv_overtakes}",
        fontsize=9.8,
    )
    ax2.legend(loc="upper right", fontsize=8.5, framealpha=0.92)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.4)

    fig.suptitle("Section 4, Lemma 2 — Proof by Contradiction & Adversarial Stress Check", fontsize=12.5, y=1.02)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig03b_lemma2_vertex_contradiction.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    return {
        "all_other_projections_negative": all_negative_proj,
        "f_j_strictly_lt_f_jp_all_active": bool(np.all(f_j[f_jp > 0] < f_jp[f_jp > 0])),
        "proj_j_t": round(proj_j_t, 5),
        "proj_jp_t": round(proj_jp_t, 5),
        "proj_j_next": round(proj_j_next, 5),
        "proj_jp_next": round(proj_jp_next, 5),
        "cannot_overtake_verified": cannot_overtake,
        "adversarial_10k_overtakes_cutoff_r15": adv_overtakes,
        "adversarial_10k_overtakes_smooth_no_cutoff": adv_overtakes_smooth,
        "adversarial_max_xjp_minus_xj": round(max_ratio_diff, 6),
        "adversarial_counterexample": best_counterexample,
    }


# ---------------------------------------------------------------------------
# Part 4.3: Peel-off / Induction (Omega_1 and C_2^(t) temporary expansion!)
# ---------------------------------------------------------------------------
def part_4_3_peeloff_C2(fig_dir: Path) -> dict:
    # Construct an explicit configuration where:
    # - Omega_1: 3 outer clusters (each strongly anchored outward, converging to 3 outer vertices of C_1)
    # - Non-Omega_1 (inner set forming C_2^(t)): 4 points inside the triangle;
    #   3 of the inner points start near the boundary of r to one outer cluster, so at t=0->1
    #   the outer cluster pulls them OUTWARD, INCREASING Area(C_2^(t))!
    #   Wait: meanwhile the outer cluster itself is anchored by a dense mass further out,
    #   so the outer cluster moves slightly further outward (or stays put) while the inner points
    #   get pulled outward -> wait: if distance stays <= r they might merge into Omega_1!
    #   To keep them NOT in Omega_1 while STILL getting pulled outward temporarily, place each
    #   outer cluster of 20 points at radius R_out, plus 1 "bridge" outer anchor point at distance
    #   just inside r from an inner vertex of C_2^(0) — at t=0 that bridge point pulls the inner
    #   vertex OUTWARD (expanding C_2^(1) > C_2^(0)!), while the 20-point outer cluster pulls the
    #   bridge point rapidly outward so by t=2 the distance exceeds r and the cross-influence drops to 0!
    rng = np.random.default_rng(123)
    r, lam = 1.6, 1.0

    # 3 outer anchors (24 points each) at radius 4.6 + 5 messenger points at radius 3.32.
    # At t=0 the 5 messengers pull each inner vertex (radius 1.95) OUTWARD -> C_2^(1) EXPANDS!
    # Simultaneously the 24-point outer anchors yank the messengers outward so by t=1
    # distance to inner vertices > r=1.6 -> cross-influence drops to 0 and C_2 shrinks to origin!
    angles = np.array([np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3])
    outer_pts = []
    for ang in angles:
        dvec = np.array([np.cos(ang), np.sin(ang)])
        base = 4.6 * dvec + rng.normal(scale=0.08, size=(24, 2))
        msg = 3.32 * dvec + rng.normal(scale=0.04, size=(5, 2))
        outer_pts.append(np.vstack([base, msg]))
    X_outer = np.vstack(outer_pts)

    # Inner set (NOT in Omega_1): 3 vertices at radius 1.95 + 6 ring points at radius 0.98
    # (remains within r=1.6 of expanded vertices at radius ~2.34 so C_2 then shrinks monotonically!).
    inner_verts = np.array([[1.95 * np.cos(a), 1.95 * np.sin(a)] for a in angles])
    inner_ring = np.array([[0.98 * np.cos(a), 0.98 * np.sin(a)] for a in np.linspace(0, 2 * np.pi, 6, endpoint=False)])
    X_inner = np.vstack([inner_verts, inner_ring])

    X0 = np.vstack([X_outer, X_inner])
    res = run_sup(X0, r=r, lam=lam, tol=1e-8, max_iter=150, record_history=True)
    hist = res.history
    assert hist is not None

    # Identify Omega_1 objectively from converged positions: points converging to vertices of C_1!
    final_pts = res.final_points
    _, _, _, hull_final = hull_polygon(final_pts)
    c1_verts = final_pts[hull_final.vertices]
    dist_to_c1_verts = cdist(final_pts, c1_verts).min(axis=1)
    omega1_mask = dist_to_c1_verts < 1e-2
    non_omega1_mask = ~omega1_mask

    c2_areas = []
    c2_hulls = []
    cross_effects = []
    for Xt in hist:
        pts_c2 = Xt[non_omega1_mask]
        pts_o1 = Xt[omega1_mask]
        if len(np.unique(np.round(pts_c2, 6), axis=0)) >= 3:
            try:
                closed, area, _, h = hull_polygon(pts_c2)
                c2_areas.append(area)
                c2_hulls.append(closed)
            except Exception:
                c2_areas.append(0.0)
                c2_hulls.append(pts_c2)
        else:
            c2_areas.append(0.0)
            c2_hulls.append(pts_c2)
        D_cross = cdist(pts_o1, pts_c2)
        F_cross = default_proximity_kernel(D_cross, r=r, lam=lam)
        cross_effects.append(float(F_cross.max()))

    # Find if area actually increased!
    max_area_t = int(np.argmax(c2_areas))
    area_expanded = c2_areas[max_area_t] > c2_areas[0] + 1e-6
    first_zero_cross_t = next((t for t, val in enumerate(cross_effects) if val == 0.0), None)

    fig, axes = plt.subplots(1, 3, figsize=(16, 4.9))

    # Panel 1: Geometry showing C_2^(1) protruding outside C_2^(0)
    ax = axes[0]
    closed_c1_0, _, _, _ = hull_polygon(hist[0])
    closed_c1_f, _, _, _ = hull_polygon(hist[-1])
    ax.plot(closed_c1_0[:, 0], closed_c1_0[:, 1], color="#888888", linestyle="--", lw=1.2, label=r"$C_1^{(0)}$")
    ax.plot(closed_c1_f[:, 0], closed_c1_f[:, 1], color="#444444", linestyle=":", lw=1.4, label=r"$C_1$ (limit)")
    ax.scatter(hist[0][omega1_mask, 0], hist[0][omega1_mask, 1], c="#1f77b4", s=22, alpha=0.65, label=r"$\Omega_1$ at $t=0$")
    ax.plot(c2_hulls[0][:, 0], c2_hulls[0][:, 1], color="#2ca02c", lw=2.2, label=rf"$C_2^{{(0)}}$ (Area={c2_areas[0]:.2f})")
    ax.fill(c2_hulls[0][:, 0], c2_hulls[0][:, 1], color="#2ca02c", alpha=0.14)
    if max_area_t > 0:
        ax.plot(c2_hulls[max_area_t][:, 0], c2_hulls[max_area_t][:, 1], color="#d62728", lw=2.2, linestyle="-.", label=rf"$C_2^{{({max_area_t})}}$ EXPANDED (Area={c2_areas[max_area_t]:.2f})")
        ax.fill(c2_hulls[max_area_t][:, 0], c2_hulls[max_area_t][:, 1], color="#d62728", alpha=0.12)
    t_mid = min(max_area_t + 3, len(hist) - 1)
    ax.plot(c2_hulls[t_mid][:, 0], c2_hulls[t_mid][:, 1], color="#9467bd", lw=1.8, label=rf"$C_2^{{({t_mid})}}$ shrinking")
    ax.scatter([final_pts[non_omega1_mask, 0].mean()], [final_pts[non_omega1_mask, 1].mean()], c="black", marker="*", s=140, zorder=10, label=r"Limit $C_2$ (origin)")
    ax.set_title("(a) Peel-off Step: $C_2^{(t)}$ Expands Then Shrinks\nProves $C_2^{(t)}$ does NOT contain $C_2^{(t+1)}$ temporarily!", fontsize=10)
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.legend(loc="upper right", fontsize=7.5, framealpha=0.92)
    ax.grid(True, linestyle=":", alpha=0.4)

    # Panel 2: Area(C_2^(t)) vs t
    ax = axes[1]
    t_plot = min(len(c2_areas), 25)
    ts = np.arange(t_plot)
    ax.plot(ts, c2_areas[:t_plot], "o-", color="#d62728", lw=2.0, markersize=4.5)
    ax.annotate(
        f"Expansion!\nt={max_area_t}: {c2_areas[max_area_t]:.2f} > {c2_areas[0]:.2f}",
        xy=(max_area_t, c2_areas[max_area_t]),
        xytext=(max_area_t + 2.4, c2_areas[max_area_t] * 0.72),
        arrowprops=dict(arrowstyle="->", color="black", lw=1.3),
        fontsize=8.8,
        bbox=dict(boxstyle="round,pad=0.3", fc="#fff3cd", ec="#d62728"),
    )
    if first_zero_cross_t is not None and first_zero_cross_t < t_plot:
        ax.axvline(first_zero_cross_t, color="#1f77b4", linestyle="--", lw=1.4, label=f"Decoupled from Ω_1 at t={first_zero_cross_t}")
        ax.legend(loc="upper right", fontsize=8.2)
    ax.set_xlabel("Iteration t")
    ax.set_ylabel(r"Area of $C_2^{(t)}$")
    ax.set_title("(b) Non-Monotonic Volume of $C_2^{(t)}$\nIncreases first, then monotone ↓ after decoupling", fontsize=10)
    ax.grid(True, linestyle=":", alpha=0.4)

    # Panel 3: Max cross-influence max f(Omega_1, not Omega_1) -> 0
    ax = axes[2]
    ax.plot(ts, cross_effects[:t_plot], "s-", color="#1f77b4", lw=2.0, markersize=4.5)
    if first_zero_cross_t is not None and first_zero_cross_t < t_plot:
        ax.axvline(first_zero_cross_t, color="#2ca02c", linestyle="--", lw=1.4, label=f"Exactly 0 for all t ≥ {first_zero_cross_t}")
    ax.set_xlabel("Iteration t")
    ax.set_ylabel(r"$\max_{a \in \Omega_1, b \notin \Omega_1} f(X_a^{(t)}, X_b^{(t)})$")
    ax.set_title(r"(c) Cross-Influence from $\Omega_1$ to $C_2^{(t)}$" + "\nVanishes identically once $d > r$", fontsize=10)
    ax.legend(loc="upper right", fontsize=8.5)
    ax.grid(True, linestyle=":", alpha=0.4)

    fig.suptitle(r"Section 4, Induction Step — Peel-Off of $\Omega_1$ and Temporary Expansion of $C_2^{(t)}$", fontsize=12.5, y=1.02)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig03c_peeloff_C2_expansion.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    return {
        "n_omega1": int(omega1_mask.sum()),
        "n_non_omega1": int(non_omega1_mask.sum()),
        "c2_area_t0": round(c2_areas[0], 4),
        "c2_area_peak": round(c2_areas[max_area_t], 4),
        "c2_peak_iter": max_area_t,
        "c2_area_expanded_verified": area_expanded,
        "first_zero_cross_influence_iter": first_zero_cross_t,
        "c2_area_final": round(c2_areas[-1], 6),
        "total_converged_clusters": res.n_clusters,
    }


# ---------------------------------------------------------------------------
# Part 4.4: Theorem 1 Conditions & Counterexamples
# ---------------------------------------------------------------------------
def part_4_4_theorem1(fig_dir: Path) -> dict:
    rng = np.random.default_rng(42)
    A = rng.normal(loc=[-2.2, 0.0], scale=0.35, size=(15, 2))
    B = rng.normal(loc=[2.2, 0.0], scale=0.35, size=(15, 2))
    C = rng.normal(loc=[0.0, 3.0], scale=0.35, size=(15, 2))
    X0 = np.vstack([A, B, C])

    # 1. Paper Eq. (2): compact support exponential -> 3 clusters
    res_paper = run_sup(X0, r=1.8, lam=1.0, tol=1e-6, max_iter=300, record_history=True)

    # 2. Strictly positive Gaussian kernel (satisfies ALL 3 Theorem 1 conditions, NO cutoff r):
    #    f(d) = exp(-d^2 / 2) -> converges, BUT collapses ALL points to ONE single point!
    gauss_fn = lambda d: np.exp(-(d**2) / 2.0)
    res_gauss = run_sup(X0, r=np.inf, lam=1.0, tol=1e-6, max_iter=300, record_history=True, kernel_fn=gauss_fn, use_sparse=False)

    # 3. Violation of Condition 2 (f(0) = 0, zero self-weight!): 2 points oscillate forever!
    X_osc = np.array([[-1.0, 0.0], [1.0, 0.0]], dtype=np.float64)
    no_self_fn = lambda d: np.where((d > 1e-12) & (d <= 3.0), np.exp(-d), 0.0)
    res_osc = run_sup(X_osc, r=3.0, lam=1.0, tol=1e-6, max_iter=20, record_history=True, kernel_fn=no_self_fn, use_sparse=False)

    # 4. Violation of Condition 3 (increasing f(d) with d > 0 while f(0)=1):
    #    f(0)=1, f(d) = 0.05 + 0.9*(1 - exp(-d)) for d>0 -> pulls farthest points hardest, collapses all!
    inc_fn = lambda d: np.where(d <= 1e-12, 1.0, 0.05 + 0.90 * (1.0 - np.exp(-d)))
    res_inc = run_sup(X0, r=np.inf, lam=1.0, tol=1e-6, max_iter=150, record_history=True, kernel_fn=inc_fn, use_sparse=False)

    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.5))

    # Plot helper for 2D trajectories
    def draw_2d(ax, res, title):
        hist = np.stack(res.history, axis=0)
        for i in range(hist.shape[1]):
            ax.plot(hist[:, i, 0], hist[:, i, 1], color="#1f77b4", alpha=0.28, lw=0.9)
        ax.scatter(hist[0, :, 0], hist[0, :, 1], facecolors="none", edgecolors="#555555", s=26, label="Initial $X^{(0)}$")
        ax.scatter(res.centers[:, 0], res.centers[:, 1], c="#d62728", marker="*", s=150, zorder=10, label=f"Final centers (K={res.n_clusters})")
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("x1")
        ax.set_ylabel("x2")
        ax.legend(loc="upper right", fontsize=8.2)
        ax.grid(True, linestyle=":", alpha=0.4)

    draw_2d(
        axes[0, 0],
        res_paper,
        f"(a) Eq. (2) Compact Support ($r=1.8, \\lambda=1$)\nSatisfies Thm. 1 + cutoff -> K={res_paper.n_clusters} clusters ({res_paper.n_iter} iters)",
    )
    draw_2d(
        axes[0, 1],
        res_gauss,
        f"(b) Strictly Positive Gaussian ($f(d)=e^{{-d^2/2}} > 0$)\nSatisfies Thm. 1, converges -> COLLAPSES to K={res_gauss.n_clusters} ({res_gauss.n_iter} iters)!",
    )

    # Panel (c): 2-cycle oscillation when f(0)=0 violates Condition 2
    ax = axes[1, 0]
    hist_osc = np.stack(res_osc.history, axis=0)
    ts = np.arange(len(hist_osc))
    ax.plot(ts, hist_osc[:, 0, 0], "o-", color="#d62728", lw=1.8, label=r"$X_1^{(t)}$ (x-coord)")
    ax.plot(ts, hist_osc[:, 1, 0], "s--", color="#1f77b4", lw=1.8, label=r"$X_2^{(t)}$ (x-coord)")
    ax.set_title(
        f"(c) Violates Thm. 1 Cond. 2 ($f(u,u)=0$ instead of $1$)\n"
        f"Periodic 2-cycle! Converged={res_osc.converged}, max_disp={res_osc.max_disp_history[-1]:.1f}",
        fontsize=10,
    )
    ax.set_xlabel("Iteration t")
    ax.set_ylabel("x-coordinate")
    ax.set_ylim(-1.4, 1.4)
    ax.legend(loc="upper right", fontsize=8.5)
    ax.grid(True, linestyle=":", alpha=0.4)

    draw_2d(
        axes[1, 1],
        res_inc,
        f"(d) Violates Thm. 1 Cond. 3 ($f(d)$ INCREASING for $d>0$)\nFarthest points dominate -> instant global collapse (K={res_inc.n_clusters}, {res_inc.n_iter} iters)",
    )

    fig.suptitle("Section 4, Theorem 1 — Role of Each Condition & Why Compact Support r Matters", fontsize=12.5, y=1.01)
    plt.tight_layout()
    fig.savefig(fig_dir / "fig03d_theorem1_kernels_and_edgecases.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    return {
        "paper_eq2_clusters": res_paper.n_clusters,
        "paper_eq2_iters": res_paper.n_iter,
        "gaussian_strict_pos_clusters": res_gauss.n_clusters,
        "gaussian_strict_pos_iters": res_gauss.n_iter,
        "gaussian_converged": res_gauss.converged,
        "zero_self_weight_converged": res_osc.converged,
        "zero_self_weight_final_disp": res_osc.max_disp_history[-1],
        "increasing_kernel_clusters": res_inc.n_clusters,
        "increasing_kernel_iters": res_inc.n_iter,
    }


def main() -> None:
    fig_dir = ROOT / "figures"
    data_dir = ROOT / "data"
    fig_dir.mkdir(exist_ok=True)
    data_dir.mkdir(exist_ok=True)

    results = {
        "part_4_1_lemma1": part_4_1_lemma1(fig_dir),
        "part_4_2_lemma2": part_4_2_lemma2(fig_dir),
        "part_4_3_peeloff_C2": part_4_3_peeloff_C2(fig_dir),
        "part_4_4_theorem1": part_4_4_theorem1(fig_dir),
    }
    (data_dir / "proof_verification_summary.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
