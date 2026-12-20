#!/usr/bin/env python3
"""Derive the pilot harvest reference and write the three conventional target files.

The public TSA23 bundle ships fuel-treatment targets only, so it carries no conventional timber
target. This script derives a pilot reference from the subset itself: the increase in managed
standing volume over the first decade of the no-action run. It then writes one even-flow target
file per arm, each a band around that reference scaled by the arm's factor.

The reference is a pilot value, not the estate's documented harvest target. The band, the account,
and the period layout are fixed here so that the target files are reproducible from one replay.

Command-line usage::

    python experiments/scripts/build_targets.py --replay replay_c0_filtered \
        --out-dir experiments/configs
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

STANDING_ACCOUNT: str = "feature.Yield.managed.Total"
HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"
ARMS: tuple[tuple[str, str, float, str], ...] = (
    ("s1", "targets_s1_timber.yaml", 1.0, "S1 timber"),
    ("s2", "targets_s2_spatial.yaml", 1.0, "S2 spatial"),
    ("s3", "targets_s3_low.yaml", 0.8, "S3 low harvest"),
)


def standing_by_offset(replay: Path, account: str) -> dict[int, float]:
    """Read one account of a conventional replay by offset.

    Parameters
    ----------
    replay : Path
        The replay directory.
    account : str
        The account name.

    Returns
    -------
    dict of int to float
        The value at each offset.
    """
    values: dict[int, float] = {}
    with (replay / "account_values.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["account"] == account:
                values[int(row["offset"])] = float(row["value"])
    return values


def decadal_reference(values: dict[int, float], period_width: int) -> float:
    """Return the standing-volume increase over the first period of a no-action run.

    Parameters
    ----------
    values : dict of int to float
        The standing account by offset.
    period_width : int
        The number of years in one period.

    Returns
    -------
    float
        The reference, rounded to a whole cubic metre.
    """
    return float(round(values[period_width - 1] - values[0]))


def target_rows(
    reference: float, scale: float, band: float, years: int, period_width: int, label: str
) -> list[dict[str, object]]:
    """Build the target rows of one arm.

    Parameters
    ----------
    reference : float
        The decadal reference in cubic metres.
    scale : float
        The factor applied to the reference.
    band : float
        The half-width of the band as a fraction of the target.
    years : int
        The schedule horizon in years.
    period_width : int
        The number of years in one period.
    label : str
        The arm label used in the note.

    Returns
    -------
    list of dict of str to object
        One row per period.
    """
    target = reference * scale
    periods = years // period_width
    rows: list[dict[str, object]] = []
    for period in range(1, periods + 1):
        rows.append(
            {
                "account": HARVEST_ACCOUNT,
                "period": period,
                "year": period * period_width,
                "period_width": period_width,
                "flow": "",
                "minimum": round(target * (1.0 - band), 1),
                "maximum": round(target * (1.0 + band), 1),
                "min_weight": 1.0,
                "max_weight": 1.0,
                "shape": "linear",
                "normalization": "none",
                "priority": 1,
                "active": True,
                "notes": f"{label}: even-flow band within 5 percent of the decadal reference.",
                "index": period - 1,
            }
        )
    return rows


def write_targets(path: Path, rows: list[dict[str, object]]) -> None:
    """Write target rows as the targets YAML the optimiser reads.

    Parameters
    ----------
    path : Path
        The file to write.
    rows : list of dict of str to object
        The target rows.

    Returns
    -------
    None
        The targets file is written.
    """
    body = "targets:\n"
    body += "\n".join(
        "- " + "\n  ".join(f"{key}: {json.dumps(value)}" for key, value in row.items())
        for row in rows
    )
    path.write_text(body + "\n", encoding="utf-8")


def main() -> None:
    """Write the target file of every arm.

    Returns
    -------
    None
        The target files are written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", required=True, type=Path, help="no-action replay directory")
    parser.add_argument("--out-dir", required=True, type=Path, help="directory for target files")
    parser.add_argument("--years", type=int, default=30, help="schedule horizon in years")
    parser.add_argument("--period-width", type=int, default=10, help="years per period")
    parser.add_argument("--band", type=float, default=0.05, help="half-width of the band")
    args = parser.parse_args()

    values = standing_by_offset(args.replay, STANDING_ACCOUNT)
    reference = decadal_reference(values, args.period_width)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for _, filename, scale, label in ARMS:
        rows = target_rows(reference, scale, args.band, args.years, args.period_width, label)
        write_targets(args.out_dir / filename, rows)
        print(f"{label}: band {rows[0]['minimum']} to {rows[0]['maximum']} -> {filename}")
    print(f"decadal reference {reference:,.0f} m3 from {args.replay}")


if __name__ == "__main__":
    main()
