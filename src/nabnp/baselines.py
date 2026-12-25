"""Learning-free baseline filters for benchmark reproduction."""

from __future__ import annotations

import os

import numpy as np
from scipy.spatial import cKDTree

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

EPS = 1e-12


def _safe_normalize(vectors: np.ndarray) -> np.ndarray:
    return vectors / (np.linalg.norm(vectors, axis=1, keepdims=True) + EPS)


def _compute_knn(points: np.ndarray, k: int, workers: int = -1):
    tree = cKDTree(points)
    try:
        dists, idx = tree.query(points, k=min(k, len(points)), workers=workers)
    except TypeError:
        dists, idx = tree.query(points, k=min(k, len(points)))
    if np.ndim(dists) == 1:
        dists = dists[:, None]
        idx = idx[:, None]
    return idx.astype(np.int32), dists.astype(np.float64)


def local_mean_filter(points: np.ndarray, k: int = 30, iterations: int = 1, workers: int = 1) -> np.ndarray:
    pts = np.asarray(points, dtype=np.float64).copy()
    for _ in range(max(1, int(iterations))):
        idx, _ = _compute_knn(pts, k, workers)
        pts = np.mean(pts[idx], axis=1)
    return pts


def local_median_filter(points: np.ndarray, k: int = 30, iterations: int = 1, workers: int = 1) -> np.ndarray:
    pts = np.asarray(points, dtype=np.float64).copy()
    for _ in range(max(1, int(iterations))):
        idx, _ = _compute_knn(pts, k, workers)
        pts = np.median(pts[idx], axis=1)
    return pts


def bilateral_normal_filter(
    points: np.ndarray,
    k: int = 30,
    lambda_s: float = 1.0,
    sigma_n: float = 0.5,
    iterations: int = 1,
    workers: int = 1,
) -> np.ndarray:
    pts = np.asarray(points, dtype=np.float64).copy()

    for _ in range(max(1, int(iterations))):
        idx, dists = _compute_knn(pts, k, workers)
        patches = pts[idx]
        local_scale = np.median(dists[:, 1:], axis=1) + EPS if dists.shape[1] > 1 else np.median(dists, axis=1) + EPS
        sigma_s2 = (lambda_s * local_scale) ** 2

        centroids = np.mean(patches, axis=1)
        centered = patches - centroids[:, None, :]
        covariance = np.einsum("nki,nkj->nij", centered, centered) / (patches.shape[1] + EPS)
        covariance = 0.5 * (covariance + np.transpose(covariance, (0, 2, 1)))
        covariance += EPS * np.eye(3)[None, :, :]
        _, eigenvectors = np.linalg.eigh(covariance)
        normals = _safe_normalize(eigenvectors[:, :, 0])

        neighbor_normals = normals[idx].copy()
        signs = np.sign(np.sum(neighbor_normals * normals[:, None, :], axis=2) + EPS)
        neighbor_normals *= signs[:, :, None]

        normal_distance2 = np.sum((neighbor_normals - normals[:, None, :]) ** 2, axis=2)
        weights = np.exp(-(dists**2) / (sigma_s2[:, None] + EPS) - normal_distance2 / (sigma_n**2 + EPS))
        weights /= np.sum(weights, axis=1, keepdims=True) + EPS
        pts = np.sum(patches * weights[:, :, None], axis=1)

    return pts


def _kernel_theta(distances: np.ndarray, h: float) -> np.ndarray:
    return np.exp(-(distances * distances) / (h * h + EPS))


def wlop_filter(
    points: np.ndarray,
    k: int = 35,
    iterations: int = 2,
    mu: float = 0.35,
    h_scale: float = 5.0,
    use_density_weights: bool = True,
    workers: int = 1,
) -> np.ndarray:
    """Weighted Locally Optimal Projection baseline."""

    x = np.asarray(points, dtype=np.float64)
    q = x.copy()

    idx_x, d_x = _compute_knn(x, k, workers)
    spacing = float(np.median(d_x[:, 1])) if d_x.shape[1] > 1 else float(np.median(d_x))
    h = max(EPS, h_scale * spacing)

    theta_x = _kernel_theta(d_x, h)
    if d_x.shape[1] > 0:
        theta_x[:, 0] = 0.0

    if use_density_weights:
        v = np.sum(theta_x, axis=1) + EPS
    else:
        v = None

    for _ in range(max(1, int(iterations))):
        idx_q, d_q = _compute_knn(q, k, workers)
        theta_q = _kernel_theta(d_q, h)
        if d_q.shape[1] > 0:
            theta_q[:, 0] = 0.0

        if use_density_weights:
            density_q = np.sum(theta_q, axis=1) + EPS
            alpha = theta_x / ((d_x + EPS) * v[idx_x])
        else:
            density_q = None
            alpha = theta_x / (d_x + EPS)

        alpha /= np.sum(alpha, axis=1, keepdims=True) + EPS
        q_attr = np.sum(x[idx_x] * alpha[:, :, None], axis=1)

        r_vec = q[:, None, :] - q[idx_q]
        if use_density_weights:
            beta = -theta_q * density_q[idx_q] / (d_q + EPS)
        else:
            beta = -theta_q / (d_q + EPS)

        beta_sum = np.sum(beta, axis=1, keepdims=True) + EPS
        repulsion = np.sum(r_vec * (beta[:, :, None] / beta_sum[:, :, None]), axis=1)
        q = q_attr + float(mu) * repulsion

    return q
