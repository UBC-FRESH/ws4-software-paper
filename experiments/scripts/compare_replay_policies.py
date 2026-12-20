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


def product_by_year(path: Path) -> dict[int, dict[str, float]]:
    """Return the product values of a replay, by year and account.

    Parameters
    ----------
    path : Path
        The replay directory.

    Returns
    -------
    dict of int to dict of str to float
        The value of each product account in each year.
    """
    by_year: dict[int, dict[str, float]] = {}
    for row in read_rows(path / "product_values.csv"):
        year = int(row["offset"])
        account = str(row["account"])
        bucket = by_year.setdefault(year, {})
        bucket[account] = bucket.get(account, 0.0) + float(row["value"])
    return by_year


def areas_by_year(path: Path) -> dict[int, dict[str, float]]:
    """Return the areas of a treatment report, by year.

    Parameters
    ----------
    path : Path
        The treatment report CSV.

    Returns
    -------
    dict of int to dict of str to float
        The summed areas of each year.
    """
    by_year: dict[int, dict[str, float]] = {}
    for row in read_rows(path):
        year = int(row["offset"])
        bucket = by_year.setdefault(year, {})
        for key, value in row.items():
            if key.endswith("_area_ha"):
                bucket[key] = bucket.get(key, 0.0) + float(value)
    return by_year


def final_state(path: Path) -> dict[int, tuple[int, int]]:
    """Return each fragment's final track and age.

    Parameters
    ----------
    path : Path
        The final-state CSV.

    Returns
    -------
    dict of int to tuple of (int, int)
        The track and age of each fragment.
    """
    return {
        int(row["fragment_id"]): (int(row["track_id"]), int(row["offset"]))
        for row in read_rows(path)
    }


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
    parser.add_argument(
        "--by-year-out",
        type=Path,
        default=None,
        help="optional CSV with one row per candidate and year",
    )
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    rows: list[dict[str, object]] = []
    year_rows: list[dict[str, object]] = []
    for entry in read_rows(args.portfolio):
        candidate = entry["candidate"]
        schedule = args.portfolio.parent / entry["schedule"]
        archived = args.runtime / entry["replay"]
        band = float(entry["band_m3"])
        record: dict[str, object] = {"candidate": candidate, "band_m3": band}
        per_policy_products: dict[str, dict[int, dict[str, float]]] = {}
        per_policy_areas: dict[str, dict[int, dict[str, float]]] = {}
        per_policy_state: dict[str, dict[int, tuple[int, int]]] = {}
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
                    "--final-state",
                    str(out / "final_state.csv"),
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
            per_policy_products[policy] = product_by_year(out)
            per_policy_areas[policy] = areas_by_year(out / "treatment_report.csv")
            per_policy_state[policy] = final_state(out / "final_state.csv")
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
        legacy_state = per_policy_state[LEGACY]
        strict_state = per_policy_state[STRICT]
        shared = set(legacy_state) & set(strict_state)
        record["fragments_compared"] = len(shared)
        record["fragments_track_changed"] = sum(
            1 for key in shared if legacy_state[key][0] != strict_state[key][0]
        )
        record["fragments_age_changed"] = sum(
            1 for key in shared if legacy_state[key][1] != strict_state[key][1]
        )
        record["max_age_difference"] = max(
            (abs(legacy_state[key][1] - strict_state[key][1]) for key in shared), default=0
        )
        legacy_products = per_policy_products[LEGACY]
        strict_products = per_policy_products[STRICT]
        legacy_areas = per_policy_areas[LEGACY]
        strict_areas = per_policy_areas[STRICT]
        for year in sorted(set(legacy_products) | set(strict_products)):
            legacy_year = legacy_products.get(year, {})
            strict_year = strict_products.get(year, {})
            legacy_area = legacy_areas.get(year, {})
            strict_area = strict_areas.get(year, {})
            year_rows.append(
                {
                    "candidate": candidate,
                    "year": year,
                    "legacy_harvest_m3": round(legacy_year.get(HARVEST_ACCOUNT, 0.0), 3),
                    "strict_harvest_m3": round(strict_year.get(HARVEST_ACCOUNT, 0.0), 3),
                    "legacy_product_total": round(sum(legacy_year.values()), 3),
                    "strict_product_total": round(sum(strict_year.values()), 3),
                    "legacy_treated_area_ha": round(legacy_area.get("treated_area_ha", 0.0), 3),
                    "strict_treated_area_ha": round(strict_area.get("treated_area_ha", 0.0), 3),
                    "strict_refused_outside_area_ha": round(
                        strict_area.get("status_outside_area_ha", 0.0), 3
                    ),
                }
            )
        rows.append(record)
        print(
            f"  {candidate:<20} legacy decade1 {record['legacy_decade1_m3']:>10,.0f} "
            f"strict decade1 {record['strict_decade1_m3']:>10,.0f} "
            f"legacy feasible {record['legacy_feasible']} "
            f"strict feasible {record['strict_feasible']} "
            f"residual {record.get('legacy_product_residual_m3')}"
        )

    if args.by_year_out is not None:
        args.by_year_out.parent.mkdir(parents=True, exist_ok=True)
        with args.by_year_out.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(year_rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(year_rows)
        print(f"per-year comparison {len(year_rows)} rows -> {args.by_year_out}")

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
