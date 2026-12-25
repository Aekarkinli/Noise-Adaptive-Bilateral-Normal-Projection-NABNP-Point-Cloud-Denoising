"""Run the benchmark protocol.

By default this script evaluates only the proposed method and the noisy input.
Use ``--methods all`` to also run LMF, LMedF, NBF, and WLOP baselines.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import asdict
from pathlib import Path
from typing import Callable, Dict

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np
import pandas as pd

from nabnp import DEFAULT_PARAMETERS, nabnp_denoise
from nabnp.baselines import bilateral_normal_filter, local_mean_filter, local_median_filter, wlop_filter
from nabnp.io import read_point_cloud, write_point_cloud
from nabnp.metrics import compute_metrics
from nabnp.synthetic import MODELS, SEEDS, default_scenarios, generate_scenario


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", default=ROOT / "data" / "pcpnet_clean", type=Path)
    parser.add_argument("--output-dir", default=ROOT / "outputs" / "benchmark", type=Path)
    parser.add_argument("--methods", default="nabnp,noisy", help="Comma list or 'all'.")
    parser.add_argument("--models", default=",".join(MODELS), help="Comma-separated model list.")
    parser.add_argument("--seeds", default=",".join(str(s) for s in SEEDS), help="Comma-separated seed list.")
    parser.add_argument("--save-seed1-ply", action="store_true", help="Save PLY outputs for seed 1.")
    return parser.parse_args()


def method_registry() -> Dict[str, Callable[[np.ndarray], np.ndarray]]:
    return {
        "noisy": lambda x: x.copy(),
        "lmf": lambda x: local_mean_filter(x, k=30, iterations=1, workers=1),
        "lmedf": lambda x: local_median_filter(x, k=30, iterations=1, workers=1),
        "nbf": lambda x: bilateral_normal_filter(x, k=30, lambda_s=1.0, sigma_n=0.5, iterations=1, workers=1),
        "wlop": lambda x: wlop_filter(x, k=35, iterations=2, mu=0.35, h_scale=5.0, workers=1),
        "nabnp": lambda x: nabnp_denoise(x, DEFAULT_PARAMETERS),
    }


def display_name(method: str) -> str:
    return {
        "noisy": "Noisy",
        "lmf": "LMF",
        "lmedf": "LMedF",
        "nbf": "NBF",
        "wlop": "WLOP",
        "nabnp": "NABNP",
    }[method]


def main() -> None:
    args = parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_dir = args.output_dir / "csv_results"
    ply_dir = args.output_dir / "ply_files"
    csv_dir.mkdir(parents=True, exist_ok=True)

    methods = list(method_registry().keys()) if args.methods.lower() == "all" else [m.strip().lower() for m in args.methods.split(",")]
    registry = method_registry()
    unknown = sorted(set(methods) - set(registry))
    if unknown:
        raise SystemExit(f"unknown methods: {', '.join(unknown)}")

    models = [m.strip() for m in args.models.split(",") if m.strip()]
    seeds = [int(s.strip()) for s in args.seeds.split(",") if s.strip()]
    scenarios = default_scenarios()
    rows = []

    for model in models:
        clean_path = args.data_root / model / f"{model}_clean.ply"
        clean_points = read_point_cloud(clean_path)

        for scenario in scenarios:
            for seed in seeds:
                noisy, gt = generate_scenario(clean_points, scenario.category, scenario.parameter, seed)

                for method in methods:
                    t0 = time.perf_counter()
                    result = registry[method](noisy)
                    elapsed = 0.0 if method == "noisy" else float(time.perf_counter() - t0)
                    metrics = compute_metrics(result, gt)

                    rows.append(
                        {
                            "Scenario": scenario.name,
                            "Category": scenario.category,
                            "Model": model,
                            "Seed": seed,
                            "Method": display_name(method),
                            "Time_s": elapsed,
                            **metrics,
                        }
                    )

                    if args.save_seed1_ply and seed == 1:
                        out_dir = ply_dir / model / scenario.name
                        write_point_cloud(out_dir / f"{display_name(method)}.ply", result)
                        write_point_cloud(out_dir / "GT.ply", gt)

                print(f"done: {model} {scenario.name} seed {seed}")

    df = pd.DataFrame(rows)
    metrics_path = csv_dir / "metrics.csv"
    summary_path = csv_dir / "summary.csv"
    df.to_csv(metrics_path, index=False)
    summary = df.groupby(["Category", "Scenario", "Method"])[["MSE", "CD", "HD95", "Time_s"]].agg(["mean", "std"])
    summary.to_csv(summary_path)

    signature = {
        "data_root": str(args.data_root),
        "models": models,
        "seeds": seeds,
        "methods": [display_name(m) for m in methods],
        "scenarios": [asdict(s) for s in scenarios],
        "nabnp_parameters": DEFAULT_PARAMETERS.to_dict(),
        "output_files": {"metrics": str(metrics_path), "summary": str(summary_path)},
    }
    (args.output_dir / "run_signature.json").write_text(json.dumps(signature, indent=2), encoding="utf-8")
    print(f"Metrics: {metrics_path}")
    print(f"Summary: {summary_path}")


if __name__ == "__main__":
    main()
