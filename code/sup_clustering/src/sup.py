"""Core Self-Updating Process (SUP) clustering algorithm.

Implements Chen & Shiu (2007), "A New Clustering Algorithm Based on
Self-Updating Process", JSM 2007 Proceedings, pp. 2034-2038.
Equations (1) and (2), supporting both Euclidean (L2, Sections 2-4)
and Manhattan (L1, Section 5) metrics as well as custom kernels for
testing Theorem 1 conditions.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist


KernelFn = Callable[[np.ndarray], np.ndarray]


@dataclass
class SUPResult:
    final_points: np.ndarray
    labels: np.ndarray
    centers: np.ndarray
    counts: np.ndarray
    n_clusters: int
    n_iter: int
    converged: bool
    max_disp_history: list[float]
    history: list[np.ndarray] | None


def default_proximity_kernel(d: np.ndarray, r: float, lam: float) -> np.ndarray:
    """Eq. (2): f(u, v) = exp(-d / lam) if d <= r else 0."""
    out = np.zeros_like(d, dtype=np.float64)
    mask = d <= r
    out[mask] = np.exp(-d[mask] / lam)
    return out


def _metric_params(metric: str) -> tuple[str, float]:
    if metric in ("euclidean", "l2"):
        return "euclidean", 2.0
    if metric in ("manhattan", "cityblock", "l1"):
        return "cityblock", 1.0
    raise ValueError(f"Unsupported metric: {metric!r}")


def sup_step(
    X: np.ndarray,
    r: float,
    lam: float = 1.0,
    metric: str = "euclidean",
    kernel_fn: KernelFn | None = None,
    use_sparse: bool | None = None,
) -> np.ndarray:
    """Execute one synchronous SUP update step according to Eq. (1)."""
    X = np.asarray(X, dtype=np.float64)
    n = X.shape[0]
    cdist_metric, p_norm = _metric_params(metric)

    # Sparse KD-tree path is exact whenever the kernel is supported on d <= r.
    if use_sparse is None:
        use_sparse = (kernel_fn is None) and np.isfinite(r) and (n > 1200)

    if use_sparse:
        if kernel_fn is not None and not np.isfinite(r):
            raise ValueError("Sparse path requires finite cutoff radius r.")
        tree = cKDTree(X)
        pairs = tree.query_pairs(r=r, p=p_norm, output_type="ndarray")
        if len(pairs) == 0:
            return X.copy()
        i_idx = pairs[:, 0]
        j_idx = pairs[:, 1]
        diff = X[i_idx] - X[j_idx]
        if p_norm == 2.0:
            d = np.sqrt(np.einsum("ij,ij->i", diff, diff))
        else:
            d = np.abs(diff).sum(axis=1)
        w = (
            np.exp(-d / lam)
            if kernel_fn is None
            else np.asarray(kernel_fn(d), dtype=np.float64)
        )
        diag_idx = np.arange(n)
        diag_w = (
            np.ones(n, dtype=np.float64)
            if kernel_fn is None
            else np.full(n, float(kernel_fn(np.array([0.0]))[0]), dtype=np.float64)
        )
        rows = np.concatenate([i_idx, j_idx, diag_idx])
        cols = np.concatenate([j_idx, i_idx, diag_idx])
        vals = np.concatenate([w, w, diag_w])
        W = coo_matrix((vals, (rows, cols)), shape=(n, n)).tocsr()
        denom = np.asarray(W.sum(axis=1)).ravel()[:, None]
        return (W @ X) / denom

    D = cdist(X, X, metric=cdist_metric)
    if kernel_fn is None:
        W = default_proximity_kernel(D, r=r, lam=lam)
    else:
        W = np.asarray(kernel_fn(D), dtype=np.float64)
    denom = W.sum(axis=1, keepdims=True)
    return (W @ X) / denom


def extract_clusters(
    points: np.ndarray,
    merge_tol: float = 1e-3,
    metric: str = "euclidean",
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Group converged points within merge_tol into discrete clusters.

    Clusters are sorted by descending size so label 0 is the largest cluster.
    """
    points = np.asarray(points, dtype=np.float64)
    n = points.shape[0]
    _, p_norm = _metric_params(metric)
    tree = cKDTree(points)
    pairs = tree.query_pairs(r=merge_tol, p=p_norm, output_type="ndarray")
    if len(pairs) > 0:
        rows = np.concatenate([pairs[:, 0], pairs[:, 1]])
        cols = np.concatenate([pairs[:, 1], pairs[:, 0]])
        adj = coo_matrix((np.ones(len(rows), dtype=np.int8), (rows, cols)), shape=(n, n))
        n_comp, raw_labels = connected_components(adj, directed=False)
    else:
        n_comp = n
        raw_labels = np.arange(n, dtype=np.int32)

    counts = np.bincount(raw_labels, minlength=n_comp)
    order = np.argsort(-counts, kind="stable")
    remap = np.empty(n_comp, dtype=np.int32)
    remap[order] = np.arange(n_comp, dtype=np.int32)
    labels = remap[raw_labels]
    sorted_counts = counts[order]

    centers = np.zeros((n_comp, points.shape[1]), dtype=np.float64)
    np.add.at(centers, labels, points)
    centers /= sorted_counts[:, None]
    return labels, centers, sorted_counts


def run_sup(
    X: np.ndarray,
    r: float,
    lam: float = 1.0,
    metric: str = "euclidean",
    tol: float = 1e-6,
    max_iter: int = 500,
    merge_tol: float = 1e-3,
    record_history: bool = True,
    kernel_fn: KernelFn | None = None,
    use_sparse: bool | None = None,
) -> SUPResult:
    """Run SUP iterations until max point displacement <= tol or max_iter."""
    cur = np.asarray(X, dtype=np.float64).copy()
    history: list[np.ndarray] | None = [cur.copy()] if record_history else None
    max_disp_history: list[float] = []
    converged = False
    _, p_norm = _metric_params(metric)

    for it in range(1, max_iter + 1):
        nxt = sup_step(
            cur,
            r=r,
            lam=lam,
            metric=metric,
            kernel_fn=kernel_fn,
            use_sparse=use_sparse,
        )
        diff = nxt - cur
        if p_norm == 2.0:
            disp = float(np.sqrt(np.einsum("ij,ij->i", diff, diff)).max())
        else:
            disp = float(np.abs(diff).sum(axis=1).max())
        max_disp_history.append(disp)
        cur = nxt
        if history is not None:
            history.append(cur.copy())
        if disp <= tol:
            converged = True
            break

    labels, centers, counts = extract_clusters(cur, merge_tol=merge_tol, metric=metric)
    return SUPResult(
        final_points=cur,
        labels=labels,
        centers=centers,
        counts=counts,
        n_clusters=len(counts),
        n_iter=len(max_disp_history),
        converged=converged,
        max_disp_history=max_disp_history,
        history=history,
    )


if __name__ == "__main__":
    # Self-check: verify dense and sparse paths match to machine precision on L2 and L1,
    # including duplicate points.
    rng = np.random.default_rng(42)
    pts = rng.normal(size=(80, 3))
    pts[5] = pts[0]  # explicit duplicate to verify d=0 handling
    for m in ("euclidean", "manhattan"):
        dense = sup_step(pts, r=1.8, lam=1.2, metric=m, use_sparse=False)
        sparse = sup_step(pts, r=1.8, lam=1.2, metric=m, use_sparse=True)
        assert np.allclose(dense, sparse, atol=1e-12), f"Mismatch for {m}"
    print("sup.py self-check passed: dense == sparse for L2 and L1 (incl. duplicates).")
