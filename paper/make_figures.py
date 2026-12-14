#!/usr/bin/env python3
"""Build the figures for the WS4 SoftwareX manuscript.

The script reads the account values recorded by the verification run and writes two figures:

- ``fig_architecture.pdf``: the pictorial overview of the system that the template asks for.
- ``fig_example.pdf``: the account values of the illustrative example, for both schedules.

Command-line usage::

    python paper/make_figures.py

Both figures are written into ``paper/``. The example figure is drawn from
``paper/example_accounts.csv``, which holds the values recorded in
``notes/reference/verification-run.md``.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PAPER_DIR: Path = Path(__file__).resolve().parent
ACCOUNTS_CSV: Path = PAPER_DIR / "example_accounts.csv"
ARCHITECTURE_PDF: Path = PAPER_DIR / "fig_architecture.pdf"
EXAMPLE_PDF: Path = PAPER_DIR / "fig_example.pdf"
BOX_STYLE: dict[str, object] = {
    "boxstyle": "round,pad=0.35",
    "facecolor": "#f4f6f8",
    "edgecolor": "#3b4a54",
    "linewidth": 1.1,
}
ARROW_STYLE: dict[str, object] = {"arrowstyle": "-|>", "color": "#3b4a54", "linewidth": 1.1}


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
        color="#3b4a54",
    )
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def example_figure(path: Path) -> None:
    """Plot the feature account of the illustrative example for both schedules.

    Parameters
    ----------
    path : Path
        Where the figure is written.

    Returns
    -------
    None
        The figure is written to ``path``.
    """
    series: dict[str, list[tuple[int, float]]] = {}
    with ACCOUNTS_CSV.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["account"] != "feature.Volume":
                continue
            series.setdefault(row["case"], []).append((int(row["offset"]), float(row["value"])))

    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    styles = {
        "no schedule": {"color": "#3b4a54", "marker": "o", "linestyle": "-"},
        "clearcut on block 1 at offset 0": {"color": "#b3541e", "marker": "s", "linestyle": "--"},
    }
    for case, points in sorted(series.items()):
        points.sort()
        ax.plot(
            [offset for offset, _ in points],
            [value for _, value in points],
            label=case,
            **styles.get(case, {"marker": "^"}),
        )
    ax.set_xlabel("Offset (years)")
    ax.set_ylabel("feature.Volume")
    ax.set_title("Synthetic landscape: feature account by offset", fontsize=9)
    ax.set_ylim(250, 820)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7.5, loc="lower right")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    """Write both figures into the paper directory.

    Returns
    -------
    None
        The figures are written to :data:`ARCHITECTURE_PDF` and :data:`EXAMPLE_PDF`.
    """
    architecture_figure(ARCHITECTURE_PDF)
    example_figure(EXAMPLE_PDF)


if __name__ == "__main__":
    main()
