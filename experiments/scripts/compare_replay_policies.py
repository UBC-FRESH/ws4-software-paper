#!/usr/bin/env python3
r"""Replay the 16 conventional schedules under both eligibility policies and compare them.

The corrected engine resolves a treatment against the age a fragment has before the event. The
conventional replay is deterministic and has no disturbance, so this is the cleanest place to
see what the correction changes: per-decade harvest, treated area, the area refused by reason,
and whether a candidate still meets its decadal band. The legacy replay is also compared, row by
row, with the archived replay made before the correction, so a change in legacy behaviour would
show up as a residual rather than pass unnoticed.

Command-line usage::

    python experiments/scripts/compare_replay_policies.py --runtime /path/to/runtime \
        --dataset subset_1000 --portfolio experiments/portfolio/portfolio.csv \
        --out paper/results/e9d_conventional_replay_policy.csv
"""

from __future__ import annotations

import argparse
import csv
import shutil
import subprocess
from pathlib import Path

LEGACY: str = "legacy"
STRICT: str = "strict"

HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"
PERIOD_WIDTH: int = 10
YEARS: int = 30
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


def decadal_harvest(out: Path) -> list[float]:
    """Return the harvested volume of each decade of a replay.

    Parameters
    ----------
    out : Path
        The replay directory.

    Returns
    -------
    list of float
        The harvested volume of each decade.
    """
    totals = [0.0] * (YEARS // PERIOD_WIDTH)
    for row in read_rows(out / "product_values.csv"):
        if row["account"] != HARVEST_ACCOUNT:
            continue
        index = int(row["offset"]) // PERIOD_WIDTH
        if 0 <= index < len(totals):
            totals[index] += float(row["value"])
    return totals


def account_map(path: Path) -> dict[tuple[int, str], float]:
    """Return the values of an account CSV keyed by offset and account.

    Parameters
    ----------
    path : Path
        The CSV file.

    Returns
    -------
    dict of (int, str) to float
        The values.
    """
    return {
        (int(row["offset"]), str(row["account"])): float(row["value"]) for row in read_rows(path)
    }


def residual(left: Path, right: Path) -> tuple[float, int]:
    """Return the largest difference between two account CSVs and the cells compared.

    Parameters
    ----------
    left : Path
        The first CSV.
    right : Path
        The second CSV.

    Returns
    -------
    tuple of (float, int)
        The largest absolute difference and the number of cells compared.
    """
    first, second = account_map(left), account_map(right)
    keys = set(first) | set(second)
    return (
        max((abs(first.get(key, 0.0) - second.get(key, 0.0)) for key in keys), default=0.0),
        len(keys),
    )


def report_areas(path: Path) -> dict[str, float]:
    """Return the areas of a treatment report, summed over every row.

    Parameters
    ----------
    path : Path
        The treatment report CSV.

    Returns
    -------
    dict of str to float
        The summed areas.
    """
    totals: dict[str, float] = {}
    for row in read_rows(path):
        for key, value in row.items():
            if key.endswith("_area_ha"):
                totals[key] = totals.get(key, 0.0) + float(value)
    return totals


def main() -> None:
    """Replay every candidate under both policies and write the comparison.

    Returns
    -------
    None
        The comparison table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, help="compiled dataset directory name")
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--ws4", required=True, type=Path, help="ws4 executable")
    parser.add_argument("--out", required=True, type=Path, help="comparison CSV to write")
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    rows: list[dict[str, object]] = []
    for entry in read_rows(args.portfolio):
        candidate = entry["candidate"]
        schedule = args.portfolio.parent / entry["schedule"]
        archived = args.runtime / entry["replay"]
        band = float(entry["band_m3"])
        record: dict[str, object] = {"candidate": candidate, "band_m3": band}
        for policy in (LEGACY, STRICT):
            out = args.runtime / f"policy_replay_{candidate}_{policy}"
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
                    str(YEARS),
                    "--out",
                    str(out),
                    "--treatment-eligibility",
                    policy,
                    "--treatment-report",
                    str(out / "treatment_report.csv"),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            harvest = decadal_harvest(out)
            areas = report_areas(out / "treatment_report.csv")
            for index, value in enumerate(harvest, start=1):
                record[f"{policy}_decade{index}_m3"] = round(value, 3)
            record[f"{policy}_feasible"] = all(
                band * (1.0 - BAND) <= value <= band * (1.0 + BAND) for value in harvest
            )
            for name, value in sorted(areas.items()):
                record[f"{policy}_{name}"] = round(value, 3)
            if policy == LEGACY and (archived / "product_values.csv").is_file():
                product_residual, product_cells = residual(
                    out / "product_values.csv", archived / "product_values.csv"
                )
                account_residual, account_cells = residual(
                    out / "account_values.csv", archived / "account_values.csv"
                )
                record["legacy_product_residual_m3"] = round(product_residual, 9)
                record["legacy_product_cells"] = product_cells
                record["legacy_account_residual"] = round(account_residual, 9)
                record["legacy_account_cells"] = account_cells
        rows.append(record)
        print(
            f"  {candidate:<20} legacy decade1 {record['legacy_decade1_m3']:>10,.0f} "
            f"strict decade1 {record['strict_decade1_m3']:>10,.0f} "
            f"legacy feasible {record['legacy_feasible']} "
            f"strict feasible {record['strict_feasible']} "
            f"residual {record.get('legacy_product_residual_m3')}"
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fieldnames: list[str] = []
    for row in rows:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"compared {len(rows)} candidates -> {args.out}")


if __name__ == "__main__":
    main()
