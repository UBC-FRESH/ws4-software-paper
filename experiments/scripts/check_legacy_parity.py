#!/usr/bin/env python3
r"""Check that the corrected engine reproduces the archived permissive runs under legacy.

The 440 archived runs were made before treatments were resolved by pre-event age. The corrected
engine keeps that behaviour under the named ``legacy`` policy, so a legacy replay of the same
schedule and tape must reproduce the archived accounts exactly. This script replays a sample
under ``legacy`` and reports the largest difference in every account cell, so the archived runs
stand as the permissive side of the paired comparison rather than as an unverifiable artefact.

Command-line usage::

    python experiments/scripts/check_legacy_parity.py \
        --record experiments/run_matrix_e9d_parity_legacy_recorded.csv \
        --runtime /path/to/runtime --out paper/results/e9d_legacy_parity.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from _values import as_float, as_int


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


def accounts(path: Path) -> dict[str, float]:
    """Return the account values of one run.

    Parameters
    ----------
    path : Path
        The run directory.

    Returns
    -------
    dict of str to float
        The value of each account.
    """
    return {
        row["account"]: as_float(row["value"], "value")
        for row in read_rows(path / "process_evaluation_accounts.csv")
    }


def main() -> None:
    """Compare every legacy replay with its archived run and write the table.

    Returns
    -------
    None
        The comparison table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True, type=Path, help="legacy run record CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--out", required=True, type=Path, help="parity CSV to write")
    args = parser.parse_args()

    rows: list[dict[str, object]] = []
    for row in read_rows(args.record):
        output = row["output"]
        archived = output.removesuffix("_legacy")
        new = accounts(args.runtime / output)
        old = accounts(args.runtime / archived)
        keys = set(new) | set(old)
        largest = max((abs(new.get(key, 0.0) - old.get(key, 0.0)) for key in keys), default=0.0)
        rows.append(
            {
                "run_id": row["run_id"],
                "arm": row["arm"],
                "tape": row["seed"],
                "status": row["status"],
                "legacy_output": output,
                "archived_output": archived,
                "accounts_compared": len(keys),
                "max_abs_difference": round(largest, 12),
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    cells = sum(as_int(row["accounts_compared"], "accounts_compared") for row in rows)
    worst = max(as_float(row["max_abs_difference"], "max_abs_difference") for row in rows)
    print(f"compared {len(rows)} runs, {cells} account cells -> {args.out}")
    print(f"largest difference {worst:.12f}")
    if worst > 0.0:
        print("WARNING: the legacy policy no longer reproduces the archived runs")


if __name__ == "__main__":
    main()
