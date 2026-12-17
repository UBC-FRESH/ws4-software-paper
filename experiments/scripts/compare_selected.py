#!/usr/bin/env python3
"""Compare the selected schedules on the held-out tapes.

The comparison is paired by seed: for every held-out tape the difference between the two selected
schedules is computed, and the report gives the mean difference, its standard error, and the
share of tapes on which the sign favours each schedule. The ranking was frozen before these runs
were made.

Command-line usage::

    python experiments/scripts/compare_selected.py \
        --record experiments/run_matrix_e9d_heldout_recorded.csv \
        --portfolio experiments/portfolio/portfolio.csv --runtime /path/to/runtime \
        --selected "L100-open-s42,L120-open-s7" \
        --out paper/results/e9d_heldout_comparison.csv
"""

from __future__ import annotations

import argparse
import csv
import statistics
from pathlib import Path

from _values import as_float

HARVEST_LABEL: str = "product.HarvestedVolume.managed.Total.CC"
BIOMASS_LABEL: str = "state.biomass_t"
FOOTPRINT_LABEL: str = "fire.burned_area_ha_footprint"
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


def run_metrics(run_dir: Path) -> dict[str, float]:
    """Return the outcomes of one process run.

    Parameters
    ----------
    run_dir : Path
        The run directory.

    Returns
    -------
    dict of str to float
        Harvested volume, final live biomass, and burned footprint.
    """
    accounts = {
        row["account"]: as_float(row["value"], "value")
        for row in read_rows(run_dir / "process_evaluation_accounts.csv")
    }
    return {
        "harvest_m3": accounts.get(HARVEST_LABEL, 0.0),
        "biomass_t": accounts.get(BIOMASS_LABEL, 0.0),
        "footprint_ha": accounts.get(FOOTPRINT_LABEL, 0.0),
    }


def main() -> None:
    """Write the paired held-out comparison.

    Returns
    -------
    None
        The comparison is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True, type=Path, help="held-out run record CSV")
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--selected", required=True, help="comma-separated candidates")
    parser.add_argument("--out", required=True, type=Path, help="CSV to write")
    args = parser.parse_args()

    selected = [name.strip() for name in args.selected.split(",") if name.strip()]
    if len(selected) != 2:
        raise SystemExit("exactly two selected schedules are compared")
    bands = {
        row["candidate"]: as_float(row["band_m3"], "band_m3")
        for row in read_rows(args.portfolio)
        if row["candidate"] in selected
    }

    per_seed: dict[int, dict[str, dict[str, float]]] = {}
    for row in read_rows(args.record):
        if row.get("status") != "ok" or row["arm"] not in selected:
            continue
        metrics = run_metrics(args.runtime / row["output"])
        band = bands.get(row["arm"], 0.0)
        metrics["attained"] = (
            1.0
            if band > 0.0 and band * (1.0 - BAND) <= metrics["harvest_m3"] <= band * (1.0 + BAND)
            else 0.0
        )
        per_seed.setdefault(int(row["seed"]), {})[row["arm"]] = metrics

    rows: list[dict[str, object]] = []
    for seed in sorted(per_seed):
        pair = per_seed[seed]
        if len(pair) != 2:
            continue
        first, second = selected
        record: dict[str, object] = {"seed": seed}
        for name in selected:
            for key, value in pair[name].items():
                record[f"{name}_{key}"] = round(value, 3)
        for key in ("harvest_m3", "biomass_t", "footprint_ha", "attained"):
            record[f"difference_{key}"] = round(pair[first][key] - pair[second][key], 3)
        rows.append(record)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"paired tapes {len(rows)} -> {args.out}")
    for key in ("harvest_m3", "biomass_t", "footprint_ha", "attained"):
        differences = [as_float(row[f"difference_{key}"], "difference") for row in rows]
        mean = statistics.fmean(differences)
        error = (
            statistics.stdev(differences) / (len(differences) ** 0.5)
            if len(differences) > 1
            else 0.0
        )
        positive = sum(1 for value in differences if value > 0.0)
        print(
            f"  {key:<14} mean difference {mean:>12,.2f}  standard error {error:>10,.2f}  "
            f"tapes favouring {selected[0]}: {positive}/{len(differences)}"
        )
    for name in selected:
        attained = [as_float(row[f"{name}_attained"], "attained") for row in rows]
        harvest = [as_float(row[f"{name}_harvest_m3"], "harvest_m3") for row in rows]
        print(
            f"  {name:<22} mean harvest {statistics.fmean(harvest):>10,.0f} m3  "
            f"target attainment {statistics.fmean(attained) * 100:.0f} percent"
        )


if __name__ == "__main__":
    main()
