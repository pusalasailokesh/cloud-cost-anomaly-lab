from __future__ import annotations

import argparse
import json
from dataclasses import asdict

from .anomaly import detect_anomalies, load_cost_rows


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Detect service-level cloud cost anomalies.")
    parser.add_argument("cost_file", help="CSV file with date,service,cost columns")
    parser.add_argument("--window", type=int, default=5, help="Rolling baseline window")
    parser.add_argument("--threshold", type=float, default=2.0, help="Minimum anomaly score")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    rows = load_cost_rows(args.cost_file)
    anomalies = detect_anomalies(rows, window=args.window, threshold=args.threshold)
    print(json.dumps([asdict(item) for item in anomalies], indent=2))


if __name__ == "__main__":
    main()

