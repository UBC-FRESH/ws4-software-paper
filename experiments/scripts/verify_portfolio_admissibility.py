#!/usr/bin/env python3
r"""Verify a portfolio's admissibility with an independent strict replay.

The portfolio builder accepts a candidate on the replay it ran itself. This script replays every
candidate again, independently, under the strict policy, and records what the replay shows: each
decade's harvested volume against its band, and the opening and green-up violations on the blocks
the replay actually treated. A candidate that misses a target is reported as unattainable; no
target is changed here.

Command-line usage::

    python experiments/scripts/verify_portfolio_admissibility.py \
        --portfolio experiments/portfolio_v3/portfolio.csv --runtime /path/to/runtime \
        --dataset subset_1000 --ws4 ./ws4pin/bin/ws4 --years 30 \
        --out paper/results/e9d_v3_admissibility.csv
"""

from __future__ import annotations

import argparse
import csv
import shutil
import subprocess
from pathlib import Path

from _values import as_float, as_int
from audit_portfolio_spatial import (
    MAX_OPENING_HA,
    MIN_GREEN_UP_YEARS,
    block_areas,
    block_edges,
    green_up_violations,
    opening_violations,
)

HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"
PERIOD_WIDTH: int = 10
BAND: float = 0.05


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


def decadal_harvest(out: Path, years: int) -> list[float]:
    """Return the harvested volume of each decade of a replay.

    Parameters
    ----------
    out : Path
        The replay directory.
    years : int
        The horizon.

    Returns
    -------
    list of float
        The harvested volume of each decade.
    """
    totals = [0.0] * (years // PERIOD_WIDTH)
    for row in read_rows(out / "product_values.csv"):
        if row["account"] != HARVEST_ACCOUNT:
            continue
        index = as_int(row["offset"], "offset") // PERIOD_WIDTH
        if 0 <= index < len(totals):
            totals[index] += as_float(row["value"], "value")
    return totals


def realized_violations(
    report: Path, edges: list[tuple[int, int]], areas: dict[int, float]
) -> tuple[int, int]:
    """Return the opening and green-up violations on the blocks a replay treated.

    Parameters
    ----------
    report : Path
        The treatment report CSV.
    edges : list of tuple of (int, int)
        The block adjacency edges.
    areas : dict of int to float
        The area of each block.

    Returns
    -------
    tuple of (int, int)
        The opening violations and the green-up violations.
    """
    by_year: dict[int, list[int]] = {}
    by_block: dict[int, list[int]] = {}
    for row in read_rows(report):
        if as_float(row.get("treated_area_ha", 0.0), "treated_area_ha") <= 0.0:
            continue
        year = as_int(row["offset"], "offset")
        block = as_int(row["block_id"], "block_id")
        by_year.setdefault(year, []).append(block)
        by_block.setdefault(block, []).append(year)
    return (
        len(opening_violations(by_year, edges, areas, MAX_OPENING_HA)),
        len(green_up_violations(by_block, edges, MIN_GREEN_UP_YEARS)),
    )


def main() -> None:
    """Replay every candidate independently and write the admissibility table.

    Returns
    -------
    None
        The table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, help="compiled dataset directory name")
    parser.add_argument("--ws4", required=True, type=Path, help="ws4 executable")
    parser.add_argument("--years", type=int, default=30, help="replay horizon")
    parser.add_argument(
        "--eligibility",
        default="strict",
        choices=("strict", "legacy", "block"),
        help="treatment eligibility policy for the independent replay",
    )
    parser.add_argument(
        "--replay-prefix",
        default="admissibility_",
        help="runtime directory prefix for the independent replays",
    )
    parser.add_argument("--out", required=True, type=Path, help="admissibility CSV to write")
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    areas = block_areas(dataset)
    edges = block_edges(dataset / "topology.csv")

    rows: list[dict[str, object]] = []
    for entry in read_rows(args.portfolio):
        candidate = entry["candidate"]
        schedule = args.portfolio.parent / entry["schedule"]
        band = as_float(entry["band_m3"], "band_m3")
        out = args.runtime / f"{args.replay_prefix}{candidate}"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        subprocess.run(
            [
                str(args.ws4),
                "simulate",
                "--dataset",
                str(dataset),
                "--schedule",
                str(schedule),
                "--years",
                str(args.years),
                "--out",
                str(out),
                "--treatment-eligibility",
                args.eligibility,
                "--treatment-report",
                str(out / "treatment_report.csv"),
                "--final-state",
                str(out / "final_state.csv"),
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        harvest = decadal_harvest(out, args.years)
        openings, green_up = realized_violations(out / "treatment_report.csv", edges, areas)
        within = [band * (1.0 - BAND) <= value <= band * (1.0 + BAND) for value in harvest]
        constrained = entry["spatial"] == "spatial"
        spatial_ok = (openings == 0 and green_up == 0) if constrained else True
        rows.append(
            {
                "candidate": candidate,
                "spatial": entry["spatial"],
                "band_m3": round(band, 1),
                **{f"decade{index + 1}_m3": round(value, 1) for index, value in enumerate(harvest)},
                **{
                    f"decade{index + 1}_deviation": round((value - band) / band, 4)
                    for index, value in enumerate(harvest)
                },
                "decades_within_band": all(within),
                "opening_violations": openings,
                "green_up_violations": green_up,
                "spatial_enforced": constrained,
                "spatial_ok": spatial_ok,
                "admissible": all(within) and spatial_ok,
            }
        )
        print(
            f"  {candidate:<20} within band {all(within)!s:<5} openings {openings:>3} "
            f"green-up {green_up:>4} admissible {rows[-1]['admissible']}"
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    admissible = sum(1 for row in rows if row["admissible"])
    print(f"admissible {admissible} of {len(rows)} -> {args.out}")


if __name__ == "__main__":
    main()
