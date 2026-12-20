#!/usr/bin/env python3
"""Build the figures for the WS4 SoftwareX manuscript.

The script reads the result tables written by ``paper/sweep_instances.py`` and by the search runs,
and writes the figures the manuscript uses:

- ``fig_architecture.pdf``: the pictorial overview of the system.
- ``fig_instances.pdf``: the annual harvest target against the achieved range, per instance.
- ``fig_flow.pdf``: harvest per decade, relative to target, for three instances.
- ``fig_search.pdf``: the shipped schedule against the searched schedule, with the target band.
- ``fig_scaling.pdf``: run time against instance size.

Command-line usage::

    python paper/make_figures.py

Every figure is drawn from a CSV file in ``paper/``, so each one can be rebuilt from the recorded
data.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PAPER_DIR: Path = Path(__file__).resolve().parent
INSTANCES_CSV: Path = PAPER_DIR / "instance_results.csv"
FLOW_CSV: Path = PAPER_DIR / "flow_series.csv"
SEARCH_CSV: Path = PAPER_DIR / "search_results.csv"
BOX_STYLE: dict[str, object] = {
    "boxstyle": "round,pad=0.35",
    "facecolor": "#f4f6f8",
    "edgecolor": "#3b4a54",
    "linewidth": 1.1,
}
ARROW_STYLE: dict[str, object] = {"arrowstyle": "-|>", "color": "#3b4a54", "linewidth": 1.1}
INK: str = "#3b4a54"
ACCENT: str = "#b3541e"


def read_csv(path: Path) -> list[dict[str, str]]:
    """Read a CSV file into a list of row dictionaries.

    Parameters
    ----------
    path : Path
        The CSV file to read.

    Returns
    -------
    list of dict of str to str
        One dictionary per row, keyed by the header names.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def architecture_figure(path: Path) -> None:
    """Draw the system overview as a left-to-right data flow.

    Parameters
    ----------
    path : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``path``.
    """
    fig, ax = plt.subplots(figsize=(7.0, 3.1))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")

    boxes = [
        (0.2, 2.4, 1.9, 1.1, "Recipe\n(ForestModelXML)"),
        (0.2, 0.8, 1.9, 1.1, "Fragment\ninventory"),
        (3.0, 1.6, 2.1, 1.1, "Compiled dataset\n(Parquet + manifest)"),
        (6.0, 2.4, 1.8, 1.1, "Simulate\n(deterministic)"),
        (6.0, 0.8, 1.8, 1.1, "Optimize\n(search, seeded)"),
        (8.6, 1.6, 1.3, 1.1, "Accounts\nand reports"),
    ]
    for x, y, width, height, label in boxes:
        ax.text(
            x + width / 2,
            y + height / 2,
            label,
            ha="center",
            va="center",
            fontsize=8,
            bbox=BOX_STYLE,
        )

    arrows = [
        ((2.1, 2.95), (3.0, 2.25)),
        ((2.1, 1.35), (3.0, 2.05)),
        ((5.1, 2.25), (6.0, 2.95)),
        ((5.1, 2.05), (6.0, 1.35)),
        ((7.8, 2.95), (8.6, 2.25)),
        ((7.8, 1.35), (8.6, 2.05)),
    ]
    for start, end in arrows:
        ax.annotate("", xy=end, xytext=start, arrowprops=ARROW_STYLE)

    ax.text(
        4.05,
        0.35,
        "fragments compile; blocks aggregate at runtime",
        ha="center",
        va="center",
        fontsize=7.5,
        style="italic",
        color=INK,
    )
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def instances_figure(path: Path) -> None:
    """Plot the annual harvest target against the achieved range, per instance.

    Parameters
    ----------
    path : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``path``.
    """
    rows = sorted(read_csv(INSTANCES_CSV), key=lambda row: int(row["fragments"]))
    names = [row["instance"].upper() for row in rows]
    targets = [float(row["target_m3_per_year"]) / 1e6 for row in rows]
    lows = [float(row["annual_equivalent_min_m3"]) / 1e6 for row in rows]
    highs = [float(row["annual_equivalent_max_m3"]) / 1e6 for row in rows]

    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    positions = range(len(rows))
    ax.bar(positions, targets, width=0.6, color="#d9e2e8", edgecolor=INK, label="annual target")
    ax.vlines(positions, lows, highs, color=ACCENT, linewidth=2.4, label="achieved range")
    ax.scatter(positions, lows, color=ACCENT, s=18, zorder=3)
    ax.scatter(positions, highs, color=ACCENT, s=18, zorder=3)
    ax.set_yscale("log")
    ax.set_xticks(list(positions))
    ax.set_xticklabels(names, fontsize=7.5, rotation=45, ha="right")
    ax.set_ylabel("million m$^3$ per year")
    ax.set_title("Annual harvest target and achieved range, by instance", fontsize=9)
    ax.grid(alpha=0.3, axis="y")
    ax.legend(fontsize=7.5, loc="upper left")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def flow_figure(path: Path) -> None:
    """Plot harvest per decade relative to the annual target for three instances.

    Parameters
    ----------
    path : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``path``.
    """
    chosen = ("tsa02", "tsa18", "tsa29")
    series: dict[str, list[tuple[int, float]]] = {name: [] for name in chosen}
    for row in read_csv(FLOW_CSV):
        if row["instance"] not in series:
            continue
        target = float(row["target_m3_per_year"]) * 10
        series[row["instance"]].append(
            (int(row["period_offset"]), float(row["harvest_m3"]) / target)
        )

    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    styles = {"tsa02": ("o", INK), "tsa18": ("s", ACCENT), "tsa29": ("^", "#5b7f6b")}
    for name, points in series.items():
        points.sort()
        marker, color = styles[name]
        ax.plot(
            [offset for offset, _ in points],
            [value for _, value in points],
            marker=marker,
            color=color,
            label=name.upper(),
            linewidth=1.4,
            markersize=4,
        )
    ax.axhline(1.0, color=INK, linewidth=0.8, linestyle=":")
    ax.set_xlabel("decade offset (years)")
    ax.set_ylabel("harvest per decade / target")
    ax.set_title("Harvest per decade relative to the target", fontsize=9)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7.5, loc="upper left")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def search_figure(path: Path) -> None:
    """Plot the shipped schedule against the searched schedule, with the target band.

    Parameters
    ----------
    path : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``path``.
    """
    rows = sorted(read_csv(SEARCH_CSV), key=lambda row: int(row["period_offset"]))
    offsets = [int(row["period_offset"]) for row in rows]
    shipped = [float(row["shipped_schedule_m3"]) / 1e6 for row in rows]
    searched = [float(row["after_search_m3"]) / 1e6 for row in rows]
    low = float(rows[0]["band_min_m3"]) / 1e6
    high = float(rows[0]["band_max_m3"]) / 1e6

    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    width = 0.38
    ax.bar(
        [offset - width / 2 for offset in offsets],
        shipped,
        width=width,
        color="#d9e2e8",
        edgecolor=INK,
        label="shipped schedule",
    )
    ax.bar(
        [offset + width / 2 for offset in offsets],
        searched,
        width=width,
        color=ACCENT,
        edgecolor=INK,
        label="after search",
    )
    ax.axhspan(low, high, color="#5b7f6b", alpha=0.18, label="target band")
    ax.set_xlabel("decade offset (years)")
    ax.set_ylabel("harvest per decade (million m$^3$)")
    ax.set_title("TSA27: the shipped schedule and the searched schedule", fontsize=9)
    ax.grid(alpha=0.3, axis="y")
    ax.legend(fontsize=7.5, loc="upper right")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def scaling_figure(path: Path) -> None:
    """Plot run time against instance size.

    Parameters
    ----------
    path : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``path``.
    """
    rows = read_csv(INSTANCES_CSV)
    fragments = [int(row["fragments"]) for row in rows]
    seconds = [float(row["wall_clock_seconds"]) for row in rows]
    names = [row["instance"].upper() for row in rows]

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.scatter(fragments, seconds, color=ACCENT, s=28, zorder=3)
    for name, x, y in zip(names, fragments, seconds, strict=True):
        ax.annotate(name, (x, y), textcoords="offset points", xytext=(4, 4), fontsize=7)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("fragments in the compiled dataset")
    ax.set_ylabel("wall clock (seconds)")
    ax.set_title("Simulation run time against instance size", fontsize=9)
    ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Write every figure into the paper directory.

    Returns
    -------
    None
        The figures are written next to this script.
    """
    architecture_figure(PAPER_DIR / "fig_architecture.pdf")
    instances_figure(PAPER_DIR / "fig_instances.pdf")
    flow_figure(PAPER_DIR / "fig_flow.pdf")
    search_figure(PAPER_DIR / "fig_search.pdf")
    scaling_figure(PAPER_DIR / "fig_scaling.pdf")


if __name__ == "__main__":
    main()
