"""Core implementation of Noise-Adaptive Bilateral Normal Projection."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, Tuple

import numpy as np
from scipy.spatial import cKDTree

EPS = 1e-12
MAD_NORMAL_FACTOR = 0.6744897501960817


@dataclass(frozen=True)
class NABNPParameters:
    """Parameters of the default NABNP configuration."""

    k: int = 35
    iterations: int = 2
    lambda_s: float = 1.0
    sigma_n: float = 0.5
    r0: float = 0.03347589131120476
    r1: float = 0.16289217877670747
    q: float = 0.7355901031767343
    gamma: float = 0.95
    gamma_n: float = 0.35
    tau_s: float = 1.0
    beta: float = 0.9
    workers: int = 4

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


DEFAULT_PARAMETERS = NABNPParameters()


def _safe_normalize(vectors: np.ndarray) -> np.ndarray:
    norms = np.linalg.norm(vectors, axis=1, keepdims=True) + EPS
    return vectors / norms


def _compute_knn(points: np.ndarray, k: int, workers: int) -> Tuple[np.ndarray, np.ndarray]:
    if points.ndim != 2 or points.shape[1] != 3:
        raise ValueError("points must be an array with shape (N, 3)")
    if len(points) == 0:
        raise ValueError("points must contain at least one point")

    k_eff = max(1, min(int(k), len(points)))
    tree = cKDTree(points)
    try:
        dists, idx = tree.query(points, k=k_eff, workers=int(workers))
    except TypeError:
        dists, idx = tree.query(points, k=k_eff)

    if k_eff == 1:
        dists = dists[:, None]
        idx = idx[:, None]

    return idx.astype(np.int32), dists.astype(np.float64)


def _weighted_centroid_and_covariance(
    patches: np.ndarray,
    weights: np.ndarray,
) -> Tuple[np.ndarray, np.ndarray]:
    wsum = np.sum(weights, axis=1) + EPS
    centroid = np.sum(patches * weights[:, :, None], axis=1) / wsum[:, None]

    centered = patches - centroid[:, None, :]
    weighted_centered = centered * weights[:, :, None]
    covariance = np.einsum("nki,nkj->nij", weighted_centered, centered) / wsum[:, None, None]
    covariance = 0.5 * (covariance + np.transpose(covariance, (0, 2, 1)))
    covariance += EPS * np.eye(3)[None, :, :]
    return centroid, covariance


def _normals_from_covariance(covariance: np.ndarray) -> np.ndarray:
    _, eigenvectors = np.linalg.eigh(covariance)
    return _safe_normalize(eigenvectors[:, :, 0])


def _clip_steps(displacements: np.ndarray, max_step: np.ndarray) -> np.ndarray:
    lengths = np.linalg.norm(displacements, axis=1) + EPS
    scales = np.minimum(1.0, max_step / lengths)
    return displacements * scales[:, None]


def estimate_noise_level(
    points: np.ndarray,
    params: NABNPParameters = DEFAULT_PARAMETERS,
) -> np.ndarray:
    """Estimate the bounded local noise-level coefficient ``nl_i``.

    This helper exposes the MAD-based local descriptor used internally by
    NABNP. It computes one local covariance/noise estimation pass without
    changing point positions.
    """

    pts = np.asarray(points, dtype=np.float64)
    idx, dists = _compute_knn(pts, params.k, params.workers)
    patches = pts[idx]

    if dists.shape[1] > 1:
        local_scale = np.median(dists[:, 1:], axis=1) + EPS
    else:
        local_scale = np.median(dists, axis=1) + EPS

    sigma_s2 = (params.lambda_s * local_scale) ** 2
    spatial_weights = np.exp(-(dists**2) / (sigma_s2[:, None] + EPS))

    centroid, covariance = _weighted_centroid_and_covariance(patches, spatial_weights)
    normals = _normals_from_covariance(covariance)

    residuals = np.abs(np.einsum("nki,ni->nk", patches - centroid[:, None, :], normals))
    sigma_hat = (np.median(residuals, axis=1) + EPS) / MAD_NORMAL_FACTOR
    rho = sigma_hat / (local_scale + EPS)
    return np.clip((rho - params.r0) / (params.r1 - params.r0 + EPS), 0.0, 1.0)


def nabnp_denoise(
    points: np.ndarray,
    params: NABNPParameters = DEFAULT_PARAMETERS,
) -> np.ndarray:
    """Denoise a point cloud with Noise-Adaptive Bilateral Normal Projection.

    Parameters
    ----------
    points:
        Input point coordinates with shape ``(N, 3)``.
    params:
        NABNP parameters. The default values are:
        ``k=35``, ``T=2``, ``lambda_s=1.0``, ``sigma_n=0.5``,
        ``r0=0.03347589``, ``r1=0.16289218``, ``q=0.73559010``,
        ``gamma=0.95``, ``gamma_n=0.35``, ``tau_s=1.0``, ``beta=0.9``.

    Returns
    -------
    numpy.ndarray
        Filtered point coordinates with shape ``(N, 3)``.
    """

    pts = np.asarray(points, dtype=np.float64).copy()

    for _ in range(int(params.iterations)):
        idx, dists = _compute_knn(pts, params.k, params.workers)
        patches = pts[idx]

        if dists.shape[1] > 1:
            local_scale = np.median(dists[:, 1:], axis=1) + EPS
        else:
            local_scale = np.median(dists, axis=1) + EPS

        sigma_s2 = (params.lambda_s * local_scale) ** 2
        spatial_weights = np.exp(-(dists**2) / (sigma_s2[:, None] + EPS))

        centroid, covariance = _weighted_centroid_and_covariance(patches, spatial_weights)
        normals = _normals_from_covariance(covariance)

        residuals = np.abs(np.einsum("nki,ni->nk", patches - centroid[:, None, :], normals))
        sigma_hat = (np.median(residuals, axis=1) + EPS) / MAD_NORMAL_FACTOR
        rho = sigma_hat / (local_scale + EPS)
        noise_level = np.clip((rho - params.r0) / (params.r1 - params.r0 + EPS), 0.0, 1.0)

        neighbor_normals = normals[idx].copy()
        signs = np.sign(np.sum(neighbor_normals * normals[:, None, :], axis=2) + EPS)
        neighbor_normals *= signs[:, :, None]

        normal_distance2 = np.sum((neighbor_normals - normals[:, None, :]) ** 2, axis=2)
        sigma_n_eff = params.sigma_n * (1.0 + 0.2 * noise_level)
        bilateral_weights = np.exp(
            -(dists**2) / (sigma_s2[:, None] + EPS)
            - normal_distance2 / (sigma_n_eff[:, None] ** 2 + EPS)
        )
        bilateral_weights /= np.sum(bilateral_weights, axis=1, keepdims=True) + EPS

        refined_normals = _safe_normalize(
            np.sum(neighbor_normals * bilateral_weights[:, :, None], axis=1)
        )

        delta_wlm = centroid - pts
        signed_distance = np.sum((pts - centroid) * refined_normals, axis=1)
        delta_normal = -signed_distance[:, None] * refined_normals

        gamma_eff = params.gamma * (1.0 + params.gamma_n * noise_level)
        delta_projection = gamma_eff[:, None] * delta_normal

        alpha = np.power(noise_level, params.q)
        raw_delta = (1.0 - alpha[:, None]) * delta_wlm + alpha[:, None] * delta_projection

        max_step = params.tau_s * (1.0 + 0.5 * noise_level) * local_scale
        clipped_delta = _clip_steps(raw_delta, max_step)
        pts += params.beta * clipped_delta

    return pts
