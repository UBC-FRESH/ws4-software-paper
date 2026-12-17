#!/usr/bin/env python3
"""Write one treatment's rows of a schedule as a schedule the pinned engine accepts.

The conventional optimiser writes every treatment it scheduled, including fuel treatments that do
not contribute to the timber target. A conventional arm is one treatment, so this script filters
the optimiser's schedule down to that treatment and rewrites it with the ``offset`` header the
pinned revision requires. Row order and values are preserved.

Command-line usage::

    python experiments/scripts/filter_schedule.py --schedule opt_s1/schedule.csv \
        --treatment CC --out experiments/configs/sched_s1_cc.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

HEADER: tuple[str, ...] = ("block_id", "treatment", "offset")


def filter_rows(source: Path, treatment: str) -> list[dict[str, str]]:
    """Return the rows of a schedule that carry one treatment.

    Parameters
    ----------
    source : Path
        The schedule CSV to read.
    treatment : str
        The treatment to keep.

    Returns
    -------
    list of dict of str to str
        The kept rows, in file order.
    """
    with source.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return [row for row in rows if row["treatment"] == treatment]


def write_schedule(path: Path, rows: list[dict[str, str]]) -> None:
    """Write schedule rows with the pinned header.

    Parameters
    ----------
    path : Path
        The file to write.
    rows : list of dict of str to str
        The rows to write.

    Returns
    -------
    None
        The schedule file is written.
    """
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(HEADER)
        for row in rows:
            writer.writerow([row["block_id"], row["treatment"], row["offset"]])


def main() -> None:
    """Filter one schedule and write the result.

    Returns
    -------
    None
        The filtered schedule is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schedule", required=True, type=Path, help="schedule CSV to filter")
    parser.add_argument("--treatment", required=True, help="treatment to keep")
    parser.add_argument("--out", required=True, type=Path, help="schedule CSV to write")
    args = parser.parse_args()

    rows = filter_rows(args.schedule, args.treatment)
    write_schedule(args.out, rows)
    print(f"{len(rows)} rows with treatment {args.treatment} -> {args.out}")


if __name__ == "__main__":
    main()
