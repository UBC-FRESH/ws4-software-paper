#!/usr/bin/env python3
"""Draw the replacement block-eligibility evidence figures as vector PDFs.

Figures: study area and block subset maps, realised screening harvest against the
deterministic target bands, H0/H1 rank comparison, held-out paired differences with
95% confidence intervals, selected-schedule state trajectories, area accounting, and
annual harvest trajectories.

Command-line usage::

    python experiments/scripts/plot_replacement.py \
        --results paper/results/block_eligibility_replacement \
        --runtime /path/to/runtime --dataset subset_1000
"""

from __future__ import annotations

import argparse
import csv
import math
import statistics
from pathlib import Path

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter
from shapely import wkb

SPATIAL_COLOURS: dict[str, str] = {"open": "#b3541e", "spatial": "#5b7f6b"}
INSTANCE_COLOURS: dict[str, str] = {
    "first": "#5b7f6b",
    "second": "#7a5c99",
    "control": "#3b4a54",
}
STATE_COLUMNS: tuple[tuple[str, str], ...] = (
    ("state.biomass_t", "live biomass (t)"),
    ("state.fuel_t", "fuel (t)"),
    ("state.snag_t", "snag (t)"),
)
PAIR_METRICS: tuple[tuple[str, str], ...] = (
    ("harvested_volume_m3", "harvested volume (m3)"),
    ("harvest_area_ha", "treated area (ha)"),
    ("biomass_t", "final live biomass (t)"),
    ("burned_footprint_unique_ha", "burned footprint (ha)"),
    ("attained", "target attainment (0/1)"),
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


def load_boundary(path: Path) -> object:
    """Load a one-row boundary feather and decode its WKB polygon.

    Parameters
    ----------
    path : Path
        The boundary feather file.

    Returns
    -------
    object
        The decoded shapely geometry.
    """
    frame = pd.read_feather(path)
    geometry = frame["geometry"].iloc[0]
    if isinstance(geometry, (bytes, bytearray)):
        return wkb.loads(bytes(geometry))
    if isinstance(geometry, memoryview):
        return wkb.loads(geometry.tobytes())
    return geometry


def plot_boundary(ax: plt.Axes, geometry: object, **kwargs: object) -> None:
    """Plot a polygon boundary on an axis.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        Target axis.
    geometry : object
        Shapely polygon or multipolygon.
    **kwargs : object
        Passed to the boundary plot call.

    Returns
    -------
    None
        The boundary is drawn.
    """
    polygons = list(geometry.geoms) if geometry.geom_type == "MultiPolygon" else [geometry]
    for polygon in polygons:
        x_values, y_values = polygon.exterior.xy
        ax.plot(x_values, y_values, **kwargs)
        for interior in polygon.interiors:
            inner_x, inner_y = interior.xy
            ax.plot(inner_x, inner_y, **kwargs)


def format_km_axes(ax: plt.Axes) -> None:
    """Format projected BC Albers axes with kilometre tick labels.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The map axis.

    Returns
    -------
    None
        Labels and ticks are changed in place.
    """
    formatter = FuncFormatter(lambda value, _position: f"{value / 1000:.0f}")
    ax.xaxis.set_major_formatter(formatter)
    ax.yaxis.set_major_formatter(formatter)
    ax.set_xlabel("BC Albers easting (km)", fontsize=7)
    ax.set_ylabel("BC Albers northing (km)", fontsize=7)
    ax.tick_params(labelsize=6)


def fragment_classes(dataset: Path, audit_path: Path) -> tuple[pd.DataFrame, set[int]]:
    """Join subset fragment membership, managed status, and block operability.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.
    audit_path : Path
        The base-year block audit CSV for clear-cut.

    Returns
    -------
    tuple of (pandas.DataFrame, set of int)
        Fragment rows with class labels and the set of managed track identifiers.
    """
    fragments = pd.read_parquet(dataset / "fragments.parquet")
    treatments = pd.read_parquet(dataset / "treatments.parquet", columns=["track_id"])
    managed_tracks = set(treatments["track_id"].astype(int))
    fragments = fragments.copy()
    fragments["managed"] = fragments["track_id"].astype(int).isin(managed_tracks)
    audit = pd.read_csv(audit_path)
    merged = fragments.merge(
        audit[["block_id", "operable", "veto"]], on="block_id", how="left", validate="many_to_one"
    )
    return merged, managed_tracks


def classify_fragment(row: pd.Series) -> str:
    """Assign a plotting class to one fragment row.

    Parameters
    ----------
    row : pandas.Series
        Joined fragment row.

    Returns
    -------
    str
        One of operable, age, missing, or unmanaged.
    """
    if not bool(row["managed"]):
        return "unmanaged"
    if bool(row["operable"]):
        return "operable"
    veto = str(row["veto"]) if not pd.isna(row["veto"]) else ""
    if "absent" in veto.split(";"):
        return "missing"
    return "age"


def plot_maps(
    results: Path,
    out: Path,
    tsa23_fragments: Path,
    tsa29_fragments: Path,
    tsa23_boundary_path: Path,
    tsa29_boundary_path: Path,
    tsa23_dataset: Path,
    tsa29_dataset: Path,
) -> None:
    """Draw the study-area location and block-subset maps.

    Parameters
    ----------
    results : Path
        Results directory holding audit tables.
    out : Path
        Output PDF path.
    tsa23_fragments : Path
        Public TSA23 fragment shapefile.
    tsa29_fragments : Path
        Public TSA29 fragment shapefile.
    tsa23_boundary_path : Path
        TSA23 boundary feather.
    tsa29_boundary_path : Path
        TSA29 boundary feather.
    tsa23_dataset : Path
        Compiled TSA23 subset directory.
    tsa29_dataset : Path
        Compiled TSA29 subset directory.

    Returns
    -------
    None
        The figure is written.
    """
    class_colours = {
        "operable": "#5b7f6b",
        "age": "#c2a25a",
        "missing": "#b3541e",
        "unmanaged": "#c9ccd1",
    }
    class_labels = {
        "operable": "managed, operable (CC)",
        "age": "managed, age/window veto",
        "missing": "managed, treatment absent",
        "unmanaged": "unmanaged fragment",
    }
    instances = [
        (
            "TSA23 (100 Mile House)",
            "tsa23",
            tsa23_fragments,
            tsa23_boundary_path,
            tsa23_dataset,
        ),
        (
            "TSA29 (Nicola)",
            "tsa29",
            tsa29_fragments,
            tsa29_boundary_path,
            tsa29_dataset,
        ),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(10.2, 8.6), constrained_layout=True)
    coverage_notes: list[str] = []
    for column, (label, prefix, shapefile, boundary_path, dataset) in enumerate(instances):
        boundary = load_boundary(boundary_path)
        audit_path = results / f"audit_{prefix}" / "block_eligibility_by_block_CC.csv"
        fragments, _ = fragment_classes(dataset, audit_path)
        wanted = set(fragments["fragment_id"].astype(int))
        where = f"FRAGMENT_I IN ({','.join(str(value) for value in sorted(wanted))})"
        geoms = gpd.read_file(shapefile, where=where)
        geoms["fragment_id"] = geoms["FRAGMENT_I"].astype(int)
        joined = geoms.merge(
            fragments[["fragment_id", "block_id", "managed", "operable", "veto"]],
            on="fragment_id",
            how="left",
            validate="one_to_one",
        )
        joined["geometry"] = joined.geometry.simplify(20.0, preserve_topology=True)
        joined["class"] = joined.apply(classify_fragment, axis=1)
        coverage_notes.append(
            f"{prefix.upper()}: {len(joined):,} of {len(fragments):,} subset fragments "
            "have public geometry"
        )

        ax_top = axes[0, column]
        polygon = gpd.GeoSeries([boundary], crs=3005)
        polygon.plot(ax=ax_top, facecolor="#f1f3ee", edgecolor="#3b4a54", linewidth=0.8)
        joined.plot(ax=ax_top, color="#2f5d50", linewidth=0.0)
        minx, miny, maxx, maxy = joined.total_bounds
        ax_top.plot(
            [minx, maxx, maxx, minx, minx],
            [miny, miny, maxy, maxy, miny],
            color="#b3541e",
            linewidth=1.0,
        )
        ax_top.set_title(f"(a{column + 1}) {label} study area", fontsize=9)
        format_km_axes(ax_top)
        ax_top.set_aspect("equal")

        ax_zoom = axes[1, column]
        for class_name in ("unmanaged", "age", "missing", "operable"):
            layer = joined[joined["class"] == class_name]
            if not layer.empty:
                layer.plot(
                    ax=ax_zoom,
                    color=class_colours[class_name],
                    linewidth=0.0,
                )
        ax_zoom.set_xlim(minx - 1000, maxx + 1000)
        ax_zoom.set_ylim(miny - 1000, maxy + 1000)
        ax_zoom.set_title(f"(b{column + 1}) {label} pinned 1,000-block subset", fontsize=9)
        format_km_axes(ax_zoom)
        ax_zoom.set_aspect("equal")

    handles = [
        Patch(facecolor=class_colours[name], label=class_labels[name])
        for name in ("operable", "age", "missing", "unmanaged")
    ]
    axes[1, 0].legend(handles=handles, fontsize=6.5, loc="lower left", frameon=True)
    fig.text(
        0.5,
        0.005,
        "Public geometry coverage — " + "; ".join(coverage_notes),
        ha="center",
        fontsize=7,
        color="#555555",
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_harvest_vs_targets(results: Path, out: Path) -> None:
    """Draw deterministic and screening-harvest values against target bands.

    Parameters
    ----------
    results : Path
        Results directory.
    out : Path
        Output PDF path.

    Returns
    -------
    None
        The figure is written.
    """
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 6.4), constrained_layout=True)
    for ax, prefix, title in (
        (axes[0], "tsa23", "TSA23 (100 Mile House)"),
        (axes[1], "tsa29", "TSA29 (Nicola)"),
    ):
        ranking = read_rows(results / f"ranking_{prefix}.csv")
        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        selected = {selection["selected_first"], selection["selected_second"]}
        ranking = sorted(
            ranking,
            key=lambda row: (
                float(row["level"]),
                row["spatial"],
                int(row["seed"]),
            ),
        )
        labels = [row["candidate"] for row in ranking]
        positions = np.arange(len(ranking))
        for ypos, row in zip(positions, ranking, strict=True):
            band = float(row["band_m3"])
            ax.plot(
                [band * 0.95 / 1000.0, band * 1.05 / 1000.0],
                [ypos, ypos],
                color="#a8b5aa",
                linewidth=4.0,
                solid_capstyle="butt",
                zorder=1,
            )
            x_min = float(row["h1_min_m3"]) / 1000.0
            x_max = float(row["h1_max_m3"]) / 1000.0
            colour = SPATIAL_COLOURS.get(row["spatial"], "#444444")
            ax.plot(
                [x_min, x_max], [ypos - 0.16, ypos - 0.16], color=colour, linewidth=1.0, alpha=0.75
            )
            ax.scatter(
                float(row["h1_mean_m3"]) / 1000.0,
                ypos - 0.16,
                color=colour,
                s=26,
                zorder=3,
                marker="o",
            )
            ax.scatter(
                float(row["deterministic_decade1_m3"]) / 1000.0,
                ypos + 0.16,
                color="#1f1f1f",
                s=24,
                marker="D",
                zorder=3,
            )
            if row["candidate"] in selected:
                ax.annotate(
                    "selected",
                    xy=(float(row["h1_mean_m3"]) / 1000.0, ypos - 0.16),
                    xytext=(4, 0),
                    textcoords="offset points",
                    va="center",
                    fontsize=6.5,
                    color="#1f1f1f",
                )
        ax.set_yticks(positions)
        ax.set_yticklabels(labels, fontsize=6.5)
        ax.invert_yaxis()
        ax.set_xlabel("first-decade harvest (thousand m3)", fontsize=8)
        ax.set_title(
            f"{title}\nband ±5% (grey), H0 deterministic (diamond), "
            "H1 screening mean and range (circle, line)",
            fontsize=8,
        )
        ax.grid(axis="x", alpha=0.25)
        legend_handles = [
            Patch(facecolor="#a8b5aa", label="±5% target band"),
            plt.Line2D(
                [0],
                [0],
                marker="D",
                color="none",
                markerfacecolor="#1f1f1f",
                label="H0 deterministic",
            ),
            plt.Line2D(
                [0],
                [0],
                marker="o",
                color="none",
                markerfacecolor=SPATIAL_COLOURS["open"],
                label="H1 open",
            ),
            plt.Line2D(
                [0],
                [0],
                marker="o",
                color="none",
                markerfacecolor=SPATIAL_COLOURS["spatial"],
                label="H1 spatial",
            ),
        ]
        ax.legend(handles=legend_handles, fontsize=6.5, loc="lower right", frameon=False)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_rank_comparison(results: Path, out: Path) -> None:
    """Draw the H0 and H1 overall rank slopes for each instance.

    Parameters
    ----------
    results : Path
        Results directory.
    out : Path
        Output PDF path.

    Returns
    -------
    None
        The figure is written.
    """
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 6.0), constrained_layout=True)
    for ax, prefix, title in (
        (axes[0], "tsa23", "TSA23 (100 Mile House)"),
        (axes[1], "tsa29", "TSA29 (Nicola)"),
    ):
        ranking = read_rows(results / f"ranking_{prefix}.csv")
        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        selected = {selection["selected_first"], selection["selected_second"]}
        for row in ranking:
            h0 = int(row["h0_rank"])
            h1 = int(row["h1_rank"])
            colour = SPATIAL_COLOURS.get(row["spatial"], "#444444")
            width = 1.6 if row["candidate"] in selected else 0.8
            alpha = 1.0 if row["candidate"] in selected else 0.7
            ax.plot([0, 1], [h0, h1], color=colour, linewidth=width, alpha=alpha)
            marker = "o" if row["seed"] == "42" else "^"
            ax.scatter([0, 1], [h0, h1], color=colour, s=22, marker=marker, zorder=3)
            if row["candidate"] in selected:
                ax.annotate(
                    row["candidate"],
                    xy=(1.02, h1),
                    xytext=(3, 0),
                    textcoords="offset points",
                    va="center",
                    fontsize=6,
                    color="#1f1f1f",
                )
        n_rows = len(ranking)
        ax.set_xlim(-0.15, 1.6)
        ax.set_ylim(n_rows + 0.5, 0.5)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["H0 deterministic rank", "H1 screening rank"], fontsize=7.5)
        ax.set_ylabel("rank (1 = highest)", fontsize=8)
        ax.set_title(f"{title}\n{selection['selection_rule']}", fontsize=8)
        ax.grid(axis="y", alpha=0.25)
        handles = [
            plt.Line2D([0], [0], color=SPATIAL_COLOURS["open"], label="open"),
            plt.Line2D([0], [0], color=SPATIAL_COLOURS["spatial"], label="spatial"),
            plt.Line2D([0], [0], marker="o", color="#666666", linestyle="none", label="seed 42"),
            plt.Line2D([0], [0], marker="^", color="#666666", linestyle="none", label="seed 7"),
        ]
        ax.legend(handles=handles, fontsize=6.5, loc="lower right", frameon=False)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_paired_differences(results: Path, out: Path) -> None:
    """Draw per-tape paired held-out differences and mean confidence intervals.

    Parameters
    ----------
    results : Path
        Results directory.
    out : Path
        Output PDF path.

    Returns
    -------
    None
        The figure is written.
    """
    comparisons = (
        (
            "TSA23 selected: spatial-s42 - open-s7",
            "holdout_pairs_tsa23.csv",
            "holdout_summary_tsa23.csv",
        ),
        (
            "TSA23 open policy (both 1.2x): open-s42 - open-s7",
            "holdout_pairs_tsa23_open.csv",
            "holdout_summary_tsa23_open.csv",
        ),
        (
            "TSA29 selected: spatial-s7 - spatial-s42",
            "holdout_pairs_tsa29.csv",
            "holdout_summary_tsa29.csv",
        ),
    )
    fig, axes = plt.subplots(
        len(comparisons), len(PAIR_METRICS), figsize=(15.0, 8.2), constrained_layout=True
    )
    for row_index, (title, pairs_name, summary_name) in enumerate(comparisons):
        pairs = read_rows(results / pairs_name)
        summary = {row["metric"]: row for row in read_rows(results / summary_name)}
        for column, (metric, metric_label) in enumerate(PAIR_METRICS):
            ax = axes[row_index, column]
            differences = [float(row[f"difference_{metric}"]) for row in pairs]
            jitter = np.linspace(-0.12, 0.12, len(differences))
            ax.scatter(jitter, differences, color="#7a8794", s=12, alpha=0.75, zorder=2)
            ax.axhline(0.0, color="#3b4a54", linewidth=0.8, linestyle="--")
            info = summary[metric]
            mean_value = float(info["mean_difference"])
            low = float(info["ci_low"])
            high = float(info["ci_high"])
            ax.errorbar(
                [0.35],
                [mean_value],
                yerr=[[mean_value - low], [high - mean_value]],
                color="#b3541e",
                marker="o",
                markersize=4,
                capsize=3,
                linewidth=1.2,
                zorder=3,
            )
            ax.set_title(
                f"{title}\n{metric_label}: {mean_value:,.2f}, 95% CI [{low:,.2f}, {high:,.2f}]",
                fontsize=6.8,
            )
            ax.tick_params(labelsize=6.5)
            ax.set_xlim(-0.3, 0.6)
            ax.set_xticks([0.0, 0.35])
            ax.set_xticklabels(["tapes", "mean ± 95% CI"], fontsize=6)
            ax.grid(axis="y", alpha=0.25)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_state_trajectories(results: Path, out: Path) -> None:
    """Draw selected-schedule and control state trajectories.

    Parameters
    ----------
    results : Path
        Results directory.
    out : Path
        Output PDF path.

    Returns
    -------
    None
        The figure is written.
    """
    fig, axes = plt.subplots(2, len(STATE_COLUMNS), figsize=(12.0, 6.2), constrained_layout=True)
    for row_index, (prefix, title) in enumerate((("tsa23", "TSA23"), ("tsa29", "TSA29"))):
        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        arms = [
            (selection["selected_first"], "first", "-"),
            (selection["selected_second"], "second", "--"),
            ("C0-empty", "control", ":"),
        ]
        summary_rows = read_rows(results / f"trajectory_summary_{prefix}.csv")
        for column, (account, account_label) in enumerate(STATE_COLUMNS):
            ax = axes[row_index, column]
            for arm, colour_key, linestyle in arms:
                rows = sorted(
                    (
                        row
                        for row in summary_rows
                        if row["phase"] == "screen"
                        and row["candidate"] == arm
                        and row["account"] == account
                    ),
                    key=lambda row: int(row["offset"]),
                )
                if not rows:
                    continue
                offsets = np.array([int(row["offset"]) for row in rows])
                means = np.array([float(row["mean"]) for row in rows])
                errors = np.array(
                    [2.093 * float(row["sd"]) / math.sqrt(float(row["tapes"])) for row in rows]
                )
                colour = INSTANCE_COLOURS[colour_key]
                ax.plot(
                    offsets,
                    means,
                    color=colour,
                    linestyle=linestyle,
                    linewidth=1.4,
                    label=arm,
                )
                ax.fill_between(offsets, means - errors, means + errors, color=colour, alpha=0.15)
            ax.set_title(f"{title}: {account_label}", fontsize=8)
            ax.set_xlabel("process offset (years)", fontsize=7)
            ax.set_ylabel(account_label, fontsize=7)
            ax.tick_params(labelsize=6.5)
            ax.grid(alpha=0.25)
            if column == 0:
                ax.legend(fontsize=6, loc="best")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_area_accounting(results: Path, out: Path) -> None:
    """Draw the mean scheduled-area accounting of the selected screening schedules.

    Parameters
    ----------
    results : Path
        Results directory.
    out : Path
        Output PDF path.

    Returns
    -------
    None
        The figure is written.
    """
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.0), constrained_layout=True)
    for ax, prefix, title in (
        (axes[0], "tsa23", "TSA23 selected screening schedules"),
        (axes[1], "tsa29", "TSA29 selected screening schedules"),
    ):
        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        outcomes = read_rows(results / f"screening_outcomes_{prefix}.csv")
        selected = [selection["selected_first"], selection["selected_second"]]
        categories = [
            ("harvest_area_ha", "harvested", "#5b7f6b"),
            ("block_refused_area_ha", "refused (managed part)", "#b3541e"),
            ("unmanaged_area_ha", "unmanaged", "#c9ccd1"),
        ]
        labels: list[str] = []
        lefts = np.zeros(len(selected))
        for field, label, colour in categories:
            values = []
            for candidate in selected:
                subset = [float(row[field]) for row in outcomes if row["candidate"] == candidate]
                values.append(float(statistics.fmean(subset)) if subset else 0.0)
            array = np.array(values)
            ax.barh(
                np.arange(len(selected)),
                array,
                left=lefts,
                color=colour,
                label=label,
                height=0.55,
            )
            lefts += array
        for index, candidate in enumerate(selected):
            subset = [row for row in outcomes if row["candidate"] == candidate]
            refused = statistics.fmean(float(row["block_refused_area_ha"]) for row in subset)
            ineligible = statistics.fmean(
                float(row["ineligible_managed_area_ha"]) for row in subset
            )
            scheduled = statistics.fmean(float(row["scheduled_area_ha"]) for row in subset)
            ax.text(
                lefts[index] + 6.0,
                index,
                f"scheduled {scheduled:,.0f} ha; refused {refused:,.0f} ha "
                f"(ineligible managed fragment {ineligible:,.0f} ha)",
                va="center",
                fontsize=6.5,
            )
            labels.append(candidate)
        ax.set_yticks(np.arange(len(selected)))
        ax.set_yticklabels(labels, fontsize=7)
        ax.invert_yaxis()
        ax.set_xlim(0, float(max(lefts)) * 1.85)
        ax.set_xlabel("mean first-decade area (ha)", fontsize=8)
        ax.set_title(title, fontsize=9)
        ax.legend(fontsize=6.5, loc="lower right", frameon=False)
        ax.grid(axis="x", alpha=0.25)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_harvest_trajectory(results: Path, out: Path) -> None:
    """Draw annual harvested volume of the selected schedules.

    Parameters
    ----------
    results : Path
        Results directory.
    out : Path
        Output PDF path.

    Returns
    -------
    None
        The figure is written.
    """
    fig, axes = plt.subplots(1, 2, figsize=(10.0, 3.6), constrained_layout=True)
    account = "product.HarvestedVolume.managed.Total.CC"
    for ax, prefix, title in (
        (axes[0], "tsa23", "TSA23"),
        (axes[1], "tsa29", "TSA29"),
    ):
        selection = read_rows(results / f"selection_{prefix}.csv")[0]
        arms = [
            (selection["selected_first"], "first", "-"),
            (selection["selected_second"], "second", "--"),
        ]
        rows = read_rows(results / f"trajectory_summary_{prefix}.csv")
        for arm, colour_key, linestyle in arms:
            series = sorted(
                (
                    row
                    for row in rows
                    if row["phase"] == "screen"
                    and row["candidate"] == arm
                    and row["account"] == account
                ),
                key=lambda row: int(row["offset"]),
            )
            offsets = np.array([int(row["offset"]) for row in series])
            means = np.array([float(row["mean"]) for row in series])
            errors = np.array(
                [2.093 * float(row["sd"]) / math.sqrt(float(row["tapes"])) for row in series]
            )
            ax.plot(
                offsets, means, color=INSTANCE_COLOURS[colour_key], linestyle=linestyle, label=arm
            )
            ax.fill_between(
                offsets,
                means - errors,
                means + errors,
                color=INSTANCE_COLOURS[colour_key],
                alpha=0.15,
            )
        ax.set_title(f"{title} annual harvested volume", fontsize=8.5)
        ax.set_xlabel("process offset (years)", fontsize=7)
        ax.set_ylabel("harvested volume (m3)", fontsize=7)
        ax.tick_params(labelsize=6.5)
        ax.grid(alpha=0.25)
        ax.legend(fontsize=6.5, loc="best")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Write every replacement evidence figure.

    Returns
    -------
    None
        Figures are written into the results directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, type=Path, help="results directory")
    parser.add_argument(
        "--tsa23-fragments", required=True, type=Path, help="public TSA23 shapefile"
    )
    parser.add_argument(
        "--tsa29-fragments", required=True, type=Path, help="public TSA29 shapefile"
    )
    parser.add_argument("--tsa23-boundary", required=True, type=Path, help="TSA23 boundary feather")
    parser.add_argument("--tsa29-boundary", required=True, type=Path, help="TSA29 boundary feather")
    parser.add_argument("--tsa23-dataset", required=True, type=Path, help="TSA23 subset dataset")
    parser.add_argument("--tsa29-dataset", required=True, type=Path, help="TSA29 subset dataset")
    args = parser.parse_args()

    results = args.results
    plot_maps(
        results,
        results / "fig_study_area_subsets.pdf",
        args.tsa23_fragments,
        args.tsa29_fragments,
        args.tsa23_boundary,
        args.tsa29_boundary,
        args.tsa23_dataset,
        args.tsa29_dataset,
    )
    plot_harvest_vs_targets(results, results / "fig_harvest_vs_targets.pdf")
    plot_rank_comparison(results, results / "fig_rank_comparison.pdf")
    plot_paired_differences(results, results / "fig_paired_differences.pdf")
    plot_state_trajectories(results, results / "fig_state_trajectories.pdf")
    plot_area_accounting(results, results / "fig_area_accounting.pdf")
    plot_harvest_trajectory(results, results / "fig_harvest_trajectory.pdf")
    print(f"wrote seven figures into {results}")


if __name__ == "__main__":
    main()
