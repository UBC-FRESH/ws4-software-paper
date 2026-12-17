#!/usr/bin/env python3
r"""Audit the compiled treatment and product tables of the frozen subset.

The treatment contract has to be read off the data, not assumed: how many windows a
``(track_id, treatment)`` key carries, whether they overlap, whether overlapping rows agree on
the transition, whether ages are relative, what retention holds, and whether product pricing
depends on the window. This script reports those facts for the frozen TSA23 subset and for the
action set the experiment actually replays.

Command-line usage::

    python experiments/scripts/diagnose_treatment_eligibility.py --runtime /path/to/runtime \
        --dataset subset_1000 --portfolio experiments/portfolio/portfolio.csv \
        --out paper/results/e9d_treatment_table_audit.csv
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import pandas as pd
from _values import as_int

WINDOW_COLUMNS = ("begin", "end")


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


def key_windows(treatments: pd.DataFrame) -> dict[tuple[int, str], list[dict[str, object]]]:
    """Return the windows of every ``(track_id, treatment)`` key.

    Parameters
    ----------
    treatments : pandas.DataFrame
        The compiled treatments table.

    Returns
    -------
    dict of (int, str) to list of dict of str to object
        The rows of each key, in compiled order.
    """
    rows: dict[tuple[int, str], list[dict[str, object]]] = defaultdict(list)
    for row in treatments.itertuples(index=False):
        key = (as_int(row.track_id, "track_id"), str(row.treatment))
        rows[key].append(
            {
                "begin": as_int(row.begin, "begin"),
                "end": as_int(row.end, "end"),
                "new_track": as_int(row.new_track, "new_track"),
                "offset": as_int(row.offset, "offset"),
                "relative": as_int(getattr(row, "relative", 0) or 0, "relative"),
                "retain": as_int(getattr(row, "retain", 0) or 0, "retain"),
            }
        )
    return dict(rows)


def overlap_kind(windows: list[dict[str, object]]) -> str:
    """Classify the overlap of one key's windows.

    Parameters
    ----------
    windows : list of dict of str to object
        The rows of one key.

    Returns
    -------
    str
        ``disjoint``, ``equivalent-overlap``, or ``conflicting-overlap``.
    """
    overlapping = False
    conflicting = False
    for index, first in enumerate(windows):
        for second in windows[index + 1 :]:
            if as_int(first["begin"]) <= as_int(second["end"]) and as_int(
                second["begin"]
            ) <= as_int(first["end"]):
                overlapping = True
                same = (
                    first["new_track"] == second["new_track"]
                    and first["offset"] == second["offset"]
                    and first["relative"] == second["relative"]
                    and first["retain"] == second["retain"]
                )
                conflicting = conflicting or not same
    if not overlapping:
        return "disjoint"
    return "conflicting-overlap" if conflicting else "equivalent-overlap"


def main() -> None:
    """Write the audit of the compiled treatment and product tables.

    Returns
    -------
    None
        The audit table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, help="compiled dataset directory name")
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--out", required=True, type=Path, help="audit CSV to write")
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    treatments = pd.read_parquet(dataset / "treatments.parquet")
    products = pd.read_parquet(dataset / "products.parquet")
    windows = key_windows(treatments)

    scheduled_labels: set[str] = set()
    for entry in read_rows(args.portfolio):
        schedule = args.portfolio.parent / entry["schedule"]
        if schedule.is_file():
            scheduled_labels.update(
                str(row["treatment"]) for row in read_rows(schedule) if row.get("treatment")
            )

    labels = sorted({label for _track, label in windows})
    rows: list[dict[str, object]] = []
    for label in labels:
        keys = {key: value for key, value in windows.items() if key[1] == label}
        counts = [len(value) for value in keys.values()]
        kinds = [overlap_kind(value) for value in keys.values()]
        begins = [as_int(row["begin"]) for value in keys.values() for row in value]
        ends = [as_int(row["end"]) for value in keys.values() for row in value]
        product_keys = products[products["treatment"].astype(str) == label]
        rows.append(
            {
                "treatment": label,
                "used_by_portfolio": label in scheduled_labels,
                "rows": sum(counts),
                "keys": len(keys),
                "keys_with_one_window": sum(1 for count in counts if count == 1),
                "keys_with_several_windows": sum(1 for count in counts if count > 1),
                "windows_per_key_min": min(counts),
                "windows_per_key_max": max(counts),
                "keys_disjoint": sum(1 for kind in kinds if kind == "disjoint"),
                "keys_equivalent_overlap": sum(1 for kind in kinds if kind == "equivalent-overlap"),
                "keys_conflicting_overlap": sum(
                    1 for kind in kinds if kind == "conflicting-overlap"
                ),
                "distinct_new_tracks": len(
                    {as_int(row["new_track"]) for value in keys.values() for row in value}
                ),
                "relative_rows": sum(
                    1 for value in keys.values() for row in value if row["relative"]
                ),
                "retain_values": ";".join(
                    sorted({str(row["retain"]) for value in keys.values() for row in value})
                ),
                "begin_min": min(begins),
                "end_max": max(ends),
                "product_rows": len(product_keys),
                "product_keys": len(
                    {
                        (as_int(row.track_id, "track_id"), str(row.treatment))
                        for row in product_keys.itertuples(index=False)
                    }
                ),
                "product_window_columns": ";".join(
                    sorted(set(product_keys.columns) & set(WINDOW_COLUMNS))
                ),
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"treatments {len(treatments)} rows, {len(windows)} keys -> {args.out}")
    print(f"portfolio schedules use: {sorted(scheduled_labels)}")
    for row in rows:
        print(
            f"  {row['treatment']:<4} used={row['used_by_portfolio']!s:<5} "
            f"keys={row['keys']:<5} windows/key={row['windows_per_key_min']}-"
            f"{row['windows_per_key_max']} disjoint={row['keys_disjoint']} "
            f"equivalent={row['keys_equivalent_overlap']} "
            f"conflicting={row['keys_conflicting_overlap']} "
            f"relative={row['relative_rows']} retain={row['retain_values']} "
            f"window={row['begin_min']}-{row['end_max']} "
            f"product_window_columns={row['product_window_columns'] or 'none'}"
        )


if __name__ == "__main__":
    main()
