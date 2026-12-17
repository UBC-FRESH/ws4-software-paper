#!/usr/bin/env python3
"""Run the milestone matrix and record what happened.

The plan is ``experiments/run_matrix.csv``: one row per planned run, with a stable identifier, the
arm, the seed, the inputs, and the output directory. The plan is an input and is never rewritten.
The record is a separate file that holds, for every planned run, the status, the wall clock, the
exit code, and a digest of the process evaluation.

The record is rewritten after every run, so an interrupted driver keeps the outcomes it has
already made. A run is skipped when its output directory already holds a process evaluation, and
it is refused when the directory exists without one, so a rerun never overwrites a result and
never silently continues from a partial directory.

Command-line usage::

    python experiments/scripts/run_matrix.py --matrix experiments/run_matrix.csv \
        --record experiments/run_matrix_recorded.csv \
        --ws4 /path/to/ws4 --runtime /path/to/runtime
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import shlex
import subprocess
import time
from pathlib import Path

EVALUATION_FILE: str = "process_evaluation.json"
RECORD_FIELDS: tuple[str, ...] = ("status", "elapsed", "exit_code", "digest", "error")


def digest(path: Path) -> str:
    """Return the SHA-256 of a file, or an empty string when it is absent.

    Parameters
    ----------
    path : Path
        The file to digest.

    Returns
    -------
    str
        The hexadecimal digest, or an empty string.
    """
    if not path.is_file():
        return ""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_record(path: Path, fieldnames: list[str], records: list[dict[str, str]]) -> None:
    """Write the record of every run made so far.

    Parameters
    ----------
    path : Path
        The record file.
    fieldnames : list of str
        The columns of the record.
    records : list of dict of str to str
        The recorded rows.

    Returns
    -------
    None
        The record file is replaced.
    """
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, restval="", lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    temporary.replace(path)


def run_one(ws4: Path, runtime: Path, row: dict[str, str], timeout: float) -> dict[str, str]:
    """Execute one planned run and return its recorded outcome.

    Parameters
    ----------
    ws4 : Path
        The ``ws4`` executable.
    runtime : Path
        The runtime directory that holds the datasets, schedules, and outputs.
    row : dict of str to str
        One row of the run plan. An ``extra`` column, when present, is appended to the command
        as additional flags.
    timeout : float
        The wall-clock limit of one run, in seconds.

    Returns
    -------
    dict of str to str
        The row, with the status, elapsed seconds, exit code, and digest filled in.
    """
    out = runtime / row["output"]
    record = dict(row)
    if (out / EVALUATION_FILE).is_file():
        record.update(
            status="skipped-existing",
            digest=digest(out / EVALUATION_FILE),
        )
        return record
    if out.exists():
        record.update(
            status="blocked-partial",
            error="output directory exists without an evaluation",
        )
        return record

    command = [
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
        *shlex.split(row.get("extra", "")),
    ]
    started = time.perf_counter()
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, check=False, timeout=timeout
        )
    except subprocess.TimeoutExpired:
        record.update(
            status="timeout",
            elapsed=f"{time.perf_counter() - started:.2f}",
            error=f"no completion within {timeout:.0f} s",
        )
        return record
    elapsed = time.perf_counter() - started

    record.update(
        status="ok" if completed.returncode == 0 else "failed",
        elapsed=f"{elapsed:.2f}",
        exit_code=str(completed.returncode),
        digest=digest(out / EVALUATION_FILE),
    )
    if completed.returncode != 0:
        record["error"] = (completed.stderr or completed.stdout).strip()[-400:]
    return record


def main() -> None:
    """Run every planned run and write the record.

    Returns
    -------
    None
        The record file is written after every run.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True, type=Path, help="run plan CSV, never rewritten")
    parser.add_argument("--record", required=True, type=Path, help="run record CSV to write")
    parser.add_argument("--ws4", required=True, type=Path, help="ws4 executable")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--timeout", type=float, default=900.0, help="per-run wall-clock limit")
    args = parser.parse_args()

    with args.matrix.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    fieldnames = [*list(rows[0]), *RECORD_FIELDS]

    records: list[dict[str, str]] = []
    for row in rows:
        record = run_one(args.ws4, args.runtime, row, args.timeout)
        records.append(record)
        write_record(args.record, fieldnames, records)
        run_id = record["run_id"]
        status = record["status"]
        elapsed = record.get("elapsed", "")
        short_digest = record["digest"][:12]
        print(f"{run_id:<28} {status:<18} {elapsed:>9} {short_digest}", flush=True)


if __name__ == "__main__":
    main()
