"""Deterministic stress-scenario generation for benchmark evaluation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Tuple

import numpy as np


@dataclass(frozen=True)
class Scenario:
    category: str
    name: str
    parameter: float


MODELS = ["fandisk", "bunny", "dragon", "armadillo", "boxunion"]
SEEDS = list(range(1, 11))


def default_scenarios() -> List[Scenario]:
    scenarios: List[Scenario] = []
    for sigma in [0.005, 0.01, 0.015, 0.02, 0.025]:
        scenarios.append(Scenario("Noise", f"Noise_{sigma}", float(sigma)))
    for ratio in [0.01, 0.02, 0.05, 0.10]:
        scenarios.append(Scenario("Outlier", f"Outlier_{int(ratio * 100)}%", float(ratio)))
    for keep_ratio in [0.75, 0.50, 0.25]:
        scenarios.append(Scenario("Sparsity", f"Sparsity_{int(keep_ratio * 100)}%", float(keep_ratio)))
    scenarios.append(Scenario("Rotation", "Rotation_Inv", 0.0))
    return scenarios


def generate_scenario(
    clean_points: np.ndarray,
    category: str,
    parameter: float,
    seed: int,
) -> Tuple[np.ndarray, np.ndarray]:
    """Generate a noisy input and its ground truth for one benchmark scenario."""

    clean = np.asarray(clean_points, dtype=np.float64)
    rng = np.random.default_rng(int(seed))
    bbox_diag = float(np.linalg.norm(np.ptp(clean, axis=0)))

    noisy = clean.copy()
    gt = clean.copy()

    if category == "Noise":
        noise = rng.normal(0.0, float(parameter) * bbox_diag, size=clean.shape)
        noisy = clean + noise

    elif category == "Outlier":
        noise = rng.normal(0.0, 0.005 * bbox_diag, size=clean.shape)
        noisy = clean + noise
        n_out = int(len(clean) * float(parameter))

        min_b = np.min(clean, axis=0)
        max_b = np.max(clean, axis=0)
        center = (max_b + min_b) / 2.0
        extent = (max_b - min_b) * 1.2
        outliers = rng.uniform(center - extent / 2.0, center + extent / 2.0, (n_out, 3))
        noisy = np.vstack((noisy, outliers))

    elif category == "Sparsity":
        noise = rng.normal(0.0, 0.01 * bbox_diag, size=clean.shape)
        noisy = clean + noise
        n_keep = int(len(noisy) * float(parameter))
        keep_idx = rng.choice(len(noisy), n_keep, replace=False)
        noisy = noisy[keep_idx]

    elif category == "Rotation":
        noise = rng.normal(0.0, 0.01 * bbox_diag, size=clean.shape)
        noisy_temp = clean + noise

        theta = rng.uniform(0.0, 2.0 * np.pi)
        phi = rng.uniform(0.0, 2.0 * np.pi)
        rz = np.array(
            [[np.cos(theta), -np.sin(theta), 0.0], [np.sin(theta), np.cos(theta), 0.0], [0.0, 0.0, 1.0]]
        )
        rx = np.array(
            [[1.0, 0.0, 0.0], [0.0, np.cos(phi), -np.sin(phi)], [0.0, np.sin(phi), np.cos(phi)]]
        )
        rotation = rz @ rx
        noisy = noisy_temp @ rotation.T
        gt = clean @ rotation.T

    else:
        raise ValueError(f"unknown scenario category: {category}")

    return noisy, gt


def scenario_by_name(name: str, scenarios: Iterable[Scenario] | None = None) -> Scenario:
    pool = default_scenarios() if scenarios is None else list(scenarios)
    for scenario in pool:
        if scenario.name == name:
            return scenario
    raise KeyError(f"unknown scenario: {name}")
