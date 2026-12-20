#!/usr/bin/env python3
"""Run a run plan with several drivers in parallel and merge their records.

The driver refuses to overwrite an output directory, so a plan can be split into disjoint chunks
and driven concurrently. The merged record keeps the row order of the original plan, so a merged
record is comparable with a sequential one.

Command-line usage::

    python experiments/scripts/run_plan_parallel.py --matrix experiments/run_matrix_e9d_train.csv \
        --record experiments/run_matrix_e9d_train_recorded.csv --ws4 /path/to/ws4 \
        --runtime /path/to/runtime --workers 6
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from pathlib import Path

DRIVER: Path = Path(__file__).resolve().parent / "run_matrix.py"


def read_rows(path: Path) -> list[dict[str, str]]:
    """Read a plan into row mappings.

    Parameters
    ----------
    path : Path
        The plan CSV.

    Returns
    -------
    list of dict of str to str
        The rows.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_rows(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    """Write rows to a CSV.

    Parameters
    ----------
    path : Path
        The file to write.
    fieldnames : list of str
        The column names.
    rows : list of dict of str to str
        The rows to write.

    Returns
    -------
    None
        The CSV is written.
    """
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def chunk_rows(rows: list[dict[str, str]], workers: int) -> list[list[dict[str, str]]]:
    """Split rows into round-robin chunks.

    Parameters
    ----------
    rows : list of dict of str to str
        The plan rows.
    workers : int
        The number of chunks.

    Returns
    -------
    list of list of dict of str to str
        The chunks, in plan order.
    """
    return [rows[index::workers] for index in range(workers) if rows[index::workers]]


def main() -> None:
    """Drive a plan in parallel and merge the records.

    Returns
    -------
    None
        The merged record is written to the record path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True, type=Path, help="run plan CSV")
    parser.add_argument("--record", required=True, type=Path, help="merged record CSV")
    parser.add_argument("--ws4", required=True, type=Path, help="ws4 executable")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--workers", type=int, default=4, help="parallel drivers")
    args = parser.parse_args()

    rows = read_rows(args.matrix)
    fieldnames = list(rows[0])
    chunks = chunk_rows(rows, max(1, args.workers))
    stem = args.record.with_suffix("")

    processes: list[tuple[Path, subprocess.Popen[str]]] = []
    for index, chunk in enumerate(chunks):
        chunk_plan = Path(f"{stem}_chunk{index}.csv")
        chunk_record = Path(f"{stem}_chunk{index}_recorded.csv")
        write_rows(chunk_plan, fieldnames, chunk)
        command = [
            sys.executable,
            str(DRIVER),
            "--matrix",
            str(chunk_plan),
            "--record",
            str(chunk_record),
            "--ws4",
            str(args.ws4),
            "--runtime",
            str(args.runtime),
        ]
        processes.append((chunk_record, subprocess.Popen(command, text=True)))

    for _record, process in processes:
        process.wait()

    recorded: dict[str, dict[str, str]] = {}
    for chunk_record, _process in processes:
        if not chunk_record.is_file():
            continue
        for row in read_rows(chunk_record):
            recorded[row["run_id"]] = row
    merged = [recorded[row["run_id"]] for row in rows if row["run_id"] in recorded]
    if merged:
        write_rows(args.record, list(merged[0]), merged)
    print(f"chunks {len(chunks)} | merged runs {len(merged)} of {len(rows)} -> {args.record}")


if __name__ == "__main__":
    main()
