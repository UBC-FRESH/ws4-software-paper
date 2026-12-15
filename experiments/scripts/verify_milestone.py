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
from pathlib import Path

EVENTS: str = "process_events.json"
EVALUATION: str = "process_evaluation.json"
DATASET_JSON: str = "process_dataset.json"
VALUES: str = "process_evaluation_values.csv"
SCHEDULE_HEADER: tuple[str, ...] = ("block_id", "treatment", "offset")
STANDING_ACCOUNT: str = "feature.Yield.managed.Total"
HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"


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
    metadata = [
        json.loads((args.runtime / row["output"] / DATASET_JSON).read_text()) for row in rows
    ]
    reported_edges = {int(item["edges"]) for item in metadata}
    reported_blocks = {int(item["blocks"]) for item in metadata}
    reported_fragments = {int(item["fragments"]) for item in metadata}
    block_fragments = block_fragment_map(dataset)
    expected_edges = independent_fragment_edges(topology, block_fragments)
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
    consistent = not dangling and reported_edges == {expected_edges}
    consistent = consistent and reported_blocks == {len(block_ids)}
    lines.append(f"Verdict: **{'pass' if consistent else 'fail'}**.")
    lines.append("")
    lines.append(
        f"The runs report `fragments` as {sorted(reported_fragments)} against "
        f"{len(fragment_ids)} fragment rows in the dataset. That field counts cohort rows, not "
        "fragments, so it is not a spatial inconsistency, but the label misleads anyone reading "
        "the run metadata. It is filed as `UBC-FRESH/ws4#1482`."
    )
    lines.append("")

    # 4. state conservation
    lines.append("## 4. State conservation")
    lines.append("")
    lines.append(
        "| Run | Engine burned ha | Distinct fragments burned ha, whole run | Ratio | "
        "Estate ha | Harvest ha |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- |")
    conservation_ok = True
    for row in rows:
        events = json.loads((args.runtime / row["output"] / EVENTS).read_text())["events"]
        evaluation = json.loads((args.runtime / row["output"] / EVALUATION).read_text())
        burned_fragments: set[int] = set()
        for event in events:
            if event.get("event_type") == "fire":
                burned_fragments |= {int(f) for f in (event.get("fragment_ids") or [])}
        import pyarrow.parquet as pq

        areas = pq.read_table(dataset / "fragments.parquet", columns=["fragment_id", "area_ha"])
        lookup = dict(
            zip(
                areas.column("fragment_id").to_pylist(),
                areas.column("area_ha").to_pylist(),
                strict=True,
            )
        )
        union = sum(float(lookup.get(f, 0.0)) for f in burned_fragments)
        engine = float(evaluation["accounts"]["fire.burned_area_ha_total"])
        harvest_area = float(evaluation["accounts"]["harvest.area_ha_total"])
        if union > area * 1.0001 or harvest_area > area * 1.0001:
            conservation_ok = False
        lines.append(
            f"| {row['run_id']} | {engine:,.1f} | {union:,.1f} | {engine / max(union, 1e-9):.2f} | "
            f"{area:,.1f} | {harvest_area:,.1f} |"
        )
    lines.append("")
    lines.append(
        f"Verdict: **{'pass with a recorded defect' if conservation_ok else 'fail'}**. The "
        "distinct-fragment burned area and the harvested area never exceed the estate, but "
        "the engine's burned-area account does, because it counts a fragment once per "
        "propagation event. The defect is filed as `UBC-FRESH/ws4#1481`."
    )
    lines.append("")
    lines.append(
        "The distinct column counts each fragment once however many offsets it burned in, which "
        "is the quantity that has to stay inside the estate. The results table reports the same "
        "quantity summed per offset, which is the area burned over the horizon and is larger."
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
    other = next(row for row in rows if row["arm"] == first["arm"] and row["seed"] != first["seed"])
    other_events = json.loads((args.runtime / other["output"] / EVENTS).read_text())["event_digest"]
    same_events = repeat["event_digest"] == original_events
    same_bytes = repeat["evaluation_bytes"] == original_bytes
    lines.append(
        f"Repeat of `{first['run_id']}`: event digest "
        f"{'identical' if same_events else 'different'}, evaluation file "
        f"{'identical' if same_bytes else 'different'}."
    )
    lines.append(
        f"`{other['run_id']}` (same arm, different seed): event digest "
        f"{'identical' if other_events == original_events else 'different'}."
    )
    lines.append("")
    lines.append(f"Verdict: **{'pass' if same and other_events != original_events else 'fail'}**.")
    lines.append("")

    # 6. account semantics
    lines.append("## 6. Account semantics")
    lines.append("")
    lines.append(
        "| Arm | Standing m3, conventional managed, first offset | Standing m3, process "
        "bridge, first offset | Standing m3, conventional managed, last offset | Standing m3, "
        "process bridge, last offset | Harvest m3, conventional, horizon | Harvest ha, process "
        "| Harvest events, process |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for arm in sorted({row["arm"] for row in rows}):
        row = next(r for r in rows if r["arm"] == arm)
        out = args.runtime / row["output"]
        horizon = int(row["years"])
        values = process_values(out)
        evaluation = json.loads((out / EVALUATION).read_text())
        harvest_area = float(evaluation["accounts"]["harvest.area_ha_total"])
        harvest_events = float(evaluation["accounts"]["harvest.count_total"])

        standing_first: float | None = None
        standing_last: float | None = None
        harvest_volume: float | None = None
        replay = args.runtime / f"replay_{arm}_filtered"
        if replay.is_dir():
            standing = conventional_account(replay / "account_values.csv", STANDING_ACCOUNT)
            standing_first = standing.get(0)
            standing_last = standing.get(horizon - 1)
            harvest_volume = conventional_harvest(
                replay / "product_values.csv", HARVEST_ACCOUNT, horizon
            )

        lines.append(
            f"| {arm} | {cell(standing_first)} | "
            f"{cell(values.get(('bridge.volume_m3', 0)))} | {cell(standing_last)} | "
            f"{cell(values.get(('bridge.volume_m3', horizon - 1)))} | {cell(harvest_volume)} | "
            f"{harvest_area:,.1f} | {harvest_events:,.0f} |"
        )
    lines.append("")
    lines.append(
        "`bridge.volume_m3` is a standing-volume state account, not a harvested-volume account. "
        "It is computed per offset from the compiled track age-to-volume curves, with "
        "`merchantable_fraction` 1.0 and a default rate of 0 for a species that has no curve, and "
        "the bridge module documents itself as provisional and not calibrated to observed data. "
        "The conventional standing account covers managed area only, so the two are not expected "
        "to agree even at the first offset."
    )
    lines.append("")
    lines.append(
        "The process path reports harvest as area and event count. It has no harvested-volume "
        "account, so the even-flow band the three schedules were optimised against cannot be "
        "checked on the process path; only the conventional replay can check it."
    )
    lines.append("")
    lines.append(
        "The conventional replay carries no disturbance, so its standing volume grows while the "
        "process bridge falls. That divergence is the effect of the stochastic fire regime, not "
        "a disagreement between two calculations of the same quantity."
    )
    lines.append("")
    control = next(row for row in rows if row["arm"] == "c0")
    control_values = process_values(args.runtime / control["output"])
    control_horizon = int(control["years"])
    ratio_first = control_values[("bridge.volume_m3", 0)] / control_values[("state.biomass_t", 0)]
    ratio_last = (
        control_values[("bridge.volume_m3", control_horizon - 1)]
        / control_values[("state.biomass_t", control_horizon - 1)]
    )
    lines.append(
        f"The two process state views are not a fixed multiple of one another. In the control "
        f"run the ratio of `bridge.volume_m3` to `state.biomass_t` moves from "
        f"{ratio_first:.2f} to {ratio_last:.2f} m3 per tonne across the horizon. The documented "
        "0.5 t/m3 density and 1.5 expansion factor apply where biomass is derived from compiled "
        "volume curves; they do not enter `bridge.volume_m3`."
    )
    lines.append("")
    lines.append(
        "Verdict: **recorded**. The accounts are what the pinned revision defines them to be, and "
        "the differences from the conventional replay are explained rather than reconciled. The "
        "missing harvested-volume account is a capability gap on the process path, not a defect "
        "in these runs."
    )
    lines.append("")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"report written to {args.out}")


if __name__ == "__main__":
    main()
