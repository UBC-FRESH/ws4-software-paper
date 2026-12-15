#!/usr/bin/env python3
"""Run the published WS4 release over real forest-estate instances and record the results.

Each instance is simulated with its own official schedule over a 100-year horizon. The script
records the scale of the instance, the harvest the schedule achieves against its target, and the
wall clock of the run, and writes one row per instance to ``paper/instance_results.csv``.

Command-line usage::

    python paper/sweep_instances.py --ws4 /path/to/ws4 --workspace /path/to/instances

The instances are read from the workspace directory, and every run writes into a scratch directory
so that no instance directory is modified.
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import time
from pathlib import Path

import pyarrow.parquet as pq

INSTANCES: tuple[str, ...] = (
    "tsa27",
    "tsa31",
    "tsa02",
    "tsa18",
    "tsa23",
    "tsa13",
    "tsa29",
    "tsa08",
)
HORIZON_YEARS: int = 100
PERIOD_YEARS: int = 10
RESULTS_CSV: Path = Path(__file__).resolve().parent / "instance_results.csv"
HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"
AREA_ACCOUNT: str = "feature.Area.managed"


def read_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV file into a list of row dictionaries.

    Parameters
    ----------
    path : Path
        The CSV file to read.

    Returns
    -------
    list of dict of str to str
        One dictionary per row, keyed by the header names.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def harvest_by_offset(product_csv: Path) -> dict[int, float]:
    """Sum the harvested volume account for each offset in a run's product values.

    Parameters
    ----------
    product_csv : Path
        The ``product_values.csv`` file of a run directory.

    Returns
    -------
    dict of int to float
        The harvested volume for each offset that appears in the file.
    """
    totals: dict[int, float] = {}
    for row in read_rows(product_csv):
        if row["account"] != HARVEST_ACCOUNT:
            continue
        offset = int(row["offset"])
        totals[offset] = totals.get(offset, 0.0) + float(row["value"])
    return totals


def dataset_area(dataset: Path) -> float:
    """Sum the fragment areas of a compiled dataset.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    float
        The total area of the compiled fragments, in hectares.
    """
    table = pq.read_table(dataset / "fragments.parquet", columns=["area_ha"])
    return float(sum(table.column("area_ha").to_pylist()))


def source_fragment_count(instance: Path, name: str) -> int:
    """Count the fragments in the instance's own source inventory.

    Parameters
    ----------
    instance : Path
        The instance directory.
    name : str
        Instance name, such as ``tsa02``.

    Returns
    -------
    int
        The number of rows in the source fragment file, or ``-1`` when the file is absent.
    """
    candidate = instance / "output" / f"{name}_ws4_fragments_official.parquet"
    if candidate.exists():
        return pq.read_metadata(candidate).num_rows
    return -1


def managed_area(account_csv: Path) -> float:
    """Read the managed area from a run's account values.

    Parameters
    ----------
    account_csv : Path
        The ``account_values.csv`` file of a run directory.

    Returns
    -------
    float
        The managed area in hectares at the pre-simulation snapshot.
    """
    for row in read_rows(account_csv):
        if row["account"] == AREA_ACCOUNT and int(row["offset"]) == -1:
            return float(row["value"])
    return float("nan")


def run_instance(ws4: Path, workspace: Path, scratch: Path, name: str) -> dict[str, object]:
    """Simulate one instance and return its result row.

    Parameters
    ----------
    ws4 : Path
        Path to the ``ws4`` command-line executable.
    workspace : Path
        Directory that holds the instance directories.
    scratch : Path
        Directory that receives the run output.
    name : str
        Instance name, such as ``tsa02``.

    Returns
    -------
    dict of str to object
        One result row, ready to be written to the results file.
    """
    instance = workspace / f"{name}-tsr-instance"
    dataset = instance / "output" / "ws4_official"
    schedule = instance / "output" / "schedules" / "reconstructed_greedy_official.csv"
    summary = json.loads((instance / "output" / "ws4_schedule_summary_official.json").read_text())
    out = scratch / name

    started = time.perf_counter()
    subprocess.run(
        [
            str(ws4),
            "simulate",
            "--dataset",
            str(dataset),
            "--schedule",
            str(schedule),
            "--years",
            str(HORIZON_YEARS),
            "--out",
            str(out),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    seconds = time.perf_counter() - started

    harvest = harvest_by_offset(out / "product_values.csv")
    periods = sorted(harvest)
    annual = [harvest[offset] / PERIOD_YEARS for offset in periods]
    target = float(summary["target_m3_per_year"])
    deviation = (
        max(abs(value - target) / target for value in annual) * 100 if annual else float("nan")
    )

    return {
        "instance": name,
        "fragments": pq.read_metadata(dataset / "fragments.parquet").num_rows,
        "blocks": pq.read_metadata(dataset / "blocks.parquet").num_rows,
        "source_fragments": source_fragment_count(instance, name),
        "dataset_area_ha": round(dataset_area(dataset)),
        "managed_area_ha": round(managed_area(out / "account_values.csv")),
        "initial_standing_m3": round(float(summary["initial_managed_standing_m3"])),
        "target_m3_per_year": round(target),
        "scheduled_blocks": int(summary["scheduled_blocks"]),
        "periods": len(periods),
        "horizon_years": HORIZON_YEARS,
        "harvest_per_period_min_m3": round(min(harvest.values())) if harvest else 0,
        "harvest_per_period_max_m3": round(max(harvest.values())) if harvest else 0,
        "annual_equivalent_min_m3": round(min(annual)) if annual else 0,
        "annual_equivalent_max_m3": round(max(annual)) if annual else 0,
        "max_deviation_percent": round(deviation, 3),
        "wall_clock_seconds": round(seconds, 2),
    }


def main() -> None:
    """Run the selected instances and write the results file.

    Each row is appended as soon as its instance finishes, so that a failure on a large instance
    does not lose the rows already recorded.

    Returns
    -------
    None
        The results are written to :data:`RESULTS_CSV`.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ws4", required=True, type=Path, help="path to the ws4 executable")
    parser.add_argument("--workspace", required=True, type=Path, help="directory of the instances")
    parser.add_argument("--scratch", required=True, type=Path, help="directory for run output")
    parser.add_argument(
        "--instances",
        nargs="*",
        default=list(INSTANCES),
        help="instance names to run (default: every instance in the module list)",
    )
    parser.add_argument(
        "--append",
        action="store_true",
        help="append to an existing results file instead of replacing it",
    )
    args = parser.parse_args()

    args.scratch.mkdir(parents=True, exist_ok=True)
    for index, name in enumerate(args.instances):
        row = run_instance(args.ws4, args.workspace, args.scratch, name)
        write_header = not (args.append and RESULTS_CSV.exists()) and index == 0
        mode = "a" if args.append or index > 0 else "w"
        with RESULTS_CSV.open(mode, encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(row), lineterminator="\n")
            if write_header:
                writer.writeheader()
            writer.writerow(row)
        print(row, flush=True)


if __name__ == "__main__":
    main()
