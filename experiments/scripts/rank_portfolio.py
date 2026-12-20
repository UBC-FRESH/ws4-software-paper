#!/usr/bin/env python3
"""Rank the portfolio under H0 and H1 and select the schedules for held-out evaluation.

H0 is the deterministic ranking: the first-decade harvested volume of the conventional replay.
H1 is the process-ensemble ranking: the mean harvested volume over the training tapes, with the
lower-tail CVaR at alpha 0.2 as the tie-break. Both objectives are frozen in
``experiments/configs/e9d_hybrid.yaml``.

Command-line usage::

    python experiments/scripts/rank_portfolio.py --portfolio experiments/portfolio/portfolio.csv \
        --record experiments/run_matrix_e9d_train_recorded.csv --runtime /path/to/runtime \
        --out paper/results/e9d_ranking.csv
"""

from __future__ import annotations

import argparse
import csv
import statistics
from pathlib import Path

from _values import as_float, as_int

HARVEST_LABEL: str = "product.HarvestedVolume.managed.Total.CC"
CVAR_ALPHA: float = 0.2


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


def harvested_volume(run_dir: Path) -> float:
    """Return the harvested volume of one process run.

    Parameters
    ----------
    run_dir : Path
        The run directory.

    Returns
    -------
    float
        The value of the compiled harvested-volume account, or zero when it is absent.
    """
    accounts = run_dir / "process_evaluation_accounts.csv"
    if not accounts.is_file():
        return 0.0
    for row in read_rows(accounts):
        if row["account"] == HARVEST_LABEL:
            return as_float(row["value"], "value")
    return 0.0


def lower_tail_cvar(values: list[float], alpha: float) -> float:
    """Return the mean of the lowest ``alpha`` share of a sample.

    Parameters
    ----------
    values : list of float
        The sample.
    alpha : float
        The lower-tail share.

    Returns
    -------
    float
        The lower-tail conditional value at risk.
    """
    if not values:
        return 0.0
    ordered = sorted(values)
    count = max(1, int(len(ordered) * alpha))
    return float(statistics.fmean(ordered[:count]))


def main() -> None:
    """Write the H0 and H1 rankings and the selection.

    Returns
    -------
    None
        The ranking table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--record", required=True, type=Path, help="training run record CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--out", required=True, type=Path, help="ranking CSV to write")
    parser.add_argument(
        "--h0-table",
        type=Path,
        default=None,
        help="CSV that carries the H0 value per candidate, for a replay under another policy",
    )
    parser.add_argument("--h0-column", default="decade1_m3", help="H0 column of --h0-table")
    parser.add_argument(
        "--feasible-column",
        default=None,
        help="column of --h0-table that records whether the candidate met its decadal band",
    )
    args = parser.parse_args()

    overrides: dict[str, float] = {}
    feasibility: dict[str, str] = {}
    if args.h0_table is not None:
        for row in read_rows(args.h0_table):
            overrides[row["candidate"]] = as_float(row[args.h0_column], args.h0_column)
            if args.feasible_column is not None:
                feasibility[row["candidate"]] = row.get(args.feasible_column, "")

    manifest = {row["candidate"]: row for row in read_rows(args.portfolio)}
    record = read_rows(args.record)
    tapes: dict[str, list[float]] = {}
    for row in record:
        if row.get("status") != "ok":
            continue
        tapes.setdefault(row["arm"], []).append(harvested_volume(args.runtime / row["output"]))

    table: list[dict[str, object]] = []
    for candidate, row in manifest.items():
        if row["accepted"] != "True":
            continue
        values = tapes.get(candidate, [])
        table.append(
            {
                "candidate": candidate,
                "level": row["level"],
                "spatial": row["spatial"],
                "seed": row["seed"],
                "h0_decade1_m3": overrides.get(
                    candidate, as_float(row["decade1_m3"], "decade1_m3")
                ),
                "conventional_feasible": feasibility.get(candidate, row.get("feasible", "")),
                "h1_tapes": len(values),
                "h1_mean_m3": round(statistics.fmean(values), 1) if values else 0.0,
                "h1_cvar_m3": round(lower_tail_cvar(values, CVAR_ALPHA), 1),
                "h1_min_m3": round(min(values), 1) if values else 0.0,
                "h1_max_m3": round(max(values), 1) if values else 0.0,
            }
        )

    h0 = sorted(table, key=lambda item: -as_float(item["h0_decade1_m3"], "h0_decade1_m3"))
    h1 = sorted(
        table,
        key=lambda item: (
            -as_float(item["h1_mean_m3"], "h1_mean_m3"),
            -as_float(item["h1_cvar_m3"], "h1_cvar_m3"),
        ),
    )
    h0_rank = {item["candidate"]: index + 1 for index, item in enumerate(h0)}
    h1_rank = {item["candidate"]: index + 1 for index, item in enumerate(h1)}
    for item in table:
        item["h0_rank"] = h0_rank[item["candidate"]]
        item["h1_rank"] = h1_rank[item["candidate"]]
        item["rank_change"] = as_int(item["h0_rank"], "h0_rank") - as_int(
            item["h1_rank"], "h1_rank"
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(table, key=lambda item: as_int(item["h1_rank"], "h1_rank")))

    selected: list[str] = [str(h1[0]["candidate"])]
    if str(h0[0]["candidate"]) != str(h1[0]["candidate"]):
        selected.append(str(h0[0]["candidate"]))
    else:
        selected.append(str(h1[1]["candidate"]))
    print(f"ranked {len(table)} schedules -> {args.out}")
    print(f"H0 top: {h0[0]['candidate']} ({h0[0]['h0_decade1_m3']:,.0f} m3)")
    print(f"H1 top: {h1[0]['candidate']} ({h1[0]['h1_mean_m3']:,.0f} m3 mean)")
    print("selected for held-out:", ", ".join(selected))
    for item in sorted(table, key=lambda entry: as_int(entry["h1_rank"], "h1_rank"))[:5]:
        print(
            f"  H1 #{item['h1_rank']} {item['candidate']:<22} mean={item['h1_mean_m3']:>10,.0f} "
            f"cvar={item['h1_cvar_m3']:>10,.0f} H0 rank={item['h0_rank']}"
        )


if __name__ == "__main__":
    main()
