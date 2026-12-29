"""Baseline clustering methods from Section 3 Example 2 (Table 1).

Implements:
- Standard K-means (random initialization, "no initial" in Table 1)
- Tseng & Wong (2005) hierarchical-initialized K-means:
  1. Hierarchical clustering (Single Linkage or Complete Linkage) -> k * p clusters
  2. Select the k largest clusters and take their centroids as initial centers
  3. Run K-means to convergence
"""

from __future__ import annotations

import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from scipy.spatial.distance import cdist


def kmeans_lloyd(
    X: np.ndarray,
    k: int,
    init_centers: np.ndarray | None = None,
    rng: np.random.Generator | None = None,
    max_iter: int = 200,
    tol: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray]:
    """Run Lloyd's K-means from explicit initial centers or random sample points."""
    X = np.asarray(X, dtype=np.float64)
    n, d = X.shape
    if init_centers is None:
        rng = np.random.default_rng() if rng is None else rng
        idx = rng.choice(n, size=k, replace=False)
        centers = X[idx].copy()
    else:
        centers = np.asarray(init_centers, dtype=np.float64).copy()

    labels = np.zeros(n, dtype=np.int32)
    for _ in range(max_iter):
        dists = cdist(X, centers, metric="sqeuclidean")
        new_labels = np.argmin(dists, axis=1).astype(np.int32)
        new_centers = centers.copy()
        for c in range(k):
            mask = new_labels == c
            if np.any(mask):
                new_centers[c] = X[mask].mean(axis=0)
        shift = float(np.linalg.norm(new_centers - centers, axis=1).max())
        labels = new_labels
        centers = new_centers
        if shift <= tol:
            break
    return labels, centers


def tseng_wong_kmeans(
    X: np.ndarray,
    k: int,
    p: int,
    linkage_method: str = "single",
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Tseng & Wong (2005) hierarchical initialization + K-means.

    Returns (labels, final_centers, initial_centers).
    """
    X = np.asarray(X, dtype=np.float64)
    Z = linkage(X, method=linkage_method, metric="euclidean")
    h_labels = fcluster(Z, t=k * p, criterion="maxclust")
    uniq, counts = np.unique(h_labels, return_counts=True)
    order = np.argsort(-counts, kind="stable")
    top_k_clusters = uniq[order[:k]]
    init_centers = np.vstack([X[h_labels == cid].mean(axis=0) for cid in top_k_clusters])
    labels, centers = kmeans_lloyd(X, k=k, init_centers=init_centers)
    return labels, centers, init_centers


def is_exact_signal_partition(
    pred_labels: np.ndarray,
    true_signal_labels: np.ndarray,
) -> bool:
    """Check whether all signal points are partitioned identically to ground truth.

    Allows arbitrary permutation of cluster IDs: true_i == true_j <=> pred_i == pred_j.
    """
    pred = np.asarray(pred_labels)[: len(true_signal_labels)]
    truth = np.asarray(true_signal_labels)
    # Build bijection between unique truth labels and unique pred labels on signal points.
    t_to_p: dict[int, int] = {}
    p_to_t: dict[int, int] = {}
    for t_val, p_val in zip(truth.tolist(), pred.tolist()):
        if t_val in t_to_p and t_to_p[t_val] != p_val:
            return False
        if p_val in p_to_t and p_to_t[p_val] != t_val:
            return False
        t_to_p[t_val] = p_val
        p_to_t[p_val] = t_val
    return True


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    A = rng.normal(loc=[-6, 0], scale=0.4, size=(20, 2))
    B = rng.normal(loc=[6, 0], scale=0.4, size=(20, 2))
    C = rng.normal(loc=[0, 6], scale=0.4, size=(20, 2))
    X = np.vstack([A, B, C])
    y = np.repeat([0, 1, 2], 20)
    lbl, _, _ = tseng_wong_kmeans(X, k=3, p=3, linkage_method="complete")
    assert is_exact_signal_partition(lbl, y)
    print("baselines.py self-check passed.")
