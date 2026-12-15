#!/usr/bin/env python3
"""Summarise the milestone runs into a compact results table and a trajectory table.

For every run directory the script reads the process evaluation, the fire regime, and the event
log. It records the engine's own accounts, and it recomputes the annual unique burned area from
the event log so that the engine's account can be checked against an independent count.

Command-line usage::

    python experiments/scripts/summarize_results.py --matrix experiments/run_matrix.csv \
        --runtime /path/to/runtime --dataset subset_1000 --out paper/results
"""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

EVALUATION: str = "process_evaluation.json"
EVENTS: str = "process_events.json"
VALUES: str = "process_evaluation_values.csv"
DERIVED_BURNED: str = "derived.distinct_burned_area_ha"
HARVEST_VOLUME_LABEL: str = "product.HarvestedVolume.managed.Total.CC"
TRAJECTORY_ACCOUNTS: tuple[str, ...] = (
    "state.biomass_t",
    "state.fuel_t",
    "state.snag_t",
    "bridge.volume_m3",
    "fire.burned_area_ha_event_sum",
    "fire.burned_area_ha_annual_unique",
    "fire.burned_area_ha_partial",
    "fire.burned_area_ha_cumulative_annual",
    "fire.burned_area_ha_footprint",
    "fire.count",
)


def fragment_areas(dataset: Path) -> dict[int, float]:
    """Read the fragment areas of a compiled dataset.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    dict of int to float
        The area in hectares of each fragment identifier.
    """
    import pyarrow.parquet as pq

    table = pq.read_table(dataset / "fragments.parquet", columns=["fragment_id", "area_ha"])
    return {
        int(identifier): float(area)
        for identifier, area in zip(
            table.column("fragment_id").to_pylist(),
            table.column("area_ha").to_pylist(),
            strict=True,
        )
    }


def burned_by_offset(events: list[dict[str, object]], areas: dict[int, float]) -> dict[int, float]:
    """Compute the burned area of each offset as the area of the distinct fragments that burned.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.
    areas : dict of int to float
        The area of each fragment.

    Returns
    -------
    dict of int to float
        The distinct burned area of every offset that had fire.
    """
    per_offset: dict[int, set[int]] = defaultdict(set)
    for event in events:
        if event.get("event_type") != "fire":
            continue
        year = event.get("year", 0)
        offset = year if isinstance(year, int) else 0
        identifiers = event.get("fragment_ids")
        if not isinstance(identifiers, list):
            continue
        for identifier in identifiers:
            if isinstance(identifier, int):
                per_offset[offset].add(identifier)
    return {
        offset: sum(areas.get(fragment, 0.0) for fragment in fragments)
        for offset, fragments in per_offset.items()
    }


def summarise_run(runtime: Path, row: dict[str, str], areas: dict[int, float]) -> dict[str, object]:
    """Summarise one run directory.

    Parameters
    ----------
    runtime : Path
        The runtime directory.
    row : dict of str to str
        One row of the run matrix.
    areas : dict of int to float
        The area of each fragment.

    Returns
    -------
    dict of str to object
        One results row.
    """
    out = runtime / row["output"]
    evaluation = json.loads((out / EVALUATION).read_text())
    events = json.loads((out / EVENTS).read_text())["events"]
    accounts = evaluation["accounts"]
    by_offset = burned_by_offset(events, areas)
    independent = sum(by_offset.values())

    harvest_events = [e for e in events if e.get("event_type") == "harvest"]
    harvest_blocks = {int(b) for e in harvest_events for b in (e.get("block_ids") or [])}

    engine_annual = float(accounts["fire.burned_area_ha_cumulative_annual_total"])
    return {
        "run_id": row["run_id"],
        "lane": row.get("lane", ""),
        "arm": row["arm"],
        "seed": row["seed"],
        "years": row["years"],
        "final_offset": evaluation["final_offset"],
        "biomass_t": round(float(accounts["state.biomass_t"]), 3),
        "fuel_t": round(float(accounts["state.fuel_t"]), 3),
        "snag_t": round(float(accounts["state.snag_t"]), 3),
        "standing_volume_m3": round(float(accounts["bridge.volume_m3"]), 3),
        "harvest_volume_m3": round(float(accounts.get(HARVEST_VOLUME_LABEL, 0.0)), 3),
        "harvest_area_ha": round(float(accounts["harvest.area_ha_total"]), 3),
        "harvest_events": len(harvest_events),
        "harvest_blocks": len(harvest_blocks),
        "salvage_volume_m3": round(float(accounts["salvage.volume_m3_total"]), 3),
        "mortality_volume_m3": round(float(accounts["mortality.volume_m3_total"]), 3),
        "engine_event_sum_ha": round(float(accounts["fire.burned_area_ha_event_sum_total"]), 3),
        "engine_cumulative_annual_ha": round(engine_annual, 3),
        "engine_partial_ha": round(float(accounts["fire.burned_area_ha_partial_total"]), 3),
        "engine_footprint_ha": round(float(accounts["fire.burned_area_ha_footprint"]), 3),
        "independent_annual_unique_ha": round(independent, 3),
        "engine_matches_independent": abs(engine_annual - independent) <= 1e-6,
        "fire_count": int(accounts["fire.count_total"]),
        "regeneration_events": int(accounts["regeneration.count_total"]),
        "event_digest": events and json.loads((out / EVENTS).read_text())["event_digest"][:16],
        "status": row.get("status", ""),
        "elapsed_s": row.get("elapsed", ""),
    }


def trajectories(
    runtime: Path, row: dict[str, str], areas: dict[int, float]
) -> list[dict[str, object]]:
    """Read the per-offset trajectory of one run.

    The engine's own per-offset accounts are copied, and one derived series is added: the area of
    the distinct fragments that burned in each offset, recomputed from the event log.

    Parameters
    ----------
    runtime : Path
        The runtime directory.
    row : dict of str to str
        One row of the run matrix.
    areas : dict of int to float
        The area of each fragment.

    Returns
    -------
    list of dict of str to object
        One row per offset and account.
    """
    out = runtime / row["output"]
    rows: list[dict[str, object]] = []
    with (out / VALUES).open(encoding="utf-8", newline="") as handle:
        for record in csv.DictReader(handle):
            if record["account"] not in TRAJECTORY_ACCOUNTS:
                continue
            rows.append(
                {
                    "lane": row.get("lane", ""),
                    "arm": row["arm"],
                    "seed": row["seed"],
                    "offset": record["offset"],
                    "account": record["account"],
                    "value": record["value"],
                }
            )

    events = json.loads((out / EVENTS).read_text())["events"]
    by_offset = burned_by_offset(events, areas)
    for offset in range(int(row["years"])):
        rows.append(
            {
                "lane": row.get("lane", ""),
                "arm": row["arm"],
                "seed": row["seed"],
                "offset": str(offset),
                "account": DERIVED_BURNED,
                "value": f"{by_offset.get(offset, 0.0):.6f}",
            }
        )
    return rows


def main() -> None:
    """Write the results table and the trajectory table.

    Returns
    -------
    None
        Both tables are written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True, type=Path, help="run matrix CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, type=str, help="dataset directory name")
    parser.add_argument("--out", required=True, type=Path, help="results directory")
    parser.add_argument("--prefix", default="milestone_", help="filename prefix for both tables")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    areas = fragment_areas(args.runtime / args.dataset)

    with args.matrix.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    results = [summarise_run(args.runtime, row, areas) for row in rows]
    with (args.out / f"{args.prefix}results.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)

    series = [item for row in rows for item in trajectories(args.runtime, row, areas)]
    with (args.out / f"{args.prefix}trajectories.csv").open(
        "w", encoding="utf-8", newline=""
    ) as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["lane", "arm", "seed", "offset", "account", "value"],
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(series)

    print(f"results rows {len(results)} -> {args.out / f'{args.prefix}results.csv'}")
    print(f"trajectory rows {len(series)} -> {args.out / f'{args.prefix}trajectories.csv'}")


if __name__ == "__main__":
    main()
