"""Evaluation metrics used by the benchmark scripts."""

from __future__ import annotations

from typing import Dict

import numpy as np
from scipy.spatial import cKDTree


def compute_metrics(predicted: np.ndarray, ground_truth: np.ndarray) -> Dict[str, float]:
    """Compute MSE, Chamfer Distance, and HD95.

    MSE is the mean squared nearest-neighbor distance in the Pred -> GT
    direction. CD is the sum of Pred -> GT and GT -> Pred mean squared
    distances. HD95 is the symmetric 95th-percentile Hausdorff distance.
    """

    p_pred = np.asarray(predicted, dtype=np.float64)
    p_gt = np.asarray(ground_truth, dtype=np.float64)

    tree_gt = cKDTree(p_gt)
    tree_pred = cKDTree(p_pred)

    d_gt_to_pred, _ = tree_pred.query(p_gt, k=1)
    d_pred_to_gt, _ = tree_gt.query(p_pred, k=1)

    mse = float(np.mean(d_pred_to_gt**2))
    cd = float(np.mean(d_pred_to_gt**2) + np.mean(d_gt_to_pred**2))
    hd95 = float(max(np.percentile(d_pred_to_gt, 95), np.percentile(d_gt_to_pred, 95)))
    return {"MSE": mse, "CD": cd, "HD95": hd95}
