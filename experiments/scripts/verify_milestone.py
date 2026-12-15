#!/usr/bin/env python3
"""Verify the milestone runs against the six checks the protocol requires.

The checks are schedule transfer, fragment identifiers, spatial consistency, state
conservation, reproducibility, and account semantics. Each check writes the evidence it
used and a verdict, and the report is written as Markdown so that it can be read without
rerunning anything.

Command-line usage::

    python experiments/scripts/verify_milestone.py --matrix experiments/run_matrix.csv \
        --runtime /path/to/runtime --dataset subset_1000 --ws4 /path/to/ws4 \
        --out paper/results/verification_report.md
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
from collections.abc import Mapping
from pathlib import Path

EVENTS: str = "process_events.json"
EVALUATION: str = "process_evaluation.json"
DATASET_JSON: str = "process_dataset.json"
VALUES: str = "process_evaluation_values.csv"
SCHEDULE_HEADER: tuple[str, ...] = ("block_id", "treatment", "offset")
STANDING_ACCOUNT: str = "feature.Yield.managed.Total"
HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"
HARVEST_VOLUME_LABEL: str = "product.HarvestedVolume.managed.Total.CC"


def schedule_header(path: Path) -> tuple[str, ...]:
    """Read the header line of a schedule CSV.

    Parameters
    ----------
    path : Path
        The schedule file.

    Returns
    -------
    tuple of str
        The column names, or an empty tuple when the file is empty.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        first = handle.readline().strip()
    return tuple(first.split(",")) if first else ()


def read_schedule(path: Path) -> list[dict[str, str]]:
    """Read a schedule CSV.

    Parameters
    ----------
    path : Path
        The schedule file.

    Returns
    -------
    list of dict of str to str
        The schedule rows.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def dataset_ids(dataset: Path) -> tuple[set[int], set[int], float]:
    """Read the block identifiers, fragment identifiers, and total area of a dataset.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    tuple of (set of int, set of int, float)
        The block identifiers, the fragment identifiers, and the total area in hectares.
    """
    import pyarrow.parquet as pq

    blocks = pq.read_table(dataset / "blocks.parquet", columns=["block_id"])
    fragments = pq.read_table(dataset / "fragments.parquet", columns=["fragment_id", "area_ha"])
    block_ids = {int(value) for value in blocks.column("block_id").to_pylist()}
    fragment_ids = {int(value) for value in fragments.column("fragment_id").to_pylist()}
    area = float(sum(fragments.column("area_ha").to_pylist()))
    return block_ids, fragment_ids, area


def topology_edges(path: Path) -> list[tuple[int, int]]:
    """Read the edges of a topology file.

    Parameters
    ----------
    path : Path
        The topology edge list.

    Returns
    -------
    list of tuple of (int, int)
        The edges.
    """
    edges: list[tuple[int, int]] = []
    with path.open(encoding="utf-8") as handle:
        next(handle)
        for line in handle:
            parts = line.strip().split(",")
            if len(parts) >= 2:
                edges.append((int(parts[0]), int(parts[1])))
    return edges


def read_run_metadata(out: Path) -> dict[str, int]:
    """Read the counts a process run reports about itself.

    Parameters
    ----------
    out : Path
        The run directory.

    Returns
    -------
    dict of str to int
        The fragment, cohort, block, and edge counts the run recorded.
    """
    payload = json.loads((out / DATASET_JSON).read_text())
    return {
        "fragments": int(payload["fragments"]),
        "cohorts": int(payload.get("cohorts", 0)),
        "blocks": int(payload["blocks"]),
        "edges": int(payload["edges"]),
    }


def metadata_matches_dataset(
    metadata: Mapping[str, int], fragments: int, blocks: int, edges: int
) -> bool:
    """Return whether a run's metadata agrees with the dataset it ran on.

    Parameters
    ----------
    metadata : mapping of str to int
        The counts the run reported.
    fragments : int
        The distinct fragment identifiers in the dataset.
    blocks : int
        The distinct block identifiers in the dataset.
    edges : int
        The fragment fire edges the topology and dataset imply.

    Returns
    -------
    bool
        True when every count agrees.
    """
    return (
        metadata["fragments"] == fragments
        and metadata["blocks"] == blocks
        and metadata["edges"] == edges
    )


def independent_annual_unique(events: list[dict[str, object]], dataset: Path) -> float:
    """Recompute the annual unique burned area of a run from its event log.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    float
        The summed area of the distinct fragments that burned in each offset.
    """
    import pyarrow.parquet as pq

    table = pq.read_table(dataset / "fragments.parquet", columns=["fragment_id", "area_ha"])
    lookup = dict(
        zip(
            table.column("fragment_id").to_pylist(),
            table.column("area_ha").to_pylist(),
            strict=True,
        )
    )
    per_offset: dict[int, set[int]] = {}
    for event in events:
        if event.get("event_type") != "fire":
            continue
        year = event.get("year", 0)
        offset = year if isinstance(year, int) else 0
        identifiers = event.get("fragment_ids")
        if not isinstance(identifiers, list):
            continue
        per_offset.setdefault(offset, set()).update(
            int(fragment) for fragment in identifiers if isinstance(fragment, int)
        )
    return float(
        sum(
            sum(float(lookup.get(fragment, 0.0)) for fragment in fragments)
            for fragments in per_offset.values()
        )
    )


def process_values(out: Path) -> dict[tuple[str, int], float]:
    """Read the per-offset process accounts of one run.

    Parameters
    ----------
    out : Path
        The run directory.

    Returns
    -------
    dict of tuple of (str, int) to float
        The value of each account at each offset.
    """
    values: dict[tuple[str, int], float] = {}
    with (out / VALUES).open(encoding="utf-8", newline="") as handle:
        for record in csv.DictReader(handle):
            values[(record["account"], int(record["offset"]))] = float(record["value"])
    return values


def conventional_account(path: Path, account: str) -> dict[int, float]:
    """Read one conventional account by offset.

    Parameters
    ----------
    path : Path
        The ``account_values.csv`` of a conventional replay.
    account : str
        The account name.

    Returns
    -------
    dict of int to float
        The value at each offset.
    """
    values: dict[int, float] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        for record in csv.DictReader(handle):
            if record["account"] == account:
                values[int(record["offset"])] = float(record["value"])
    return values


def conventional_harvest(path: Path, account: str, horizon: int) -> float:
    """Sum one conventional product account over the process horizon.

    Parameters
    ----------
    path : Path
        The ``product_values.csv`` of a conventional replay.
    account : str
        The product account name.
    horizon : int
        The number of offsets to include.

    Returns
    -------
    float
        The summed value.
    """
    total = 0.0
    with path.open(encoding="utf-8", newline="") as handle:
        for record in csv.DictReader(handle):
            if record["account"] == account and int(record["offset"]) < horizon:
                total += float(record["value"])
    return total


def cell(value: float | None) -> str:
    """Format a table cell that may be missing.

    Parameters
    ----------
    value : float or None
        The value to format.

    Returns
    -------
    str
        The formatted value, or a marker when the value is missing.
    """
    return "not run" if value is None else f"{value:,.0f}"


def block_fragment_map(dataset: Path) -> dict[int, list[int]]:
    """Read the fragment identifiers of every block in a dataset.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    dict of int to list of int
        The fragment identifiers of each block.
    """
    import pyarrow.parquet as pq

    table = pq.read_table(dataset / "fragments.parquet", columns=["fragment_id", "block_id"])
    mapping: dict[int, list[int]] = {}
    for fragment, block in zip(
        table.column("fragment_id").to_pylist(),
        table.column("block_id").to_pylist(),
        strict=True,
    ):
        mapping.setdefault(int(block), []).append(int(fragment))
    return mapping


def independent_fragment_edges(
    topology: list[tuple[int, int]], block_fragments: dict[int, list[int]]
) -> int:
    """Recompute the fragment-level fire edges the engine builds from a block topology.

    The rule is the one the pinned revision implements: for every block edge whose endpoints
    differ, take every pair of fragments across the two blocks, drop pairs of one fragment, and
    deduplicate the pairs as undirected.

    Parameters
    ----------
    topology : list of tuple of (int, int)
        The block edges.
    block_fragments : dict of int to list of int
        The fragment identifiers of each block.

    Returns
    -------
    int
        The number of distinct undirected fragment pairs.
    """
    pairs: set[frozenset[int]] = set()
    for source_block, target_block in topology:
        if source_block == target_block:
            continue
        for source in block_fragments.get(source_block, ()):
            for target in block_fragments.get(target_block, ()):
                if source != target:
                    pairs.add(frozenset((source, target)))
    return len(pairs)


def rerun(ws4: Path, runtime: Path, row: dict[str, str], out_name: str) -> dict[str, object]:
    """Run one process evaluation again and return its digests.

    Parameters
    ----------
    ws4 : Path
        The ``ws4`` executable.
    runtime : Path
        The runtime directory.
    row : dict of str to str
        The matrix row to repeat.
    out_name : str
        The output directory for the repeat.

    Returns
    -------
    dict of str to object
        The event digest and the evaluation digest of the repeat.
    """
    out = runtime / out_name
    subprocess.run(
        [
            str(ws4),
            "ecosystem",
            "run-dataset",
            "--dataset",
            str(runtime / row["dataset"]),
            "--schedule",
            str(runtime / row["schedule"]),
            "--output",
            str(out),
            "--years",
            row["years"],
            "--topology",
            str(runtime / row["topology"]),
            "--seed",
            row["seed"],
            "--json",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    events = json.loads((out / EVENTS).read_text())["event_digest"]
    evaluation = (out / EVALUATION).read_bytes()
    return {"event_digest": events, "evaluation_bytes": evaluation}


def main() -> None:
    """Run the six checks and write the report.

    Returns
    -------
    None
        The report is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True, type=Path)
    parser.add_argument("--runtime", required=True, type=Path)
    parser.add_argument("--dataset", required=True, type=str)
    parser.add_argument("--ws4", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()

    with args.matrix.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    dataset = args.runtime / args.dataset
    block_ids, fragment_ids, area = dataset_ids(dataset)
    topology = topology_edges(args.runtime / rows[0]["topology"])
    lines: list[str] = ["# Milestone verification", ""]
    lines.append(
        f"Dataset `{args.dataset}`: {len(block_ids)} blocks, {len(fragment_ids)} fragments, "
        f"{area:,.1f} ha, {len(topology)} topology edges."
    )
    lines.append("")

    # 1. schedule transfer
    lines.append("## 1. Schedule transfer")
    lines.append("")
    lines.append("| Arm | Header | Rows | Blocks | Blocks in dataset | Rows beyond horizon |")
    lines.append("| --- | --- | --- | --- | --- | --- |")
    transfer_ok = True
    seen_arms: set[str] = set()
    for row in rows:
        if row["arm"] in seen_arms:
            continue
        seen_arms.add(row["arm"])
        path = args.runtime / row["schedule"]
        header = schedule_header(path)
        if header != SCHEDULE_HEADER:
            transfer_ok = False
        schedule = read_schedule(path)
        scheduled = {int(item["block_id"]) for item in schedule}
        unknown = scheduled - block_ids
        if unknown:
            transfer_ok = False
        beyond = sum(1 for item in schedule if int(item["offset"]) >= int(row["years"]))
        lines.append(
            f"| {row['arm']} | {','.join(header)} | {len(schedule)} | {len(scheduled)} | "
            f"{len(scheduled - unknown)}/{len(scheduled)} | {beyond} |"
        )
    lines.append("")
    lines.append(
        "| Run | Scheduled blocks in horizon | Harvest events | Blocks harvested | "
        "Harvested outside the horizon schedule | Latest harvest year |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for row in rows:
        schedule = read_schedule(args.runtime / row["schedule"])
        horizon = int(row["years"])
        in_horizon = {int(item["block_id"]) for item in schedule if int(item["offset"]) < horizon}
        events = json.loads((args.runtime / row["output"] / EVENTS).read_text())["events"]
        harvest = [event for event in events if event.get("event_type") == "harvest"]
        harvested = {int(b) for event in harvest for b in (event.get("block_ids") or [])}
        outside = harvested - in_horizon
        if outside:
            transfer_ok = False
        latest = max((int(event["year"]) for event in harvest if "year" in event), default=-1)
        if latest >= horizon:
            transfer_ok = False
        lines.append(
            f"| {row['run_id']} | {len(in_horizon)} | {len(harvest)} | {len(harvested)} | "
            f"{len(outside)} | {latest} |"
        )
    lines.append("")
    lines.append(
        f"Verdict: **{'pass' if transfer_ok else 'fail'}**. Every schedule uses the `offset` "
        "header the pinned revision requires, every scheduled block exists in the dataset, no "
        "harvest event falls outside the process horizon, and every harvested block is scheduled "
        "inside that horizon. The schedules carry rows beyond the horizon because they were "
        "optimised over 30 years; those rows are not harvested in a 10-year run."
    )
    lines.append("")

    # 2. fragment identifiers
    lines.append("## 2. Fragment identifiers")
    lines.append("")
    unknown_fragments = 0
    for row in rows:
        events = json.loads((args.runtime / row["output"] / EVENTS).read_text())["events"]
        for event in events:
            for identifier in event.get("fragment_ids") or []:
                if int(identifier) not in fragment_ids:
                    unknown_fragments += 1
    lines.append(
        f"Fragment identifiers in the event logs that are absent from the dataset: "
        f"**{unknown_fragments}**."
    )
    lines.append("")
    lines.append(f"Verdict: **{'pass' if unknown_fragments == 0 else 'fail'}**.")
    lines.append("")

    # 3. spatial consistency
    lines.append("## 3. Spatial consistency")
    lines.append("")
    dangling = [edge for edge in topology if edge[0] not in block_ids or edge[1] not in block_ids]
    metadata = [read_run_metadata(args.runtime / row["output"]) for row in rows]
    reported_edges = {item["edges"] for item in metadata}
    reported_blocks = {item["blocks"] for item in metadata}
    reported_fragments = {item["fragments"] for item in metadata}
    reported_cohorts = {item["cohorts"] for item in metadata}
    block_fragments = block_fragment_map(dataset)
    expected_edges = independent_fragment_edges(topology, block_fragments)
    metadata_ok = all(
        metadata_matches_dataset(item, len(fragment_ids), len(block_ids), expected_edges)
        for item in metadata
    )
    lines.append(
        f"Block edges in the topology file: {len(topology)}, of which **{len(dangling)}** have an "
        "endpoint outside the dataset."
    )
    lines.append("")
    lines.append(
        f"Fragment-level fire edges recomputed here from that topology and the dataset's "
        f"fragment-to-block map: **{expected_edges}**. Edges reported by the process runs: "
        f"{sorted(reported_edges)}."
    )
    lines.append("")
    lines.append(
        f"Blocks reported by the process runs: {sorted(reported_blocks)}, against "
        f"{len(block_ids)} unique block identifiers in the dataset."
    )
    lines.append("")
    consistent = not dangling and metadata_ok
    lines.append(f"Verdict: **{'pass' if consistent else 'fail'}**.")
    lines.append("")
    lines.append(
        f"The run metadata reports `fragments` as {sorted(reported_fragments)} against "
        f"{len(fragment_ids)} fragment rows in the dataset, and `cohorts` as "
        f"{sorted(reported_cohorts)}. The fragment count is checked, so a run whose metadata "
        "disagrees with the dataset fails this check. The cohort count is reported for "
        "reference; the metadata defect `UBC-FRESH/ws4#1482`, which reported cohort rows under "
        "`fragments`, is fixed."
    )
    lines.append("")

    # 4. state conservation
    lines.append("## 4. State conservation")
    lines.append("")
    lines.append(
        "| Run | Event sum ha | Cumulative annual ha | Partial ha | Footprint ha | "
        "Independent annual unique ha | Estate ha | Harvest ha |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    conservation_ok = True
    for row in rows:
        events = json.loads((args.runtime / row["output"] / EVENTS).read_text())["events"]
        evaluation = json.loads((args.runtime / row["output"] / EVALUATION).read_text())
        accounts = evaluation["accounts"]
        event_sum = float(accounts["fire.burned_area_ha_event_sum_total"])
        cumulative = float(accounts["fire.burned_area_ha_cumulative_annual_total"])
        partial = float(accounts["fire.burned_area_ha_partial_total"])
        footprint = float(accounts["fire.burned_area_ha_footprint"])
        harvest_area = float(accounts["harvest.area_ha_total"])
        independent = independent_annual_unique(events, dataset)
        if (
            footprint > area * 1.0001
            or harvest_area > area * 1.0001
            or partial > cumulative + 1e-6
            or event_sum < cumulative - 1e-6
            or cumulative < footprint - 1e-6
            or abs(cumulative - independent) > 1e-6
        ):
            conservation_ok = False
        lines.append(
            f"| {row['run_id']} | {event_sum:,.1f} | {cumulative:,.1f} | {partial:,.1f} | "
            f"{footprint:,.1f} | {independent:,.1f} | {area:,.1f} | {harvest_area:,.1f} |"
        )
    lines.append("")
    lines.append(
        f"Verdict: **{'pass' if conservation_ok else 'fail'}**. Every run keeps the footprint and "
        "the harvested area inside the estate, keeps the partial area at or below the cumulative "
        "annual area, keeps the event sum at or above it, keeps the cumulative annual area at or "
        "above the footprint, and reproduces the engine's cumulative annual area from an "
        "independent count of the distinct fragments in the event log."
    )
    lines.append("")

    # 5. reproducibility
    lines.append("## 5. Reproducibility")
    lines.append("")
    first = rows[0]
    repeat = rerun(args.ws4, args.runtime, first, f"{first['output']}_repeat")
    original_events = json.loads((args.runtime / first["output"] / EVENTS).read_text())[
        "event_digest"
    ]
    original_bytes = (args.runtime / first["output"] / EVALUATION).read_bytes()
    same = (
        repeat["event_digest"] == original_events and repeat["evaluation_bytes"] == original_bytes
    )
    others = [row for row in rows if row["arm"] == first["arm"] and row["seed"] != first["seed"]]
    other = others[0] if others else None
    other_events = (
        json.loads((args.runtime / other["output"] / EVENTS).read_text())["event_digest"]
        if other is not None
        else ""
    )
    same_events = repeat["event_digest"] == original_events
    same_bytes = repeat["evaluation_bytes"] == original_bytes
    lines.append(
        f"Repeat of `{first['run_id']}`: event digest "
        f"{'identical' if same_events else 'different'}, evaluation file "
        f"{'identical' if same_bytes else 'different'}."
    )
    if other is None:
        lines.append(
            "No second seed for the same arm is in the matrix, so the cross-seed "
            "comparison could not be made."
        )
    else:
        lines.append(
            f"`{other['run_id']}` (same arm, different seed): event digest "
            f"{'identical' if other_events == original_events else 'different'}."
        )
    lines.append("")
    verdict = same and other is not None and other_events != original_events
    lines.append(f"Verdict: **{'pass' if verdict else 'fail'}**.")
    lines.append("")

    # 6. account semantics
    lines.append("## 6. Account semantics")
    lines.append("")
    missing_replays = sorted(
        {
            row["arm"]
            for row in rows
            if not (args.runtime / f"replay_{row['arm']}_filtered").is_dir()
        }
    )
    lines.append(
        "Required conventional replay evidence: "
        + (
            "missing for arms " + ", ".join(missing_replays)
            if missing_replays
            else "present for every arm"
        )
        + "."
    )
    lines.append("")
    lines.append(
        "| Run | Lane | Arm | Harvest m3, conventional, horizon | Harvest m3, process | "
        "Difference m3 | Harvest ha, process | Standing m3, process | Salvage m3 | Mortality m3 |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    semantics_ok = not missing_replays
    for row in rows:
        out = args.runtime / row["output"]
        horizon = int(row["years"])
        values = process_values(out)
        evaluation = json.loads((out / EVALUATION).read_text())
        accounts = evaluation["accounts"]
        process_harvest = float(accounts.get(HARVEST_VOLUME_LABEL, 0.0))
        harvest_area = float(accounts["harvest.area_ha_total"])
        salvage = float(accounts["salvage.volume_m3_total"])
        mortality = float(accounts["mortality.volume_m3_total"])
        replay = args.runtime / f"replay_{row['arm']}_filtered"
        conventional: float | None = None
        if replay.is_dir():
            conventional = conventional_harvest(
                replay / "product_values.csv", HARVEST_ACCOUNT, horizon
            )
        difference = None if conventional is None else process_harvest - conventional
        lane = row.get("lane", "")
        if difference is not None and lane == "nofire" and abs(difference) > 1e-3:
            semantics_ok = False
        lines.append(
            f"| {row['run_id']} | {lane or 'default'} | {row['arm']} | {cell(conventional)} | "
            f"{process_harvest:,.1f} | {cell(difference)} | {harvest_area:,.1f} | "
            f"{cell(values.get(('bridge.volume_m3', horizon - 1)))} | {salvage:,.1f} | "
            f"{mortality:,.1f} |"
        )
    lines.append("")
    lines.append(
        "Harvested volume is the compiled product account `"
        f"{HARVEST_VOLUME_LABEL}`, evaluated on the realized pre-treatment cohort state. The "
        "process path reports every compiled product label and does not sum them, because a "
        "dataset may report the same volume under more than one label. Standing volume is "
        "`bridge.volume_m3`, salvage volume is `salvage.volume_m3`, and fire mortality volume is "
        "`mortality.volume_m3`; the four are separate accounts and are never added together."
    )
    lines.append("")
    lines.append(
        "Every run is checked. In a lane without fire the harvested volume of the process path "
        "has to equal the conventional replay exactly; in a lane with fire the two differ, "
        "because the realized pre-treatment state differs from the undisturbed conventional "
        "state."
    )
    lines.append("")
    lines.append(
        f"Verdict: **{'pass' if semantics_ok else 'fail'}**."
        + (
            ""
            if not missing_replays
            else " Required replay evidence is missing for " + ", ".join(missing_replays) + "."
        )
    )
    lines.append("")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"report written to {args.out}")


if __name__ == "__main__":
    main()
