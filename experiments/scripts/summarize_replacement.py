#!/usr/bin/env python3
r"""Build the replacement experiment's candidate, ranking, refusal and holdout tables.

The script reads the regenerated portfolios, independent admissibility replays, screening
records, screen outcomes and (when available) holdout and fire-off records. It writes all
replacement CSVs with explicit units and denominators, including refusal events, regime
rankings, paired holdout differences with confidence intervals and a fire-off parity check.

Command-line usage::

    python experiments/scripts/summarize_replacement.py \
        --runtime /path/to/runtime --dataset subset_1000 --prefix tsa23 \
        --portfolio experiments/portfolio_replacement_tsa23/portfolio.csv \
        --admissibility paper/results/block_eligibility_replacement/admissibility_tsa23.csv \
        --screening-record experiments/run_matrix_replacement_screen_tsa23_recorded.csv \
        --holdout-record experiments/run_matrix_replacement_holdout_tsa23_recorded.csv \
        --fireoff-record experiments/run_matrix_replacement_fireoff_tsa23_recorded.csv \
        --noaction-record experiments/run_matrix_replacement_noaction_tsa23_recorded.csv \
        --revision 0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9 \
        --out-dir paper/results/block_eligibility_replacement
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

HARVEST_LABEL: str = "product.HarvestedVolume.managed.Total.CC"
PERIOD_WIDTH: int = 10
BAND: float = 0.05
CVAR_ALPHA: float = 0.2
GRADE_FIELDS: tuple[str, ...] = (
    "harvested_volume_m3",
    "harvest_area_ha",
    "biomass_t",
    "burned_footprint_unique_ha",
    "attained",
)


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
    """Write rows to CSV with LF endings.

    Parameters
    ----------
    path : Path
        The destination path.
    fieldnames : list of str
        The column order.
    rows : list of dict of str to object
        The rows to write.

    Returns
    -------
    None
        The file is written.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def fragment_areas(dataset: Path) -> dict[int, float]:
    """Read the fragment area lookup.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    dict of int to float
        Fragment identifier to area in hectares.
    """
    import pyarrow.parquet as pq

    table = pq.read_table(dataset / "fragments.parquet", columns=["fragment_id", "area_ha"])
    return {
        int(identifier): float(area)
        for identifier, area in zip(
            table.column("fragment_id").to_pylist(),
            table.column("area_ha").to_pylist(),
            strict=True,
        )
    }


def read_events(out: Path) -> list[dict[str, object]]:
    """Read the event list of one process run.

    Parameters
    ----------
    out : Path
        The run directory.

    Returns
    -------
    list of dict of str to object
        The events.
    """
    payload = json.loads((out / "process_events.json").read_text(encoding="utf-8"))
    return list(payload["events"])


def harvest_areas(events: list[dict[str, object]]) -> dict[str, float]:
    """Sum the harvest-event area attributes of one run.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.

    Returns
    -------
    dict of str to float
        The summed area attributes, in hectares.
    """
    totals: dict[str, float] = defaultdict(float)
    for event in events:
        if event.get("event_type") != "harvest":
            continue
        attributes = event.get("attributes")
        if not isinstance(attributes, dict):
            continue
        for key, value in attributes.items():
            if (
                key.endswith("_area_ha")
                and isinstance(value, (int, float))
                and not isinstance(value, bool)
            ):
                totals[str(key)] += float(value)
    return dict(totals)


def harvest_event_rows(
    out: Path, row: dict[str, str], areas: dict[int, float]
) -> list[dict[str, object]]:
    """Return one published row per harvest event of one run.

    Parameters
    ----------
    out : Path
        The run directory.
    row : dict of str to str
        The run record row.
    areas : dict of int to float
        Fragment areas.

    Returns
    -------
    list of dict of str to object
        Per-event rows with area attributes.
    """
    rows: list[dict[str, object]] = []
    for event in read_events(out):
        if event.get("event_type") != "harvest":
            continue
        attributes = event.get("attributes")
        if not isinstance(attributes, dict):
            continue
        record: dict[str, object] = {
            "run_id": row["run_id"],
            "candidate": row["arm"],
            "tape": row["seed"],
            "year": int(str(event.get("year", 0))),
            "treatment": str(attributes.get("treatment", "")),
            "blocks": len(event.get("block_ids") or []),
            "product_volume_m3": round(float(attributes.get(HARVEST_LABEL, 0.0) or 0.0), 3),
        }
        for key, value in sorted(attributes.items()):
            if (
                key.endswith("_area_ha")
                and isinstance(value, (int, float))
                and not isinstance(value, bool)
            ):
                record[key] = round(float(value), 3)
        rows.append(record)
    return rows


def unique_footprint(events: list[dict[str, object]], areas: dict[int, float]) -> float:
    """Return the area of the distinct fragments that burned in the run.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.
    areas : dict of int to float
        Fragment areas.

    Returns
    -------
    float
        Distinct-fragment burned area, in hectares.
    """
    burned: set[int] = set()
    for event in events:
        if event.get("event_type") != "fire":
            continue
        identifiers = event.get("fragment_ids")
        if isinstance(identifiers, list):
            burned.update(int(value) for value in identifiers if isinstance(value, int))
    return float(sum(areas.get(fragment, 0.0) for fragment in burned))


def run_metrics(
    runtime: Path,
    record: dict[str, str],
    areas: dict[int, float],
    portfolio: dict[str, dict[str, str]],
    revision: str,
) -> dict[str, object]:
    """Build the enriched outcome row of one process run.

    Parameters
    ----------
    runtime : Path
        The runtime directory.
    record : dict of str to str
        One run record row.
    areas : dict of int to float
        Fragment areas.
    portfolio : dict of str to dict of str to str
        Portfolio manifest rows by candidate.
    revision : str
        WS4 revision the run was made at.

    Returns
    -------
    dict of str to object
        The enriched outcome row.
    """
    out = runtime / record["output"]
    evaluation = json.loads((out / "process_evaluation.json").read_text(encoding="utf-8"))
    accounts = evaluation["accounts"]
    events = read_events(out)
    event_payload = json.loads((out / "process_events.json").read_text(encoding="utf-8"))
    areas_used = harvest_areas(events)
    entry = portfolio.get(record["arm"], {})
    band = float(entry.get("band_m3", 0.0) or 0.0)
    deterministic = float(entry.get("decade1_m3", 0.0) or 0.0)
    harvest = float(accounts.get(HARVEST_LABEL, 0.0))
    scheduled = float(areas_used.get("scheduled_area_ha", 0.0))
    refused = float(areas_used.get("block_refused_area_ha", 0.0))
    managed = float(areas_used.get("managed_area_ha", 0.0))
    return {
        "run_id": record["run_id"],
        "candidate": record["arm"],
        "tape": int(record["seed"]),
        "dataset": record["dataset"],
        "software_revision": revision,
        "schedule": record.get("schedule", ""),
        "deterministic_decade1_m3": round(deterministic, 3),
        "band_m3": round(band, 1),
        "harvested_volume_m3": round(harvest, 3),
        "attained": int(band > 0.0 and band * (1.0 - BAND) <= harvest <= band * (1.0 + BAND)),
        "volume_shortfall_m3": round(deterministic - harvest, 3),
        "volume_shortfall_fraction": (
            round((deterministic - harvest) / deterministic, 6) if deterministic > 0.0 else 0.0
        ),
        "harvest_area_ha": round(float(accounts.get("harvest.area_ha_total", 0.0)), 3),
        "harvest_events": int(accounts.get("harvest.count_total", 0.0)),
        "product_AT_m3": round(
            float(accounts.get("product.HarvestedVolume.managed.AT.CC", 0.0)), 3
        ),
        "product_PL_m3": round(
            float(accounts.get("product.HarvestedVolume.managed.PL.CC", 0.0)), 3
        ),
        "product_FDI_m3": round(
            float(accounts.get("product.HarvestedVolume.managed.FDI.CC", 0.0)), 3
        ),
        "product_PLI_m3": round(
            float(accounts.get("product.HarvestedVolume.managed.PLI.CC", 0.0)), 3
        ),
        "product_SX_m3": round(
            float(accounts.get("product.HarvestedVolume.managed.SX.CC", 0.0)), 3
        ),
        "biomass_t": round(float(accounts.get("state.biomass_t", 0.0)), 3),
        "fuel_t": round(float(accounts.get("state.fuel_t", 0.0)), 3),
        "snag_t": round(float(accounts.get("state.snag_t", 0.0)), 3),
        "standing_volume_m3": round(float(accounts.get("bridge.volume_m3", 0.0)), 3),
        "mortality_volume_m3": round(float(accounts.get("mortality.volume_m3_total", 0.0)), 3),
        "salvage_volume_m3": round(float(accounts.get("salvage.volume_m3_total", 0.0)), 3),
        "burned_footprint_unique_ha": round(unique_footprint(events, areas), 3),
        "burned_footprint_engine_ha": round(
            float(accounts.get("fire.burned_area_ha_footprint", 0.0)), 3
        ),
        "burned_event_sum_ha": round(
            float(accounts.get("fire.burned_area_ha_event_sum_total", 0.0)), 3
        ),
        "burned_cumulative_annual_ha": round(
            float(accounts.get("fire.burned_area_ha_cumulative_annual_total", 0.0)), 3
        ),
        "burned_partial_ha": round(
            float(accounts.get("fire.burned_area_ha_partial_total", 0.0)), 3
        ),
        "fire_count": int(accounts.get("fire.count_total", 0.0)),
        "scheduled_area_ha": round(scheduled, 3),
        "managed_area_ha": round(managed, 3),
        "ineligible_managed_area_ha": round(
            float(areas_used.get("ineligible_managed_area_ha", 0.0)), 3
        ),
        "unmanaged_area_ha": round(float(areas_used.get("unmanaged_area_ha", 0.0)), 3),
        "block_refused_area_ha": round(refused, 3),
        "status_absent_area_ha": round(float(areas_used.get("status_absent_area_ha", 0.0)), 3),
        "status_outside_area_ha": round(float(areas_used.get("status_outside_area_ha", 0.0)), 3),
        "status_conflict_area_ha": round(float(areas_used.get("status_conflict_area_ha", 0.0)), 3),
        "skipped_area_ha": round(float(areas_used.get("skipped_area_ha", 0.0)), 3),
        "refusal_fraction": round(refused / scheduled, 6) if scheduled > 0.0 else 0.0,
        "refusal_fraction_of_managed": (round(refused / managed, 6) if managed > 0.0 else 0.0),
        "status": record.get("status", ""),
        "elapsed_s": record.get("elapsed", ""),
        "event_digest": str(event_payload.get("event_digest", "")),
        "evaluation_sha256": record.get("digest", ""),
    }


def mean_of_rows(rows: list[dict[str, object]], field: str) -> float:
    """Return the arithmetic mean of one field across rows.

    Parameters
    ----------
    rows : list of dict of str to object
        The row mappings.
    field : str
        Column name to average.

    Returns
    -------
    float
        The mean value, or zero for an empty input.
    """
    values = [float(row[field]) for row in rows]  # type: ignore[arg-type]
    return float(statistics.fmean(values)) if values else 0.0


def lower_tail_cvar(values: list[float], alpha: float) -> float:
    """Return the mean of the lowest alpha share of a sample.

    Parameters
    ----------
    values : list of float
        Sample values.
    alpha : float
        Lower-tail share.

    Returns
    -------
    float
        Lower-tail conditional mean.
    """
    if not values:
        return 0.0
    ordered = sorted(values)
    count = max(1, int(len(ordered) * alpha))
    return float(statistics.fmean(ordered[:count]))


def candidate_ranking(
    portfolio: list[dict[str, str]],
    admissibility: dict[str, dict[str, str]],
    outcomes: list[dict[str, object]],
    prefix: str,
    out_dir: Path,
) -> tuple[list[dict[str, object]], list[str]]:
    """Write candidate status, overall ranking and within-regime rankings.

    Parameters
    ----------
    portfolio : list of dict of str to str
        Portfolio manifest rows.
    admissibility : dict of str to dict of str to str
        Independent replay rows by candidate.
    outcomes : list of dict of object
        Screening outcome rows.
    prefix : str
        Instance label.
    out_dir : Path
        Output directory.

    Returns
    -------
    tuple of (list of dict of object, list of str)
        The overall ranking rows and selected candidates.
    """
    by_candidate: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in outcomes:
        by_candidate[str(row["candidate"])].append(row)

    status_rows: list[dict[str, object]] = []
    table: list[dict[str, object]] = []
    for entry in portfolio:
        candidate = entry["candidate"]
        check = admissibility.get(candidate, {})
        admissible = str(check.get("admissible", entry["accepted"])) == "True"
        feasible = str(entry["feasible"]) == "True"
        distinct = str(entry["distinct"]) == "True"
        reasons: list[str] = []
        if not feasible:
            reasons.append("decade-band-miss")
        if not distinct:
            reasons.append("duplicate-schedule")
        if (
            str(check.get("spatial_enforced", "")) == "True"
            and str(check.get("spatial_ok", "True")) != "True"
        ):
            reasons.append("spatial-violation")
        if not admissible and not reasons:
            reasons.append("independent-replay-inadmissible")
        status_rows.append(
            {
                "candidate": candidate,
                "level": entry["level"],
                "spatial": entry["spatial"],
                "seed": entry["seed"],
                "clear_cut_rows": entry["clear_cut_rows"],
                "feasible": feasible,
                "distinct": distinct,
                "accepted_in_builder": str(entry["accepted"]) == "True",
                "admissible": admissible,
                "spatial_enforced": check.get("spatial_enforced", ""),
                "spatial_ok": check.get("spatial_ok", ""),
                "opening_violations": check.get("opening_violations", ""),
                "green_up_violations": check.get("green_up_violations", ""),
                "decades_within_band": check.get("decades_within_band", ""),
                "reason": ";".join(reasons),
                "schedule": entry["schedule"],
                "schedule_sha256": entry["schedule_sha256"],
            }
        )
        if not admissible:
            continue
        rows = by_candidate.get(candidate, [])
        harvest = [float(row["harvested_volume_m3"]) for row in rows]  # type: ignore[arg-type]
        if not harvest:
            continue
        deterministic = float(entry["decade1_m3"])
        band = float(entry["band_m3"])
        table.append(
            {
                "candidate": candidate,
                "level": entry["level"],
                "spatial": entry["spatial"],
                "seed": entry["seed"],
                "deterministic_decade1_m3": round(deterministic, 3),
                "conventional_feasible": feasible,
                "admissible": admissible,
                "h1_tapes": len(harvest),
                "h1_mean_m3": round(float(statistics.fmean(harvest)), 3),
                "h1_cvar20_m3": round(lower_tail_cvar(harvest, CVAR_ALPHA), 3),
                "h1_min_m3": round(min(harvest), 3),
                "h1_max_m3": round(max(harvest), 3),
                "attainment_share": round(mean_of_rows(rows, "attained"), 6),
                "mean_biomass_t": round(mean_of_rows(rows, "biomass_t"), 3),
                "mean_fuel_t": round(mean_of_rows(rows, "fuel_t"), 3),
                "mean_snag_t": round(mean_of_rows(rows, "snag_t"), 3),
                "mean_standing_volume_m3": round(mean_of_rows(rows, "standing_volume_m3"), 3),
                "mean_mortality_volume_m3": round(mean_of_rows(rows, "mortality_volume_m3"), 3),
                "mean_salvage_volume_m3": round(mean_of_rows(rows, "salvage_volume_m3"), 3),
                "mean_burned_footprint_unique_ha": round(
                    mean_of_rows(rows, "burned_footprint_unique_ha"), 3
                ),
                "mean_burned_footprint_engine_ha": round(
                    mean_of_rows(rows, "burned_footprint_engine_ha"), 3
                ),
                "mean_burned_event_sum_ha": round(mean_of_rows(rows, "burned_event_sum_ha"), 3),
                "mean_harvested_area_ha": round(mean_of_rows(rows, "harvest_area_ha"), 3),
                "mean_scheduled_area_ha": round(mean_of_rows(rows, "scheduled_area_ha"), 3),
                "mean_managed_area_ha": round(mean_of_rows(rows, "managed_area_ha"), 3),
                "mean_unmanaged_area_ha": round(mean_of_rows(rows, "unmanaged_area_ha"), 3),
                "mean_block_refused_area_ha": round(mean_of_rows(rows, "block_refused_area_ha"), 3),
                "mean_ineligible_managed_area_ha": round(
                    mean_of_rows(rows, "ineligible_managed_area_ha"), 3
                ),
                "mean_refusal_fraction": round(mean_of_rows(rows, "refusal_fraction"), 6),
                "mean_refusal_fraction_of_managed": round(
                    mean_of_rows(rows, "refusal_fraction_of_managed"), 6
                ),
                "mean_volume_shortfall_m3": round(
                    deterministic - mean_of_rows(rows, "harvested_volume_m3"), 3
                ),
                "mean_volume_shortfall_fraction": round(
                    mean_of_rows(rows, "volume_shortfall_fraction"), 6
                ),
                "band_m3": round(band, 1),
            }
        )
    write_rows(
        out_dir / f"candidate_status_{prefix}.csv",
        list(status_rows[0]),
        status_rows,
    )
    h0_order = sorted(
        table,
        key=lambda row: -float(row["deterministic_decade1_m3"]),  # type: ignore[arg-type]
    )
    h1_order = sorted(
        table,
        key=lambda row: (
            -float(row["h1_mean_m3"]),  # type: ignore[arg-type]
            -float(row["h1_cvar20_m3"]),  # type: ignore[arg-type]
        ),
    )
    h0_rank = {str(row["candidate"]): index + 1 for index, row in enumerate(h0_order)}
    h1_rank = {str(row["candidate"]): index + 1 for index, row in enumerate(h1_order)}
    for row in table:
        candidate = str(row["candidate"])
        row["h0_rank"] = h0_rank[candidate]
        row["h1_rank"] = h1_rank[candidate]
        row["rank_change"] = int(row["h0_rank"]) - int(row["h1_rank"])
    write_rows(
        out_dir / f"ranking_{prefix}.csv",
        list(table[0]),
        sorted(table, key=lambda row: int(row["h1_rank"])),
    )

    group_rows: list[dict[str, object]] = []
    levels = sorted({str(row["level"]) for row in table}, key=float)
    spatials = sorted({str(row["spatial"]) for row in table})
    groups: list[tuple[str, str, list[dict[str, object]]]] = [
        ("overall", "all", table),
        *[
            ("spatial", spatial, [row for row in table if row["spatial"] == spatial])
            for spatial in spatials
        ],
        *[
            ("level", level, [row for row in table if str(row["level"]) == level])
            for level in levels
        ],
        *[
            (
                "level_spatial",
                f"{level}|{spatial}",
                [
                    row
                    for row in table
                    if str(row["level"]) == level and str(row["spatial"]) == spatial
                ],
            )
            for level in levels
            for spatial in spatials
        ],
    ]
    for group_type, group_value, members in groups:
        if not members:
            continue
        g_h0 = sorted(
            members,
            key=lambda row: -float(row["deterministic_decade1_m3"]),  # type: ignore[arg-type]
        )
        g_h1 = sorted(
            members,
            key=lambda row: (
                -float(row["h1_mean_m3"]),  # type: ignore[arg-type]
                -float(row["h1_cvar20_m3"]),  # type: ignore[arg-type]
            ),
        )
        g0 = {str(row["candidate"]): index + 1 for index, row in enumerate(g_h0)}
        g1 = {str(row["candidate"]): index + 1 for index, row in enumerate(g_h1)}
        for row in sorted(members, key=lambda item: str(item["candidate"])):
            group_rows.append(
                {
                    "group_type": group_type,
                    "group_value": group_value,
                    "candidate": row["candidate"],
                    "level": row["level"],
                    "spatial": row["spatial"],
                    "seed": row["seed"],
                    "deterministic_decade1_m3": row["deterministic_decade1_m3"],
                    "h1_mean_m3": row["h1_mean_m3"],
                    "attainment_share": row["attainment_share"],
                    "group_h0_rank": g0[str(row["candidate"])],
                    "group_h1_rank": g1[str(row["candidate"])],
                }
            )
    write_rows(
        out_dir / f"ranking_groups_{prefix}.csv",
        list(group_rows[0]) if group_rows else ["group_type"],
        group_rows,
    )

    selected: list[str] = []
    if h0_order and h1_order:
        selected.append(str(h1_order[0]["candidate"]))
        if str(h0_order[0]["candidate"]) != str(h1_order[0]["candidate"]):
            selected.append(str(h0_order[0]["candidate"]))
        elif len(h1_order) > 1:
            selected.append(str(h1_order[1]["candidate"]))
    same = bool(h0_order and h1_order and h0_order[0]["candidate"] == h1_order[0]["candidate"])
    selection_rows = [
        {
            "h0_top": str(h0_order[0]["candidate"]) if h0_order else "",
            "h1_top": str(h1_order[0]["candidate"]) if h1_order else "",
            "same_selection": str(same),
            "selected_first": selected[0] if selected else "",
            "selected_second": selected[1] if len(selected) > 1 else "",
            "selection_rule": (
                "H0 and H1 select the same top schedule: compare top two H1 schedules separately"
                if same
                else "H0 top and H1 top differ: compare the two selected schedules"
            ),
        }
    ]
    write_rows(out_dir / f"selection_{prefix}.csv", list(selection_rows[0]), selection_rows)
    return table, selected


def paired_summary(
    rows: list[dict[str, object]], first: str, second: str
) -> list[dict[str, object]]:
    """Compute paired differences, standard errors and 95% confidence intervals.

    Parameters
    ----------
    rows : list of dict of object
        Paired holdout rows.
    first : str
        First selected candidate.
    second : str
        Second selected candidate.

    Returns
    -------
    list of dict of object
        One summary row per outcome measure.
    """
    try:
        from scipy.stats import t as student_t

        critical = float(student_t.ppf(0.975, max(1, len(rows) - 1)))
    except ImportError:  # pragma: no cover - scipy is in the pinned environment
        critical = 1.96
    summary: list[dict[str, object]] = []
    for field in GRADE_FIELDS:
        first_values = [float(row[f"{first}_{field}"]) for row in rows]  # type: ignore[arg-type]
        second_values = [float(row[f"{second}_{field}"]) for row in rows]  # type: ignore[arg-type]
        differences = [a - b for a, b in zip(first_values, second_values, strict=True)]
        mean_difference = float(statistics.fmean(differences)) if differences else 0.0
        error = (
            float(statistics.stdev(differences)) / math.sqrt(len(differences))
            if len(differences) > 1
            else 0.0
        )
        summary.append(
            {
                "metric": field,
                "selected_first": first,
                "selected_second": second,
                "n_pairs": len(differences),
                "first_mean": round(float(statistics.fmean(first_values)), 3),
                "second_mean": round(float(statistics.fmean(second_values)), 3),
                "mean_difference": round(mean_difference, 3),
                "standard_error": round(error, 3),
                "ci_low": round(mean_difference - critical * error, 3),
                "ci_high": round(mean_difference + critical * error, 3),
                "t_critical": round(critical, 4),
                "tapes_favouring_first": sum(1 for value in differences if value > 0.0),
                "tapes_favouring_second": sum(1 for value in differences if value < 0.0),
                "ties": sum(1 for value in differences if value == 0.0),
                "first_attainment_count": (
                    sum(1 for value in first_values if value >= 0.5) if field == "attained" else ""
                ),
                "second_attainment_count": (
                    sum(1 for value in second_values if value >= 0.5) if field == "attained" else ""
                ),
                "attainment_denominator": len(differences) if field == "attained" else "",
            }
        )
    return summary


def write_holdout_comparison(
    holdout_rows: list[dict[str, object]],
    selected_pair: list[str],
    out_dir: Path,
    prefix: str,
    suffix: str = "",
) -> None:
    """Write paired holdout rows and their confidence-interval summary.

    Parameters
    ----------
    holdout_rows : list of dict of str to object
        Holdout outcome rows to pair by tape.
    selected_pair : list of str
        Two candidate names, first minus second.
    out_dir : Path
        Output directory.
    prefix : str
        Instance prefix.
    suffix : str
        Optional filename suffix such as ``_open``.

    Returns
    -------
    None
        Pair and summary CSVs are written.
    """
    if len(selected_pair) != 2:
        return
    first, second = selected_pair
    by_seed: dict[int, dict[str, dict[str, object]]] = defaultdict(dict)
    for row in holdout_rows:
        by_seed[int(row["tape"])][str(row["candidate"])] = row
    pairs: list[dict[str, object]] = []
    for seed in sorted(by_seed):
        group = by_seed[seed]
        if first not in group or second not in group:
            continue
        pair: dict[str, object] = {"seed": seed}
        for name in (first, second):
            for field in GRADE_FIELDS:
                pair[f"{name}_{field}"] = group[name][field]
        for field in GRADE_FIELDS:
            pair[f"difference_{field}"] = round(
                float(group[first][field]) - float(group[second][field]), 3
            )
        pairs.append(pair)
    if not pairs:
        return
    write_rows(
        out_dir / f"holdout_pairs_{prefix}{suffix}.csv",
        list(pairs[0]),
        pairs,
    )
    summary = paired_summary(pairs, first, second)
    write_rows(
        out_dir / f"holdout_summary_{prefix}{suffix}.csv",
        list(summary[0]),
        summary,
    )


def main() -> None:
    """Write the replacement result tables for one instance.

    Returns
    -------
    None
        The CSV tables are written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, type=str, help="compiled dataset name")
    parser.add_argument("--prefix", required=True, help="instance prefix, e.g. tsa23")
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest")
    parser.add_argument("--admissibility", required=True, type=Path, help="admissibility CSV")
    parser.add_argument("--screening-record", required=True, type=Path, help="screening record")
    parser.add_argument("--noaction-record", type=Path, default=None, help="no-action record")
    parser.add_argument("--fireoff-record", type=Path, default=None, help="fire-off record")
    parser.add_argument("--holdout-record", type=Path, default=None, help="holdout record")
    parser.add_argument(
        "--holdout-selected",
        default="",
        help="comma-separated first,second for the holdout comparison; empty uses selection",
    )
    parser.add_argument(
        "--additional-holdout-record",
        type=Path,
        default=None,
        help="optional extra holdout record evaluated on the same frozen tapes",
    )
    parser.add_argument(
        "--additional-holdout-label",
        default="open",
        help="filename suffix for the additional holdout comparison",
    )
    parser.add_argument(
        "--additional-holdout-selected",
        default="",
        help="comma-separated first,second for the additional holdout comparison",
    )
    parser.add_argument("--revision", required=True, help="WS4 revision")
    parser.add_argument("--out-dir", required=True, type=Path, help="results directory")
    args = parser.parse_args()

    runtime = args.runtime
    dataset = runtime / args.dataset
    areas = fragment_areas(dataset)
    portfolio_rows = read_rows(args.portfolio)
    portfolio = {row["candidate"]: row for row in portfolio_rows}
    admissibility = {row["candidate"]: row for row in read_rows(args.admissibility)}
    args.out_dir.mkdir(parents=True, exist_ok=True)

    screening = [
        run_metrics(runtime, row, areas, portfolio, args.revision)
        for row in read_rows(args.screening_record)
        if row.get("status") == "ok"
    ]
    write_rows(
        args.out_dir / f"screening_outcomes_{args.prefix}.csv",
        list(screening[0]),
        screening,
    )
    ranking, selected = candidate_ranking(
        portfolio_rows, admissibility, screening, args.prefix, args.out_dir
    )

    refusal_events: list[dict[str, object]] = []
    for record in read_rows(args.screening_record):
        if record.get("status") != "ok":
            continue
        refusal_events.extend(harvest_event_rows(runtime / record["output"], record, areas))
    if refusal_events:
        fields = sorted({key for row in refusal_events for key in row})
        ordered = [
            field
            for field in (
                "run_id",
                "candidate",
                "tape",
                "year",
                "treatment",
                "blocks",
                "scheduled_area_ha",
                "managed_area_ha",
                "ineligible_managed_area_ha",
                "unmanaged_area_ha",
                "block_refused_area_ha",
                "status_absent_area_ha",
                "status_outside_area_ha",
                "status_conflict_area_ha",
                "skipped_area_ha",
                "product_volume_m3",
            )
            if field in fields
        ] + [
            field
            for field in fields
            if field
            not in {
                "run_id",
                "candidate",
                "tape",
                "year",
                "treatment",
                "blocks",
                "scheduled_area_ha",
                "managed_area_ha",
                "ineligible_managed_area_ha",
                "unmanaged_area_ha",
                "block_refused_area_ha",
                "status_absent_area_ha",
                "status_outside_area_ha",
                "status_conflict_area_ha",
                "skipped_area_ha",
                "product_volume_m3",
            }
        ]
        write_rows(
            args.out_dir / f"refusal_events_{args.prefix}.csv",
            ordered,
            refusal_events,
        )

    if args.noaction_record is not None:
        noaction = [
            run_metrics(runtime, row, areas, portfolio, args.revision)
            for row in read_rows(args.noaction_record)
            if row.get("status") == "ok"
        ]
        write_rows(
            args.out_dir / f"no_action_control_{args.prefix}.csv",
            list(noaction[0]),
            noaction,
        )

    if args.fireoff_record is not None:
        parity_rows: list[dict[str, object]] = []
        for record in read_rows(args.fireoff_record):
            if record.get("status") != "ok":
                continue
            out = runtime / record["output"]
            candidate = record["arm"]
            accounts = {
                str(row["account"]): float(row["value"])
                for row in read_rows(out / "process_evaluation_accounts.csv")
            }
            events = read_events(out)
            process_areas = harvest_areas(events)
            process_harvest = float(accounts.get(HARVEST_LABEL, 0.0))
            process_treated = float(accounts.get("product.Treated.managed.CC", 0.0))
            process_scheduled = float(process_areas.get("scheduled_area_ha", 0.0))
            process_refused = float(process_areas.get("block_refused_area_ha", 0.0))
            process_managed = float(process_areas.get("managed_area_ha", 0.0))
            process_unmanaged = float(process_areas.get("unmanaged_area_ha", 0.0))
            conventional = runtime / f"replacement_admissibility_{candidate}"
            conventional_rows = [
                row
                for row in read_rows(conventional / "product_values.csv")
                if int(row["offset"]) < PERIOD_WIDTH
            ]
            conventional_harvest = sum(
                float(row["value"]) for row in conventional_rows if row["account"] == HARVEST_LABEL
            )
            conventional_treated = sum(
                float(row["value"])
                for row in conventional_rows
                if row["account"] == "product.Treated.managed.CC"
            )
            conv_report = [
                row
                for row in read_rows(conventional / "treatment_report.csv")
                if int(row["offset"]) < PERIOD_WIDTH
            ]
            conv_areas: dict[str, float] = defaultdict(float)
            for row in conv_report:
                for key, value in row.items():
                    if key.endswith("_area_ha") and value:
                        conv_areas[key] += float(value)
            conventional_scheduled = float(conv_areas.get("scheduled_area_ha", 0.0))
            conventional_refused = float(conv_areas.get("block_refused_area_ha", 0.0))
            conventional_managed = float(conv_areas.get("managed_area_ha", 0.0))
            conventional_unmanaged = float(conv_areas.get("unmanaged_area_ha", 0.0))
            portfolio_deterministic = float(
                portfolio.get(candidate, {}).get("decade1_m3", 0.0) or 0.0
            )
            parity_rows.append(
                {
                    "candidate": candidate,
                    "tape": int(record["seed"]),
                    "portfolio_deterministic_decade1_m3": round(portfolio_deterministic, 3),
                    "process_harvest_m3": round(process_harvest, 3),
                    "conventional_harvest_m3": round(conventional_harvest, 3),
                    "difference_harvest_m3": round(process_harvest - conventional_harvest, 9),
                    "process_minus_portfolio_decade1_m3": round(
                        process_harvest - portfolio_deterministic, 3
                    ),
                    "process_harvest_area_ha": round(process_treated, 6),
                    "conventional_harvest_area_ha": round(conventional_treated, 6),
                    "difference_harvest_area_ha": round(process_treated - conventional_treated, 9),
                    "process_scheduled_area_ha": round(process_scheduled, 3),
                    "conventional_scheduled_area_ha": round(conventional_scheduled, 3),
                    "process_managed_area_ha": round(process_managed, 3),
                    "conventional_managed_area_ha": round(conventional_managed, 3),
                    "process_unmanaged_area_ha": round(process_unmanaged, 3),
                    "conventional_unmanaged_area_ha": round(conventional_unmanaged, 3),
                    "process_refused_area_ha": round(process_refused, 3),
                    "conventional_refused_area_ha": round(conventional_refused, 3),
                    "process_refused_fraction_of_managed": (
                        round(process_refused / process_managed, 6)
                        if process_managed > 0.0
                        else 0.0
                    ),
                    "conventional_refused_fraction_of_managed": (
                        round(conventional_refused / conventional_managed, 6)
                        if conventional_managed > 0.0
                        else 0.0
                    ),
                    "process_fire_count": int(accounts.get("fire.count_total", 0.0)),
                    "matches": int(
                        abs(process_harvest - conventional_harvest) <= 1e-6
                        and abs(process_treated - conventional_treated) <= 1e-6
                    ),
                    "scheduled_area_matches": int(
                        abs(process_scheduled - conventional_scheduled) <= 1e-3
                    ),
                    "refused_area_matches": int(
                        abs(process_refused - conventional_refused) <= 1e-3
                    ),
                }
            )
        write_rows(
            args.out_dir / f"fire_off_parity_{args.prefix}.csv",
            list(parity_rows[0]),
            parity_rows,
        )

    if args.holdout_record is not None:
        holdout = [
            run_metrics(runtime, row, areas, portfolio, args.revision)
            for row in read_rows(args.holdout_record)
            if row.get("status") == "ok"
        ]
        write_rows(
            args.out_dir / f"holdout_outcomes_{args.prefix}.csv",
            list(holdout[0]),
            holdout,
        )
        selected_pair = [
            value.strip() for value in args.holdout_selected.split(",") if value.strip()
        ]
        if len(selected_pair) != 2:
            selected_pair = selected[:2]
        write_holdout_comparison(holdout, selected_pair, args.out_dir, args.prefix)
        if args.additional_holdout_record is not None:
            additional = [
                run_metrics(runtime, row, areas, portfolio, args.revision)
                for row in read_rows(args.additional_holdout_record)
                if row.get("status") == "ok"
            ]
            label = args.additional_holdout_label.strip() or "additional"
            write_rows(
                args.out_dir / f"holdout_outcomes_{args.prefix}_{label}.csv",
                list(additional[0]),
                additional,
            )
            additional_pair = [
                value.strip()
                for value in args.additional_holdout_selected.split(",")
                if value.strip()
            ]
            if len(additional_pair) != 2:
                additional_pair = selected_pair
            write_holdout_comparison(
                holdout + additional,
                additional_pair,
                args.out_dir,
                args.prefix,
                suffix=f"_{label}",
            )

    print(
        f"{args.prefix}: screening runs {len(screening)}, ranking rows {len(ranking)}, "
        f"selected {selected} -> {args.out_dir}"
    )


if __name__ == "__main__":
    main()
