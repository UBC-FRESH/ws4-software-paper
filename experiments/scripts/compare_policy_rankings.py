#!/usr/bin/env python3
r"""Compare two rankings of the same portfolio, one per eligibility policy.

The gate asks for the old and new TSA23 outcomes and a rank comparison. This script reads the
permissive ranking and the strict ranking of the same 16 schedules and writes one row per
candidate: the H0 and H1 values and ranks under each policy, the change in each, and whether the
selection changed.

Command-line usage::

    python experiments/scripts/compare_policy_rankings.py \
        --left paper/results/e9d_ranking.csv --right paper/results/e9d_ranking_strict.csv \
        --left-name legacy --right-name strict --out paper/results/e9d_policy_rank_comparison.csv
"""

from __future__ import annotations

import argparse
import csv
import statistics
from pathlib import Path

from _values import as_float, as_int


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


def main() -> None:
    """Write the comparison of two rankings.

    Returns
    -------
    None
        The comparison table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--left", required=True, type=Path, help="first ranking CSV")
    parser.add_argument("--right", required=True, type=Path, help="second ranking CSV")
    parser.add_argument("--left-name", default="left", help="name of the first policy")
    parser.add_argument("--right-name", default="right", help="name of the second policy")
    parser.add_argument("--out", required=True, type=Path, help="comparison CSV to write")
    args = parser.parse_args()

    left = {row["candidate"]: row for row in read_rows(args.left)}
    right = {row["candidate"]: row for row in read_rows(args.right)}
    rows: list[dict[str, object]] = []
    for candidate in sorted(set(left) & set(right)):
        first, second = left[candidate], right[candidate]
        rows.append(
            {
                "candidate": candidate,
                f"{args.left_name}_h0_decade1_m3": as_float(first["h0_decade1_m3"]),
                f"{args.right_name}_h0_decade1_m3": as_float(second["h0_decade1_m3"]),
                f"{args.left_name}_h0_rank": as_int(first["h0_rank"]),
                f"{args.right_name}_h0_rank": as_int(second["h0_rank"]),
                f"{args.left_name}_h1_mean_m3": as_float(first["h1_mean_m3"]),
                f"{args.right_name}_h1_mean_m3": as_float(second["h1_mean_m3"]),
                f"{args.left_name}_h1_cvar_m3": as_float(first["h1_cvar_m3"]),
                f"{args.right_name}_h1_cvar_m3": as_float(second["h1_cvar_m3"]),
                f"{args.left_name}_h1_rank": as_int(first["h1_rank"]),
                f"{args.right_name}_h1_rank": as_int(second["h1_rank"]),
                "h0_rank_change": as_int(first["h0_rank"]) - as_int(second["h0_rank"]),
                "h1_rank_change": as_int(first["h1_rank"]) - as_int(second["h1_rank"]),
                "h1_mean_change_m3": round(
                    as_float(second["h1_mean_m3"]) - as_float(first["h1_mean_m3"]), 1
                ),
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    left_h1 = [as_int(row[f"{args.left_name}_h1_rank"]) for row in rows]
    right_h1 = [as_int(row[f"{args.right_name}_h1_rank"]) for row in rows]
    left_top = min(rows, key=lambda row: as_int(row[f"{args.left_name}_h1_rank"]))["candidate"]
    right_top = min(rows, key=lambda row: as_int(row[f"{args.right_name}_h1_rank"]))["candidate"]
    changed = sum(1 for row in rows if as_int(row["h1_rank_change"]) != 0)
    print(f"compared {len(rows)} candidates -> {args.out}")
    print(f"  H1 top: {args.left_name} {left_top} | {args.right_name} {right_top}")
    print(f"  candidates whose H1 rank changed: {changed} of {len(rows)}")
    print(
        f"  H1 rank correlation: {statistics.correlation(left_h1, right_h1):.3f}"
        if len(rows) > 2
        else ""
    )
    print(
        "  mean H1 harvest: "
        f"{statistics.fmean(as_float(row[f'{args.left_name}_h1_mean_m3']) for row in rows):,.0f} "
        f"({args.left_name}) -> "
        f"{statistics.fmean(as_float(row[f'{args.right_name}_h1_mean_m3']) for row in rows):,.0f} "
        f"({args.right_name})"
    )


if __name__ == "__main__":
    main()
