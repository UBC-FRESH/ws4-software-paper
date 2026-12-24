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

    combined_holdout: list[dict[str, object]] = []
    holdout_fields: list[str] = []
    for prefix, label in PREFIXES:
        for row in read_rows(results / f"holdout_summary_{prefix}.csv"):
            if not holdout_fields:
                holdout_fields = ["instance", "comparison", *list(row)]
            combined_holdout.append({"instance": label, "comparison": "selected", **row})
        extra_summary = results / f"holdout_summary_{prefix}_open.csv"
        if extra_summary.is_file():
            for row in read_rows(extra_summary):
                combined_holdout.append({"instance": label, "comparison": "open_policy", **row})
    write_rows(results / "holdout_summary_all.csv", holdout_fields, combined_holdout)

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

    audit_rows: list[dict[str, object]] = []
    refusal_summary: list[dict[str, object]] = []
    for prefix, label in PREFIXES:
        portfolio: dict[str, dict[str, str]] = {}
        portfolio_path = (
            Path(__file__).resolve().parents[2]
            / "experiments"
            / f"portfolio_replacement_{prefix}"
            / "portfolio.csv"
        )
        for row in read_rows(portfolio_path):
            portfolio[row["candidate"]] = row
        admissibility = {
            row["candidate"]: row for row in read_rows(results / f"admissibility_{prefix}.csv")
        }
        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        roles: dict[str, str] = {
            selection["selected_first"]: "selected_first",
            selection["selected_second"]: "selected_second",
        }
        open_summary = results / f"holdout_summary_{prefix}_open.csv"
        if open_summary.is_file():
            open_selection = read_rows(open_summary)[0]
            for role_key, field in (
                ("open_comparison_first", "selected_first"),
                ("open_comparison_second", "selected_second"),
            ):
                candidate = open_selection[field]
                if candidate not in roles:
                    roles[candidate] = role_key
                else:
                    roles[candidate] = f"{roles[candidate]};{role_key}"
        fireoff = {
            row["candidate"]: row for row in read_rows(results / f"fire_off_parity_{prefix}.csv")
        }
        refused_values = [
            float(row["process_refused_area_ha"])
            for row in fireoff.values()
            if row.get("process_refused_area_ha", "") != ""
        ]
        max_fraction_row = max(
            fireoff.values(),
            key=lambda row: float(row.get("process_refused_fraction_of_managed", 0.0) or 0.0),
        )
        refusal_summary.append(
            {
                "instance": label,
                "admissible_schedules": sum(
                    1 for row in admissibility.values() if row["admissible"] == "True"
                ),
                "fireoff_checked_schedules": len(fireoff),
                "nonzero_refusal_schedules": sum(1 for value in refused_values if value > 0.0),
                "refused_area_min_ha": round(min(refused_values), 3) if refused_values else 0.0,
                "refused_area_max_ha": round(max(refused_values), 3) if refused_values else 0.0,
                "refused_area_total_ha": round(sum(refused_values), 3),
                "max_refused_fraction_of_managed": round(
                    float(max_fraction_row.get("process_refused_fraction_of_managed", 0.0)), 6
                ),
                "max_refused_fraction_candidate": max_fraction_row["candidate"],
                "all_harvest_matches": int(all(row["matches"] == "1" for row in fireoff.values())),
                "all_scheduled_area_matches": int(
                    all(row.get("scheduled_area_matches", "1") == "1" for row in fireoff.values())
                ),
                "all_refused_area_matches": int(
                    all(row.get("refused_area_matches", "1") == "1" for row in fireoff.values())
                ),
            }
        )
        for candidate, fire_row in fireoff.items():
            entry = portfolio.get(candidate, {})
            check = admissibility.get(candidate, {})
            audit_rows.append(
                {
                    "instance": label,
                    "candidate": candidate,
                    "level": entry.get("level", ""),
                    "spatial": entry.get("spatial", ""),
                    "seed": entry.get("seed", ""),
                    "selection_role": roles.get(candidate, ""),
                    "portfolio_decade1_m3": entry.get("decade1_m3", ""),
                    "band_m3": entry.get("band_m3", ""),
                    "feasible": entry.get("feasible", ""),
                    "admissible": check.get("admissible", ""),
                    "fire_off_tape": fire_row["tape"],
                    "fire_off_process_harvest_m3": fire_row["process_harvest_m3"],
                    "fire_off_conventional_harvest_m3": fire_row["conventional_harvest_m3"],
                    "difference_harvest_m3": fire_row["difference_harvest_m3"],
                    "process_minus_portfolio_decade1_m3": fire_row.get(
                        "process_minus_portfolio_decade1_m3", ""
                    ),
                    "process_harvest_area_ha": fire_row["process_harvest_area_ha"],
                    "conventional_harvest_area_ha": fire_row["conventional_harvest_area_ha"],
                    "difference_harvest_area_ha": fire_row["difference_harvest_area_ha"],
                    "process_scheduled_area_ha": fire_row["process_scheduled_area_ha"],
                    "process_managed_area_ha": fire_row.get("process_managed_area_ha", ""),
                    "process_unmanaged_area_ha": fire_row.get("process_unmanaged_area_ha", ""),
                    "process_refused_area_ha": fire_row["process_refused_area_ha"],
                    "process_refused_fraction_of_managed": fire_row.get(
                        "process_refused_fraction_of_managed", ""
                    ),
                    "process_fire_count": fire_row["process_fire_count"],
                    "matches": fire_row["matches"],
                    "scheduled_area_matches": fire_row.get("scheduled_area_matches", ""),
                    "refused_area_matches": fire_row.get("refused_area_matches", ""),
                }
            )
    write_rows(
        results / "fire_off_deterministic_audit.csv",
        list(audit_rows[0]),
        audit_rows,
    )
    write_rows(
        results / "fire_off_refusal_summary.csv",
        list(refusal_summary[0]),
        refusal_summary,
    )
    print(f"wrote combined tables -> {results}")


if __name__ == "__main__":
    main()
