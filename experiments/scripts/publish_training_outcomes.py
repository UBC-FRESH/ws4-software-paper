#!/usr/bin/env python3
r"""Publish the per-candidate, per-tape outcomes of the E9d-hybrid training runs.

The ranking table is an aggregate. This script writes one row per training run, with the
harvested volume, the ecological outcomes, the burned-area measures, and the identifiers that make
the row reproducible: the candidate, the tape, the dataset, the schedule and its hash, and the
software revision.

Command-line usage::

    python experiments/scripts/publish_training_outcomes.py \\
        --record experiments/run_matrix_e9d_train_recorded.csv \\
        --portfolio experiments/portfolio/portfolio.csv --runtime /path/to/runtime \\
        --revision b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42 \\
        --out paper/results/e9d_training_outcomes.csv
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

HARVEST_LABEL: str = "product.HarvestedVolume.managed.Total.CC"
ACCOUNTS: tuple[str, ...] = (
    HARVEST_LABEL,
    "harvest.area_ha_total",
    "harvest.count_total",
    "bridge.volume_m3",
    "state.biomass_t",
    "state.fuel_t",
    "state.snag_t",
    "fire.burned_area_ha_event_sum_total",
    "fire.burned_area_ha_cumulative_annual_total",
    "fire.burned_area_ha_partial_total",
    "fire.burned_area_ha_footprint",
    "fire.count_total",
    "mortality.volume_m3_total",
    "salvage.volume_m3_total",
)
FIELD_NAMES: tuple[str, ...] = (
    "run_id",
    "candidate",
    "tape",
    "lane",
    "years",
    "dataset",
    "schedule",
    "schedule_sha256",
    "software_revision",
    "harvested_volume_m3",
    "harvest_area_ha",
    "harvest_events",
    "scheduled_area_ha",
    "harvested_area_ha",
    "managed_area_ha",
    "ineligible_managed_area_ha",
    "unmanaged_area_ha",
    "block_refused_area_ha",
    "status_absent_area_ha",
    "status_outside_area_ha",
    "status_conflict_area_ha",
    "skipped_area_ha",
    "outside_window_area_ha",
    "standing_volume_m3",
    "biomass_t",
    "fuel_t",
    "snag_t",
    "event_sum_burned_ha",
    "cumulative_annual_burned_ha",
    "partial_burned_ha",
    "burned_footprint_ha",
    "fire_count",
    "mortality_volume_m3",
    "salvage_volume_m3",
    "event_digest",
    "evaluation_sha256",
    "elapsed_s",
    "status",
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


def harvest_areas(events: list[dict[str, object]]) -> dict[str, float]:
    """Sum the areas every harvest event of a run reported.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.

    Returns
    -------
    dict of str to float
        The scheduled, harvested, skipped, and outside-window areas, in hectares.
    """
    totals: dict[str, float] = {
        "scheduled_area_ha": 0.0,
        "harvested_area_ha": 0.0,
        "managed_area_ha": 0.0,
        "ineligible_managed_area_ha": 0.0,
        "unmanaged_area_ha": 0.0,
        "block_refused_area_ha": 0.0,
        "status_absent_area_ha": 0.0,
        "status_outside_area_ha": 0.0,
        "status_conflict_area_ha": 0.0,
        "skipped_area_ha": 0.0,
        "outside_window_area_ha": 0.0,
    }
    for event in events:
        if event.get("event_type") != "harvest":
            continue
        attributes = event.get("attributes")
        if not isinstance(attributes, dict):
            continue
        for key, value in attributes.items():
            if (
                key.endswith("_area_ha")
                and isinstance(value, (int, float))
                and not isinstance(value, bool)
            ):
                totals[key] = totals.get(key, 0.0) + float(value)
    return totals


def outcome_row(
    runtime: Path, record: dict[str, str], schedule_hash: str, revision: str
) -> dict[str, object]:
    """Build one published outcome row.

    Parameters
    ----------
    runtime : Path
        The runtime directory.
    record : dict of str to str
        One row of the run record.
    schedule_hash : str
        The SHA-256 of the schedule the run used.
    revision : str
        The WS4 revision the run was made at.

    Returns
    -------
    dict of str to object
        The published row.
    """
    out = runtime / record["output"]
    accounts = {
        row["account"]: float(row["value"])
        for row in read_rows(out / "process_evaluation_accounts.csv")
    }
    events = json.loads((out / "process_events.json").read_text())
    areas = harvest_areas(events["events"])
    return {
        "run_id": record["run_id"],
        "candidate": record["arm"],
        "tape": record["seed"],
        "lane": record.get("lane", ""),
        "years": record["years"],
        "dataset": record["dataset"],
        "schedule": record["schedule"],
        "schedule_sha256": schedule_hash,
        "software_revision": revision,
        "harvested_volume_m3": round(accounts.get(HARVEST_LABEL, 0.0), 3),
        "harvest_area_ha": round(accounts.get("harvest.area_ha_total", 0.0), 3),
        "harvest_events": int(accounts.get("harvest.count_total", 0.0)),
        "scheduled_area_ha": round(areas["scheduled_area_ha"], 3),
        "harvested_area_ha": round(areas["harvested_area_ha"], 3),
        "managed_area_ha": round(areas["managed_area_ha"], 3),
        "ineligible_managed_area_ha": round(areas["ineligible_managed_area_ha"], 3),
        "unmanaged_area_ha": round(areas["unmanaged_area_ha"], 3),
        "block_refused_area_ha": round(areas["block_refused_area_ha"], 3),
        "status_absent_area_ha": round(areas["status_absent_area_ha"], 3),
        "status_outside_area_ha": round(areas["status_outside_area_ha"], 3),
        "status_conflict_area_ha": round(areas["status_conflict_area_ha"], 3),
        "skipped_area_ha": round(areas["skipped_area_ha"], 3),
        "outside_window_area_ha": round(areas["outside_window_area_ha"], 3),
        "standing_volume_m3": round(accounts.get("bridge.volume_m3", 0.0), 3),
        "biomass_t": round(accounts.get("state.biomass_t", 0.0), 3),
        "fuel_t": round(accounts.get("state.fuel_t", 0.0), 3),
        "snag_t": round(accounts.get("state.snag_t", 0.0), 3),
        "event_sum_burned_ha": round(accounts.get("fire.burned_area_ha_event_sum_total", 0.0), 3),
        "cumulative_annual_burned_ha": round(
            accounts.get("fire.burned_area_ha_cumulative_annual_total", 0.0), 3
        ),
        "partial_burned_ha": round(accounts.get("fire.burned_area_ha_partial_total", 0.0), 3),
        "burned_footprint_ha": round(accounts.get("fire.burned_area_ha_footprint", 0.0), 3),
        "fire_count": int(accounts.get("fire.count_total", 0.0)),
        "mortality_volume_m3": round(accounts.get("mortality.volume_m3_total", 0.0), 3),
        "salvage_volume_m3": round(accounts.get("salvage.volume_m3_total", 0.0), 3),
        "event_digest": str(events["event_digest"]),
        "evaluation_sha256": record.get("digest", ""),
        "elapsed_s": record.get("elapsed", ""),
        "status": record.get("status", ""),
    }


def main() -> None:
    """Write the per-run outcome table.

    Returns
    -------
    None
        The table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True, type=Path, help="training run record CSV")
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--revision", required=True, help="WS4 revision the runs were made at")
    parser.add_argument("--out", required=True, type=Path, help="CSV to write")
    args = parser.parse_args()

    hashes = {row["candidate"]: row["schedule_sha256"] for row in read_rows(args.portfolio)}
    rows = [
        outcome_row(args.runtime, record, hashes.get(record["arm"], ""), args.revision)
        for record in read_rows(args.record)
    ]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(FIELD_NAMES), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    missing = [row["run_id"] for row in rows if not row["schedule_sha256"]]
    print(f"published {len(rows)} run outcomes -> {args.out}")
    if missing:
        print(f"WARNING: {len(missing)} runs have no schedule hash, e.g. {missing[0]}")


if __name__ == "__main__":
    main()
