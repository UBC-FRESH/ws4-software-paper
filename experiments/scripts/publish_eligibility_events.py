#!/usr/bin/env python3
r"""Publish the treatment-eligibility summary of every harvest event of a run record.

The gate asks for the eligibility classification by treatment, year, candidate, and tape, with
explicit denominators. This script reads the event log of every run in a record and writes one
row per harvest event: the area the event scheduled, the area that resolved to a compiled
window, the area it harvested, the area it refused by reason, the exposure outside the union of
windows and outside the last row's window, the blocks it only partly treated, and the harvested
volume it credited.

Command-line usage::

    python experiments/scripts/publish_eligibility_events.py \
        --record experiments/run_matrix_e9d_train_strict_recorded.csv --runtime /path/to/runtime \
        --out paper/results/e9d_eligibility_events_strict.csv
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from _values import as_float

HARVEST_LABEL: str = "product.HarvestedVolume.managed.Total.CC"
AREA_KEYS: tuple[str, ...] = (
    "scheduled_area_ha",
    "eligible_area_ha",
    "harvested_area_ha",
    "skipped_area_ha",
    "skipped_outside_window_area_ha",
    "skipped_conflict_area_ha",
    "outside_window_area_ha",
    "outside_window_union_area_ha",
)
STATUS_KEYS: tuple[str, ...] = (
    "status_absent_area_ha",
    "status_outside_area_ha",
    "status_single_area_ha",
    "status_equivalent_area_ha",
    "status_conflict_area_ha",
)
FIELD_NAMES: tuple[str, ...] = (
    "run_id",
    "candidate",
    "tape",
    "year",
    "treatment",
    "blocks",
    "partial_block_count",
    *AREA_KEYS,
    *STATUS_KEYS,
    "harvested_volume_m3",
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


def event_rows(record: dict[str, str], runtime: Path) -> list[dict[str, object]]:
    """Return one published row per harvest event of a run.

    Parameters
    ----------
    record : dict of str to str
        One row of the run record.
    runtime : Path
        The runtime directory.

    Returns
    -------
    list of dict of str to object
        The published rows.
    """
    log = runtime / record["output"] / "process_events.json"
    if not log.is_file():
        return []
    events = json.loads(log.read_text())["events"]
    rows: list[dict[str, object]] = []
    for event in events:
        if event.get("event_type") != "harvest":
            continue
        attributes = event.get("attributes") or {}
        if not isinstance(attributes, dict):
            continue
        row: dict[str, object] = {
            "run_id": record["run_id"],
            "candidate": record["arm"],
            "tape": record["seed"],
            "year": int(float(event.get("time", 0.0))),
            "treatment": attributes.get("treatment", ""),
            "blocks": len(event.get("block_ids") or []),
            "partial_block_count": round(
                as_float(attributes.get("partial_block_count", 0), "partial_block_count"), 3
            ),
            "harvested_volume_m3": round(
                as_float(attributes.get(HARVEST_LABEL, 0), HARVEST_LABEL), 3
            ),
        }
        for key in AREA_KEYS + STATUS_KEYS:
            row[key] = round(as_float(attributes.get(key, 0), key), 3)
        rows.append(row)
    return rows


def main() -> None:
    """Write the per-event eligibility table.

    Returns
    -------
    None
        The table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True, type=Path, help="run record CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--out", required=True, type=Path, help="CSV to write")
    args = parser.parse_args()

    rows: list[dict[str, object]] = []
    for record in read_rows(args.record):
        rows.extend(event_rows(record, args.runtime))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(FIELD_NAMES), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    scheduled = sum(as_float(row["scheduled_area_ha"]) for row in rows)
    harvested = sum(as_float(row["harvested_area_ha"]) for row in rows)
    outside = sum(as_float(row["outside_window_union_area_ha"]) for row in rows)
    skipped = sum(as_float(row["skipped_area_ha"]) for row in rows)
    refused = sum(as_float(row["skipped_outside_window_area_ha"]) for row in rows)
    print(f"published {len(rows)} harvest events -> {args.out}")
    print(
        f"  scheduled {scheduled:,.1f} ha | harvested {harvested:,.1f} ha | "
        f"absent {skipped:,.1f} ha | refused outside a window {refused:,.1f} ha | "
        f"exposed outside the union {outside:,.1f} ha"
    )
    if scheduled > 0.0:
        print(
            f"  refused outside a window is {100.0 * refused / scheduled:.2f} percent of scheduled "
            f"and {100.0 * outside / max(harvested + refused, 1e-9):.2f} percent of the area that "
            "the permissive policy would have harvested"
        )


if __name__ == "__main__":
    main()
