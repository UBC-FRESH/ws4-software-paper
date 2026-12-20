#!/usr/bin/env python3
r"""Compare the spatial rules a schedule predicts with the ones a strict replay realizes.

The optimizer prices the opening and green-up rules on the blocks its schedule disturbs. A strict
replay may treat a block only in part, so the blocks a run really disturbs can differ. This script
puts the two side by side for every candidate of a portfolio.

Command-line usage::

    python experiments/scripts/compare_spatial_predictions.py \
        --portfolio experiments/portfolio_v3/portfolio.csv --runtime /path/to/runtime \
        --dataset subset_1000 --replay-prefix admissibility_ \
        --out paper/results/e9d_v3_spatial_prediction.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from audit_portfolio_spatial import audit_schedule, block_areas, block_edges
from verify_portfolio_admissibility import read_rows, realized_violations


def main() -> None:
    """Write the predicted and realized spatial comparison.

    Returns
    -------
    None
        The table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, help="compiled dataset directory name")
    parser.add_argument(
        "--replay-prefix", default="admissibility_", help="prefix of the replay directories"
    )
    parser.add_argument("--out", required=True, type=Path, help="comparison CSV to write")
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    areas = block_areas(dataset)
    edges = block_edges(dataset / "topology.csv")

    rows: list[dict[str, object]] = []
    for entry in read_rows(args.portfolio):
        candidate = entry["candidate"]
        schedule = args.portfolio.parent / entry["schedule"]
        predicted = audit_schedule(schedule, edges, areas)
        report = args.runtime / f"{args.replay_prefix}{candidate}" / "treatment_report.csv"
        if not report.is_file():
            continue
        openings, green_up = realized_violations(report, edges, areas)
        rows.append(
            {
                "candidate": candidate,
                "spatial": entry["spatial"],
                "predicted_opening_violations": predicted["opening_violations"],
                "realized_opening_violations": openings,
                "predicted_green_up_violations": predicted["green_up_violations"],
                "realized_green_up_violations": green_up,
                "predicted_blocks_harvested": predicted["blocks_harvested"],
            }
        )
        print(
            f"  {candidate:<20} {entry['spatial']:<8} predicted openings "
            f"{predicted['opening_violations']:>3} realized {openings:>3} | predicted green-up "
            f"{predicted['green_up_violations']:>4} realized {green_up:>4}"
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"compared {len(rows)} candidates -> {args.out}")


if __name__ == "__main__":
    main()
