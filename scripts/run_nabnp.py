"""Run NABNP on one point-cloud file."""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from nabnp import DEFAULT_PARAMETERS, nabnp_denoise
from nabnp.io import read_point_cloud, write_point_cloud
from nabnp.metrics import compute_metrics
from nabnp.synthetic import generate_scenario


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Input clean/noisy PLY file.")
    parser.add_argument("--output", required=True, type=Path, help="Output denoised PLY file.")
    parser.add_argument("--scenario", default=None, help="Optional scenario category: Noise, Outlier, Sparsity, Rotation.")
    parser.add_argument("--parameter", default=None, type=float, help="Scenario parameter, for example 0.01 for Noise.")
    parser.add_argument("--seed", default=1, type=int, help="Scenario seed.")
    parser.add_argument("--save-noisy", default=None, type=Path, help="Optional path for generated noisy input.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    points = read_point_cloud(args.input)

    gt = None
    if args.scenario:
        if args.parameter is None:
            raise SystemExit("--parameter is required when --scenario is used")
        points, gt = generate_scenario(points, args.scenario, args.parameter, args.seed)
        if args.save_noisy:
            write_point_cloud(args.save_noisy, points)

    t0 = time.perf_counter()
    denoised = nabnp_denoise(points, DEFAULT_PARAMETERS)
    elapsed = time.perf_counter() - t0
    write_point_cloud(args.output, denoised)

    print(f"Wrote: {args.output}")
    print(f"NABNP runtime: {elapsed:.3f} s")
    if gt is not None:
        metrics = compute_metrics(denoised, gt)
        print("Metrics:", ", ".join(f"{key}={value:.8g}" for key, value in metrics.items()))


if __name__ == "__main__":
    main()
