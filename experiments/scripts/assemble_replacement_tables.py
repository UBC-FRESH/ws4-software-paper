#!/usr/bin/env python3
"""Assemble combined replacement-experiment summary tables.

Combines the per-instance ranking-group, candidate-status, hold-out, no-action and
selected-schedule volume/area summaries into tidy files carrying an ``instance`` column.

Command-line usage::

    python experiments/scripts/assemble_replacement_tables.py \
        --results paper/results/block_eligibility_replacement
"""

from __future__ import annotations

import argparse
import csv
import statistics
from pathlib import Path

PREFIXES: tuple[tuple[str, str], ...] = (("tsa23", "tsa23"), ("tsa29", "tsa29"))


def mean_field(rows: list[dict[str, str]], field: str) -> float:
    """Return the arithmetic mean of one CSV column.

    Parameters
    ----------
    rows : list of dict of str to str
        The CSV rows.
    field : str
        Column name to average.

    Returns
    -------
    float
        The mean value, or zero for an empty input.
    """
    if not rows:
        return 0.0
    return float(statistics.fmean(float(row[field]) for row in rows))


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


def write_rows(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    """Write rows to a CSV with LF endings.

    Parameters
    ----------
    path : Path
        Destination path.
    fieldnames : list of str
        Column order.
    rows : list of dict of str to object
        Rows to write.

    Returns
    -------
    None
        The file is written.
    """
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def combine(results: Path, stem: str, out_name: str) -> None:
    """Combine one per-instance CSV into a file with an instance column.

    Parameters
    ----------
    results : Path
        Results directory.
    stem : str
        Filename stem before the instance suffix.
    out_name : str
        Output filename.

    Returns
    -------
    None
        The combined file is written.
    """
    combined: list[dict[str, object]] = []
    fieldnames: list[str] = []
    for prefix, label in PREFIXES:
        for row in read_rows(results / f"{stem}_{prefix}.csv"):
            if not fieldnames:
                fieldnames = ["instance", *list(row)]
            combined.append({"instance": label, **row})
    write_rows(results / out_name, fieldnames, combined)


def main() -> None:
    """Write all combined replacement summary tables.

    Returns
    -------
    None
        Summary tables are written into the results directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, type=Path, help="results directory")
    args = parser.parse_args()
    results = args.results

    combine(results, "ranking", "ranking_all.csv")
    combine(results, "ranking_groups", "summary_by_instance_regime.csv")
    combine(results, "candidate_status", "candidate_status_all.csv")
    combine(results, "holdout_summary", "holdout_summary_all.csv")

    no_action: list[dict[str, object]] = []
    loss_rows: list[dict[str, object]] = []
    for prefix, label in PREFIXES:
        control = read_rows(results / f"no_action_control_{prefix}.csv")
        if control:
            no_action.append(
                {
                    "instance": label,
                    "tapes": len(control),
                    "harvested_volume_m3_mean": round(
                        mean_field(control, "harvested_volume_m3"), 3
                    ),
                    "biomass_t_mean": round(mean_field(control, "biomass_t"), 3),
                    "fuel_t_mean": round(mean_field(control, "fuel_t"), 3),
                    "snag_t_mean": round(mean_field(control, "snag_t"), 3),
                    "burned_footprint_unique_ha_mean": round(
                        mean_field(control, "burned_footprint_unique_ha"), 3
                    ),
                    "burned_footprint_engine_ha_mean": round(
                        mean_field(control, "burned_footprint_engine_ha"), 3
                    ),
                    "fire_count_mean": round(mean_field(control, "fire_count"), 3),
                    "mortality_volume_m3_mean": round(
                        mean_field(control, "mortality_volume_m3"), 3
                    ),
                    "salvage_volume_m3_mean": round(mean_field(control, "salvage_volume_m3"), 3),
                }
            )

        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        outcomes = read_rows(results / f"screening_outcomes_{prefix}.csv")
        control_biomass = mean_field(control, "biomass_t") if control else 0.0
        for role, candidate in (
            ("selected_first", selection["selected_first"]),
            ("selected_second", selection["selected_second"]),
        ):
            rows = [row for row in outcomes if row["candidate"] == candidate]
            if not rows:
                continue

            deterministic = float(rows[0]["deterministic_decade1_m3"])
            harvest = mean_field(rows, "harvested_volume_m3")
            scheduled = mean_field(rows, "scheduled_area_ha")
            managed = mean_field(rows, "managed_area_ha")
            unmanaged = mean_field(rows, "unmanaged_area_ha")
            refused = mean_field(rows, "block_refused_area_ha")
            ineligible = mean_field(rows, "ineligible_managed_area_ha")
            harvest_area = mean_field(rows, "harvest_area_ha")
            loss_rows.append(
                {
                    "instance": label,
                    "role": role,
                    "candidate": candidate,
                    "screening_tapes": len(rows),
                    "deterministic_decade1_m3": round(deterministic, 3),
                    "screening_mean_harvest_m3": round(harvest, 3),
                    "screening_volume_shortfall_m3": round(deterministic - harvest, 3),
                    "screening_shortfall_fraction": (
                        round((deterministic - harvest) / deterministic, 6)
                        if deterministic > 0.0
                        else 0.0
                    ),
                    "screening_attainment_share": round(mean_field(rows, "attained"), 6),
                    "scheduled_area_ha": round(scheduled, 3),
                    "managed_area_ha": round(managed, 3),
                    "unmanaged_area_ha": round(unmanaged, 3),
                    "harvest_area_ha": round(harvest_area, 3),
                    "block_refused_area_ha": round(refused, 3),
                    "ineligible_managed_area_ha": round(ineligible, 3),
                    "refused_fraction_of_managed": (
                        round(refused / managed, 6) if managed > 0.0 else 0.0
                    ),
                    "area_balance_residual_ha": round(
                        scheduled - harvest_area - refused - unmanaged, 6
                    ),
                    "screening_mean_biomass_t": round(mean_field(rows, "biomass_t"), 3),
                    "no_action_mean_biomass_t": round(control_biomass, 3),
                    "biomass_difference_vs_control_t": round(
                        mean_field(rows, "biomass_t") - control_biomass, 3
                    ),
                    "screening_mean_mortality_volume_m3": round(
                        mean_field(rows, "mortality_volume_m3"), 3
                    ),
                    "screening_mean_salvage_volume_m3": round(
                        mean_field(rows, "salvage_volume_m3"), 3
                    ),
                    "screening_mean_product_AT_m3": round(mean_field(rows, "product_AT_m3"), 3),
                    "screening_mean_product_PL_m3": round(mean_field(rows, "product_PL_m3"), 3),
                    "screening_mean_product_FDI_m3": round(mean_field(rows, "product_FDI_m3"), 3),
                    "screening_mean_product_PLI_m3": round(mean_field(rows, "product_PLI_m3"), 3),
                    "screening_mean_product_SX_m3": round(mean_field(rows, "product_SX_m3"), 3),
                    "screening_mean_burned_footprint_unique_ha": round(
                        mean_field(rows, "burned_footprint_unique_ha"), 3
                    ),
                    "screening_mean_burned_footprint_engine_ha": round(
                        mean_field(rows, "burned_footprint_engine_ha"), 3
                    ),
                }
            )
    write_rows(
        results / "no_action_control_summary.csv",
        list(no_action[0]),
        no_action,
    )
    write_rows(
        results / "selected_screening_accounting.csv",
        list(loss_rows[0]),
        loss_rows,
    )
    print(f"wrote combined tables -> {results}")


if __name__ == "__main__":
    main()
