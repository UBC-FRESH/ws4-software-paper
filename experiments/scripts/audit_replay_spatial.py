#!/usr/bin/env python3
r"""Re-check the spatial rules on the blocks a replay actually treated.

The portfolio audit checks the opening and green-up rules on the schedule rows. A replay under the
strict eligibility policy may treat a block only in part, so the blocks a run really disturbs can
differ from the blocks it scheduled. This script reads the per-block treatment report a replay
wrote and applies the same rules, with the same limits and the same independent implementation, to
the blocks whose treated area is positive.

Command-line usage::

    python experiments/scripts/audit_replay_spatial.py --runtime /path/to/runtime \
        --dataset subset_1000 --prefix policy_replay_ --policies strict,legacy \
        --out paper/results/e9d_replay_spatial_audit.csv
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

from _values import as_float, as_int
from audit_portfolio_spatial import (
    MAX_OPENING_HA,
    MIN_GREEN_UP_YEARS,
    block_areas,
    block_edges,
    green_up_violations,
    opening_violations,
)


def read_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV into row mappings.

    Parameters
    ----------
    path : Path
        The CSV file.

    Returns
    -------
    list of dict of str to str
        The rows.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def disturbance(report: Path) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    """Return the blocks treated in each year and the years each block was treated.

    Parameters
    ----------
    report : Path
        The treatment report CSV of one replay.

    Returns
    -------
    tuple of (dict of int to list of int, dict of int to list of int)
        The treated blocks of each year, and the years of each treated block.
    """
    by_year: dict[int, list[int]] = defaultdict(list)
    by_block: dict[int, list[int]] = defaultdict(list)
    for row in read_rows(report):
        if as_float(row.get("treated_area_ha", 0.0), "treated_area_ha") <= 0.0:
            continue
        year = as_int(row["offset"], "offset")
        block = as_int(row["block_id"], "block_id")
        by_year[year].append(block)
        by_block[block].append(year)
    return dict(by_year), dict(by_block)


def main() -> None:
    """Audit the realized disturbance of every replay that carries a treatment report.

    Returns
    -------
    None
        The audit table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, help="compiled dataset directory name")
    parser.add_argument("--prefix", default="policy_replay_", help="replay directory prefix")
    parser.add_argument(
        "--policies", default="strict,legacy", help="comma-separated policy suffixes"
    )
    parser.add_argument("--out", required=True, type=Path, help="audit CSV to write")
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    areas = block_areas(dataset)
    edges = block_edges(dataset / "topology.csv")

    rows: list[dict[str, object]] = []
    for policy in [value.strip() for value in args.policies.split(",") if value.strip()]:
        for directory in sorted(args.runtime.glob(f"{args.prefix}*_{policy}")):
            report = directory / "treatment_report.csv"
            if not report.is_file():
                continue
            candidate = directory.name[len(args.prefix) :][: -len(f"_{policy}")]
            by_year, by_block = disturbance(report)
            openings = opening_violations(by_year, edges, areas, MAX_OPENING_HA)
            green = green_up_violations(by_block, edges, MIN_GREEN_UP_YEARS)
            rows.append(
                {
                    "candidate": candidate,
                    "policy": policy,
                    "years_with_treatment": len(by_year),
                    "blocks_treated": len(by_block),
                    "opening_violations": len(openings),
                    "green_up_violations": len(green),
                    "largest_opening_ha": round(
                        max(
                            (as_float(item["area_ha"], "area_ha") for item in openings),
                            default=0.0,
                        ),
                        3,
                    ),
                }
            )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"audited {len(rows)} replays -> {args.out}")
    for row in rows:
        print(
            f"  {row['candidate']:<20} {row['policy']:<7} blocks {row['blocks_treated']:>4} "
            f"openings {row['opening_violations']:>3} green-up {row['green_up_violations']:>4}"
        )


if __name__ == "__main__":
    main()
