#!/usr/bin/env python3
"""Plot the ecological trajectories of the milestone runs.

The script reads the trajectory table written by ``summarize_results.py``. For each state account
it draws the per-offset mean across the common seeds with the seed range as a band, one colour per
arm. It also draws the burned area twice on one shared scale: the engine's own account, and the
area of the distinct fragments that burned, which is the same quantity recomputed from the event
log.

Command-line usage::

    python experiments/scripts/plot_trajectories.py \
        --trajectories paper/results/milestone_trajectories.csv \
        --out paper/results
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

STATE_ACCOUNTS: tuple[tuple[str, str], ...] = (
    ("state.biomass_t", "live biomass (t)"),
    ("state.fuel_t", "fuel (t)"),
    ("state.snag_t", "snag (t)"),
)
ENGINE_BURNED: str = "fire.burned_area_ha"
DERIVED_BURNED: str = "derived.distinct_burned_area_ha"
COLOURS: dict[str, str] = {
    "c0": "#3b4a54",
    "s1": "#b3541e",
    "s2": "#5b7f6b",
    "s3": "#7a5c99",
}


def read_series(
    path: Path, lane: str | None = None
) -> dict[tuple[str, str], dict[int, dict[str, float]]]:
    """Read the trajectory table into per-arm, per-account series.

    Parameters
    ----------
    path : Path
        The trajectory CSV.
    lane : str or None, optional
        Keep only the rows of this lane. None keeps every row.

    Returns
    -------
    dict of tuple of (str, str) to dict of int to dict of str to float
        Keyed by arm and account, then by offset, then by seed.
    """
    series: dict[tuple[str, str], dict[int, dict[str, float]]] = defaultdict(
        lambda: defaultdict(dict)
    )
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if lane is not None and row.get("lane", "") != lane:
                continue
            key = (row["arm"], row["account"])
            series[key][int(row["offset"])][row["seed"]] = float(row["value"])
    return series


def statistics_for(
    series: dict[tuple[str, str], dict[int, dict[str, float]]],
    arm: str,
    account: str,
    fill_missing: bool,
) -> tuple[list[int], list[float], list[float], list[float]]:
    """Compute the per-offset mean and seed range of one arm and account.

    Parameters
    ----------
    series : dict of tuple of (str, str) to dict of int to dict of str to float
        The series from :func:`read_series`.
    arm : str
        The arm.
    account : str
        The account.
    fill_missing : bool
        Whether an offset a seed did not report counts as zero. The derived burned-area series
        has no row for an offset in which a seed had no fire, so it is filled; the engine's own
        accounts report every offset and are not.

    Returns
    -------
    tuple of (list of int, list of float, list of float, list of float)
        The offsets, the means, the lows, and the highs.
    """
    offsets = sorted(series[(arm, account)])
    seeds = sorted({seed for values in series[(arm, account)].values() for seed in values})
    means: list[float] = []
    lows: list[float] = []
    highs: list[float] = []
    for offset in offsets:
        values = series[(arm, account)][offset]
        if fill_missing:
            present = [values.get(seed, 0.0) for seed in seeds]
        else:
            present = list(values.values())
        means.append(sum(present) / len(present))
        lows.append(min(present))
        highs.append(max(present))
    return offsets, means, lows, highs


def plot_state(
    series: dict[tuple[str, str], dict[int, dict[str, float]]],
    account: str,
    label: str,
    out: Path,
) -> None:
    """Draw one state account for every arm.

    Parameters
    ----------
    series : dict of tuple of (str, str) to dict of int to dict of str to float
        The series from :func:`read_series`.
    account : str
        The account to draw.
    label : str
        The axis label.
    out : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``out``.
    """
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    for arm in sorted({key[0] for key in series if key[1] == account}):
        offsets, means, lows, highs = statistics_for(series, arm, account, fill_missing=False)
        colour = COLOURS.get(arm, "#444444")
        ax.plot(offsets, means, color=colour, label=arm.upper(), linewidth=1.6)
        ax.fill_between(offsets, lows, highs, color=colour, alpha=0.15)
    ax.set_xlabel("process offset (years)")
    ax.set_ylabel(label)
    ax.set_title(f"{label} by arm, mean and seed range", fontsize=9)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7.5, loc="best")
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def plot_burned(
    series: dict[tuple[str, str], dict[int, dict[str, float]]],
    out: Path,
    estate_ha: float | None,
) -> None:
    """Draw the engine's burned area beside the distinct-fragment burned area.

    Parameters
    ----------
    series : dict of tuple of (str, str) to dict of int to dict of str to float
        The series from :func:`read_series`.
    out : Path
        Where the figure is written.
    estate_ha : float or None
        The estate area, drawn as a reference line when it is known.

    Returns
    -------
    None
        The figure is written to ``out``.
    """
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.2), sharey=True)
    panels = (
        (ENGINE_BURNED, "engine account, ha burned", False),
        (DERIVED_BURNED, "distinct fragments burned, ha", True),
    )
    for ax, (account, title, fill) in zip(axes, panels, strict=True):
        for arm in sorted({key[0] for key in series if key[1] == account}):
            offsets, means, lows, highs = statistics_for(series, arm, account, fill_missing=fill)
            colour = COLOURS.get(arm, "#444444")
            ax.plot(offsets, means, color=colour, label=arm.upper(), linewidth=1.6)
            ax.fill_between(offsets, lows, highs, color=colour, alpha=0.15)
        if estate_ha is not None:
            ax.axhline(estate_ha, color="#999999", linestyle="--", linewidth=1.0)
        ax.set_xlabel("process offset (years)")
        ax.set_title(title, fontsize=9)
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("ha burned in the offset")
    if estate_ha is not None:
        axes[0].annotate(
            f"estate area {estate_ha:,.0f} ha",
            xy=(0.02, estate_ha),
            xycoords=("axes fraction", "data"),
            fontsize=7,
            color="#666666",
            va="bottom",
        )
    axes[0].legend(fontsize=7.5, loc="best")
    fig.tight_layout()
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Write one figure per account and the burned-area comparison.

    Returns
    -------
    None
        The figures are written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trajectories", required=True, type=Path, help="trajectory CSV")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    parser.add_argument("--estate-ha", type=float, default=None, help="estate area reference")
    parser.add_argument("--prefix", default="fig_", help="filename prefix for every figure")
    parser.add_argument("--lane", default=None, help="plot only this lane")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    series = read_series(args.trajectories, args.lane)
    for account, label in STATE_ACCOUNTS:
        name = account.replace(".", "_")
        target = args.out / f"{args.prefix}trajectory_{name}.pdf"
        plot_state(series, account, label, target)
        print(f"wrote {target}")
    if any(key[1] in (ENGINE_BURNED, DERIVED_BURNED) for key in series):
        target = args.out / f"{args.prefix}burned_area_engine_vs_distinct.pdf"
        plot_burned(series, target, args.estate_ha)
        print(f"wrote {target}")
    else:
        print("no burned-area series; skipped the burned-area figure")


if __name__ == "__main__":
    main()
