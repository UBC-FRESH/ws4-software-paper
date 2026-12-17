#!/usr/bin/env python3
r"""Derive a run plan that replays the same inputs under a named eligibility policy.

The corrected engine resolves a treatment against the age a cohort has before the event, so a
replay can be run under the strict policy or under the named permissive legacy policy on the
same schedules, tapes, and dataset. This script copies a plan, renames its run identifiers and
output directories, and appends the policy flag, so the new runs cannot overwrite the archived
ones.

Command-line usage::

    python experiments/scripts/derive_policy_plan.py --matrix experiments/run_matrix_e9d_train.csv \
        --policy strict --out experiments/run_matrix_e9d_train_strict.csv
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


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


def derive(row: dict[str, str], policy: str) -> dict[str, str]:
    """Return one row of the derived plan.

    Parameters
    ----------
    row : dict of str to str
        The source row.
    policy : str
        The eligibility policy, ``strict`` or ``legacy``.

    Returns
    -------
    dict of str to str
        The derived row, with a new run identifier, output directory, and extra flag.
    """
    derived = dict(row)
    derived["run_id"] = f"{row['run_id']}-{policy}"
    derived["output"] = f"{row['output']}_{policy}"
    extra = row.get("extra", "").strip()
    flag = f"--treatment-eligibility {policy}"
    derived["extra"] = f"{extra} {flag}".strip()
    return derived


def main() -> None:
    """Write the derived plan.

    Returns
    -------
    None
        The plan is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", required=True, type=Path, help="source plan CSV")
    parser.add_argument("--policy", required=True, choices=("strict", "legacy"))
    parser.add_argument("--out", required=True, type=Path, help="derived plan CSV")
    args = parser.parse_args()

    rows = read_rows(args.matrix)
    derived = [derive(row, args.policy) for row in rows]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(derived)
    print(f"derived {len(derived)} runs under {args.policy} -> {args.out}")
    print(f"  first run {derived[0]['run_id']} -> {derived[0]['output']} [{derived[0]['extra']}]")


if __name__ == "__main__":
    main()
