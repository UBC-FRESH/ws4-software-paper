# Article figure reproduction

The figures are vector PDFs prepared from the corrected archived CSVs and existing
map data. No new simulations are needed. The fig_study_area_subsets.pdf input is
the archived map of public TSA and fragment geometries. The remaining input,
figure_inputs/bc_albers.geojson, is a small provincial locator outline extracted
from Natural Earth 1:50m admin-1
(nvkelso/natural-earth-vector/geojson/ne_50m_admin_1_states_provinces.geojson,
blob 1a362ae0bfbe1f2768071e58a2905a5561039703), projected to EPSG:3005 using
GDAL. Natural Earth vector data are public domain. The forest inputs themselves
remain in the FEMIC DataLad datasets.

Run from paper/ with Python, NumPy, pandas, Matplotlib and PyMuPDF installed.
Save the first code block as make_submission_figures.py; save the second as
make_study_map.py. Run both with Python. The map uses bounding-box centres of the
public plotted fragment polygons, not inferred geometry. All map axes are in km.

## Conceptual diagram, screening and independent holdout figures, graphical abstract

```python
"""Reproduce the conceptual, screening, holdout and graphical abstract figures.

Run from paper/ with Python, pandas and matplotlib installed. All plotted
observations come directly from the corrected experiment CSV files.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Polygon, Patch

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "results" / "block_eligibility_replacement"
BLUE = "#1e6177"
ORANGE = "#b26429"
INK = "#22343b"
PALE = "#e4e7e8"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 10,
        "axes.titlesize": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "savefig.dpi": 300,
    }
)


def concept() -> None:
    """Draw the shared model and distinct evaluation paths."""
    fig, ax = plt.subplots(figsize=(7, 3.9))
    ax.set_xlim(0, 7)
    ax.set_ylim(0, 3.9)
    ax.axis("off")

    def box(
        x: float, y: float, w: float, h: float, title: str, body: str, fill: str = "#f2f5f5"
    ) -> None:
        ax.add_patch(
            FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.035", ec=INK, fc=fill, lw=0.8)
        )
        ax.text(x + w / 2, y + h - 0.19, title, ha="center", va="top", weight="bold", fontsize=10)
        ax.text(
            x + w / 2, y + h - 0.50, body, ha="center", va="top", fontsize=8.7, linespacing=1.45
        )

    def arrow(a: tuple[float, float], b: tuple[float, float]) -> None:
        ax.annotate(
            "",
            xy=b,
            xytext=a,
            arrowprops={"arrowstyle": "-|>", "lw": 1.15, "color": INK, "shrinkA": 1, "shrinkB": 1},
        )

    box(
        0.15,
        2.52,
        2.05,
        1.20,
        "Common forest model",
        "Tracks, ages, yield curves,\ntreatment rules and products",
    )
    box(0.15, 0.20, 2.05, 2.03, "Spatial inventory", "Blocks contain fragments")
    polys = [
        ([(0.45, 0.58), (1.19, 0.58), (1.35, 1.02), (0.45, 1.02)], "#bcdbd4", "1"),
        ([(0.45, 1.02), (1.35, 1.02), (1.10, 1.47), (0.45, 1.47)], "#d7eae5", "2"),
        ([(1.19, 0.58), (1.92, 0.58), (1.92, 1.03), (1.35, 1.02)], "#ead8bf", "3"),
        ([(1.35, 1.02), (1.92, 1.03), (1.92, 1.47), (1.10, 1.47)], "#f4e8d6", "4"),
    ]
    for pts, col, label in polys:
        ax.add_patch(Polygon(pts, closed=True, fc=col, ec=INK, lw=0.8))
        ax.text(
            sum(p[0] for p in pts) / 4,
            sum(p[1] for p in pts) / 4,
            label,
            ha="center",
            va="center",
            fontsize=9,
        )
    ax.plot([1.19, 1.35, 1.10], [0.58, 1.02, 1.47], color=INK, lw=2)
    ax.text(1.18, 0.36, "2 blocks, 4 fragments", ha="center", fontsize=8)
    box(
        2.85,
        2.52,
        1.82,
        1.20,
        "Conventional model",
        "Track development\nSpatial schedule search",
        "#e6f1f4",
    )
    box(
        2.85,
        0.20,
        1.82,
        1.52,
        "Stochastic model",
        "Cohort development,\nfire and regeneration;\nretest operability",
        "#e6f1f4",
    )
    box(5.22, 2.52, 1.62, 1.20, "Predictions", "Harvest, spatial\nconstraints")
    box(
        5.22, 0.20, 1.62, 1.52, "Realized outcomes", "Harvest and area,\nbiomass, burned\nfootprint"
    )
    arrow((2.22, 3.1), (2.83, 3.1))
    arrow((2.22, 1.87), (2.83, 2.70))
    arrow((2.22, 1.0), (2.83, 1.0))
    arrow((2.22, 2.70), (2.83, 1.58))
    arrow((4.69, 3.1), (5.20, 3.1))
    arrow((4.69, 0.95), (5.20, 0.95))
    arrow((3.76, 2.50), (3.76, 1.74))
    ax.text(3.88, 2.10, "Fixed schedule", fontsize=8.5, va="center")
    fig.subplots_adjust(left=0.005, right=0.995, bottom=0.01, top=0.99)
    fig.savefig(ROOT / "fig_model_concept.pdf")
    plt.close(fig)


def screening() -> None:
    """Show all admitted schedules relative to their own target."""
    fig, axs = plt.subplots(2, 1, figsize=(6.7, 5.7), sharex=True, sharey=True)
    for i, (ax, tsa) in enumerate(zip(axs, ("tsa23", "tsa29"))):
        ranks = pd.read_csv(DATA / f"ranking_{tsa}.csv")
        runs = pd.read_csv(DATA / f"screening_outcomes_{tsa}.csv")
        ax.axhspan(95, 105, color=PALE, zorder=0)
        ax.axhline(100, color="#6c767a", lw=0.65, ls="--")
        ax.axvline(3.5, color="#b8bfc1", lw=0.7)
        for row in ranks.itertuples():
            x = (0 if row.spatial == "open" else 4) + [0.6, 0.8, 1.0, 1.2].index(row.level)
            x += -0.13 if row.seed == 7 else 0.13
            y = runs.loc[runs.candidate == row.candidate, "harvested_volume_m3"] / row.band_m3 * 100
            c = BLUE if row.spatial == "spatial" else ORANGE
            ax.scatter(
                x,
                100 * row.deterministic_decade1_m3 / row.band_m3,
                marker="D",
                facecolor="white",
                edgecolor=c,
                linewidth=0.9,
                s=26,
                zorder=3,
            )
            ax.vlines(x, y.min(), y.max(), color=c, alpha=0.65, lw=1.05)
            ax.scatter(x, y.mean(), c=c, marker="o", s=27, zorder=3, edgecolor="white", lw=0.35)
        ax.set_ylim(0, 113)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_title(f"({'ab'[i]}) TSA {23 if i == 0 else 29}", loc="left", weight="bold")
        ax.grid(axis="y", alpha=0.15)
        if i == 0:
            ax.text(1.5, 109, "Unrestricted", ha="center", fontsize=10)
            ax.text(5.5, 109, "Spatially constrained", ha="center", fontsize=10)
        if i == 1:
            ax.text(3.0, 5, "Excluded slot", ha="center", fontsize=8, color="#555555")
        ax.set_xlim(-0.55, 7.55)
    axs[1].set_xticks(range(8), ["60", "80", "100", "120"] * 2)
    axs[1].set_xlabel("Harvest target (% of subset reference)")
    fig.supylabel("First-decade scheduled harvest (% of target)", x=0.018)
    handles = [
        Line2D([], [], marker="D", mfc="white", mec=INK, ls="", label="Conventional"),
        Line2D([], [], marker="o", color=INK, ls="", label="Fire: mean (min–max)"),
        Patch(fc=PALE, ec="none", label="Target band"),
    ]
    fig.legend(
        handles=handles,
        loc="lower center",
        bbox_to_anchor=(0.5, 0.005),
        ncol=3,
        frameon=False,
        fontsize=9,
    )
    fig.subplots_adjust(left=0.115, right=0.985, bottom=0.15, top=0.94, hspace=0.29)
    fig.savefig(ROOT / "fig_screening_harvest.pdf")
    plt.close(fig)


def holdout() -> None:
    """Plot paired independent holdout outcomes as percentages of target."""
    tsa23 = pd.concat(
        [
            pd.read_csv(DATA / "holdout_outcomes_tsa23.csv"),
            pd.read_csv(DATA / "holdout_outcomes_tsa23_open.csv"),
        ]
    )
    tsa29 = pd.read_csv(DATA / "holdout_outcomes_tsa29.csv")
    cases = [
        (
            tsa23,
            "L120-open-s7",
            "L120-open-s42",
            "(a) TSA 23\nFixed policy",
            ("Conventional", "Ensemble"),
        ),
        (
            tsa23,
            "L120-open-s7",
            "L120-spatial-s42",
            "(b) TSA 23\nAcross policies",
            ("Conventional", "Ensemble"),
        ),
        (
            tsa29,
            "L120-spatial-s42",
            "L120-spatial-s7",
            "(c) TSA 29\nTop two schedules",
            ("Runner-up", "Common"),
        ),
    ]
    fig, axs = plt.subplots(1, 3, figsize=(6.7, 3.9), sharey=True)
    for ax, (data, a, b, title, labels) in zip(axs, cases):
        p = data.pivot(index="tape", columns="candidate", values="harvested_volume_m3")
        target = data.loc[data.candidate == a, "band_m3"].iloc[0]
        x, y = p[a] / target * 100, p[b] / target * 100
        ax.axhspan(95, 105, color=PALE, zorder=0)
        ax.axhline(100, color="#6c767a", ls="--", lw=0.75)
        for left, right in zip(x, y):
            ax.plot(
                [0, 1],
                [left, right],
                color=BLUE if right > left else ORANGE,
                lw=0.6,
                alpha=0.30,
                zorder=1,
            )
        ax.scatter([0] * len(x), x, c=ORANGE, s=8, alpha=0.50, zorder=2)
        ax.scatter([1] * len(y), y, c=BLUE, s=8, alpha=0.50, zorder=2)
        ax.plot(
            [0, 1], [x.mean(), y.mean()], color=INK, lw=1.6, marker="D", mfc="white", ms=5, zorder=4
        )
        ax.set_title(title, fontsize=10, weight="bold")
        ax.set_xlim(-0.27, 1.27)
        ax.set_ylim(0, 110)
        ax.set_xticks([0, 1], labels, fontsize=8, rotation=18)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.grid(axis="y", alpha=0.15)
    axs[0].set_ylabel("First-decade harvest (% of target)")
    fig.legend(
        handles=[
            Patch(fc=PALE, ec="none", label="Target band"),
            Line2D([], [], color=INK, marker="D", mfc="white", label="Mean"),
        ],
        loc="lower center",
        ncol=2,
        frameon=False,
        fontsize=9,
    )
    fig.subplots_adjust(left=0.115, right=0.99, bottom=0.22, top=0.82, wspace=0.22)
    fig.savefig(ROOT / "fig_holdout_harvest.pdf")
    plt.close(fig)


def graphical_abstract() -> None:
    """Summarize the method and fixed-policy TSA 23 result at review size."""
    data = pd.concat(
        [
            pd.read_csv(DATA / "holdout_outcomes_tsa23.csv"),
            pd.read_csv(DATA / "holdout_outcomes_tsa23_open.csv"),
        ]
    )
    a = "L120-open-s7"
    b = "L120-open-s42"
    means = [data.loc[data.candidate == c, "harvested_volume_m3"].mean() / 1000 for c in (a, b)]
    target = data.loc[data.candidate == a, "band_m3"].iloc[0] / 1000
    fig = plt.figure(figsize=(9.5, 3.8))
    ax = fig.add_axes([0.02, 0.05, 0.44, 0.90])
    ax.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    for y, title, body in [
        (0.72, "Shared spatial forest model", "Fragment state · block treatments"),
        (0.43, "Conventional schedule search", "Deterministic growth and yield"),
        (0.14, "Stochastic schedule evaluation", "Fire · succession · revised operability"),
    ]:
        ax.add_patch(
            FancyBboxPatch(
                (0.04, y), 0.92, 0.20, boxstyle="round,pad=.012", ec=INK, fc="#e6f1f4", lw=0.85
            )
        )
        ax.text(0.5, y + 0.134, title, ha="center", weight="bold", fontsize=12)
        ax.text(0.5, y + 0.053, body, ha="center", fontsize=10)
    for y in (0.72, 0.43):
        ax.annotate(
            "",
            xy=(0.5, y - 0.075),
            xytext=(0.5, y - 0.005),
            arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.35},
        )
    ax2 = fig.add_axes([0.56, 0.22, 0.40, 0.63])
    ax2.axvspan(target * 0.95, target * 1.05, color=PALE)
    ax2.barh([1, 0], means, color=[ORANGE, BLUE], height=0.48)
    for yy, m in zip([1, 0], means):
        ax2.text(m + 2, yy, f"{m:.1f}", va="center", fontsize=12, weight="bold", color=INK)
    ax2.set_yticks([1, 0], ["Conventional", "Ensemble"], fontsize=10)
    ax2.set_xlim(0, 116)
    ax2.set_xlabel("Mean harvest (1,000 m³)", fontsize=11)
    ax2.set_title("TSA 23 · fixed target and spatial policy", fontsize=11, weight="bold")
    ax2.text(target, 0.53, "Target\nband", ha="center", va="center", fontsize=9, color=INK)
    fig.text(
        0.56,
        0.04,
        "30 paired realizations; hypothetical fire scenario.\nNeither schedule met the target; both criteria agreed in TSA 29.",
        fontsize=9,
        color=INK,
        ha="left",
    )
    fig.savefig(ROOT / "graphical_abstract.pdf")
    plt.close(fig)


if __name__ == "__main__":
    concept()
    screening()
    holdout()
    graphical_abstract()
```

## Study area map

```python
"""Make the manuscript's study-area and harvest comparison figures.

Inputs: published replacement-experiment tables and the vector study-area
figure (FEMIC fragment and TSA geometries); BC outline from Natural Earth
1:50m admin-1, blob 1a362ae0bfbe1f2768071e58a2905a5561039703,
extracted for British Columbia and projected to EPSG:3005 using GDAL.
The locator reproduces the plotted TSA polygons, not missing fragment data.
"""

from pathlib import Path
import json
import fitz
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PatchCollection
from matplotlib.patches import PathPatch, Patch
from matplotlib.path import Path as MPath
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "results/block_eligibility_replacement"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "savefig.dpi": 300,
    }
)
GREEN = "#24736c"
ORANGE = "#a9541e"
INK = "#24333c"


def vector_path(drawing, transform):
    """Recover original plotted polygon segments in map coordinates."""
    vertices, codes = [], []
    previous = None
    for item in drawing["items"]:
        if item[0] != "l":
            raise ValueError(f"Unexpected plotted path type: {item[0]}")
        start, end = item[1:3]
        if previous is None or start != previous:
            vertices.append(transform(start))
            codes.append(MPath.MOVETO)
        vertices.append(transform(end))
        codes.append(MPath.LINETO)
        previous = end
    return MPath(vertices, codes)


def map_coordinates(i):
    # Fit the coordinate transform to the two explicitly labelled easting
    # ticks in each original PDF panel. The original plot uses equal aspect.
    # Northing tick coordinates are read from the vector tick marker itself.
    if i == 0:
        x0, y0, k, e0, n0 = 53.31090164, 255.03207397, 33.92367172 / 20, 1260, 680
    else:
        x0, y0, k, e0, n0 = 378.44653320, 259.79095459, 41.58740234 / 50, 1000, 650
    return lambda p: ((e0 + (p.x - x0) / k), (n0 - (p.y - y0) / k))


def scale(ax, km):
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    x = x0 + (x1 - x0) * 0.06
    y = y0 + (y1 - y0) * 0.06
    ax.plot([x, x + km], [y, y], color=INK, lw=2, solid_capstyle="butt", zorder=5)
    ax.plot([x, x], [y - (y1 - y0) * 0.012, y + (y1 - y0) * 0.012], color=INK, lw=0.8, zorder=5)
    ax.plot(
        [x + km, x + km],
        [y - (y1 - y0) * 0.012, y + (y1 - y0) * 0.012],
        color=INK,
        lw=0.8,
        zorder=5,
    )
    ax.text(x + km / 2, y + (y1 - y0) * 0.023, f"{km:g} km", ha="center", va="bottom", fontsize=8)
    ax.annotate(
        "GN",
        xy=(0.96, 0.96),
        xytext=(0.96, 0.83),
        xycoords="axes fraction",
        ha="center",
        va="center",
        fontsize=8,
        arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.1},
    )


def map_figure():
    src = fitz.open(DATA / "fig_study_area_subsets.pdf")
    shapes = src[0].get_drawings()
    boundaries = [d for d in shapes if d["fill"] and 0.94 < d["fill"][0] < 0.95]
    assert len(boundaries) == 2
    # Upper-panel geometries use the plotted dark-green subset colour.
    outlines, fragments = [], []
    for i, boundary in enumerate(boundaries):
        tf = map_coordinates(i)
        outlines.append(vector_path(boundary, tf))
        b = boundary["rect"]
        plotted = [
            d
            for d in shapes
            if d["fill"]
            and 0.18 < d["fill"][0] < 0.19
            and d["rect"].y1 < 295
            and b.intersects(d["rect"])
        ]
        fragments.append([vector_path(d, tf) for d in plotted])
    fig = plt.figure(figsize=(7.0, 4.6))
    gs = fig.add_gridspec(
        2,
        2,
        width_ratios=(1.0, 1.47),
        height_ratios=(1, 1),
        left=0.025,
        right=0.985,
        bottom=0.12,
        top=0.93,
        wspace=0.17,
        hspace=0.25,
    )
    ax = fig.add_subplot(gs[:, 0])
    prov = json.loads((ROOT / "figure_inputs" / "bc_albers.geojson").read_text())["features"][0][
        "geometry"
    ]
    coords = prov["coordinates"]
    if prov["type"] == "Polygon":
        coords = [coords]
    for poly in coords:
        ring = np.asarray(poly[0]) / 1000
        ax.fill(ring[:, 0], ring[:, 1], facecolor="#e6ebe7", edgecolor="#899a9b", lw=0.55)
    for i, path in enumerate(outlines):
        ax.add_patch(PathPatch(path, facecolor=[GREEN, ORANGE][i], edgecolor=INK, lw=0.7, zorder=3))
    ax.set_aspect("equal")
    ax.autoscale_view()
    ax.margins(0.05)
    ax.set_title("(a) British Columbia", loc="left", weight="bold")
    for i, path in enumerate(outlines):
        xx, yy = path.vertices.mean(axis=0)
        ax.annotate(
            f"TSA {23 if i == 0 else 29}",
            (xx, yy),
            xytext=(18, 13 if i == 0 else -18),
            textcoords="offset points",
            fontsize=8,
            color=[GREEN, ORANGE][i],
            weight="bold",
            arrowprops={"arrowstyle": "-", "color": INK, "lw": 0.6},
        )
    scale(ax, 200)
    ax.axis("off")
    for i in range(2):
        p = outlines[i]
        ax = fig.add_subplot(gs[i, 1])
        ax.add_patch(PathPatch(p, facecolor="#e6ebe7", edgecolor=INK, lw=0.8))
        # Centres of polygon bounding boxes provide visible location symbols.
        centres = np.array(
            [(p.vertices.min(axis=0) + p.vertices.max(axis=0)) / 2 for p in fragments[i]]
        )
        ax.scatter(
            centres[:, 0],
            centres[:, 1],
            s=2.8,
            marker="o",
            c=GREEN,
            linewidth=0,
            alpha=0.75,
            zorder=2,
        )
        ax.set_aspect("equal")
        ax.autoscale_view()
        ax.margins(0.20)
        ax.set_title(
            ["(b) 100 Mile House (TSA 23)", "(c) Nicola (TSA 29)"][i], loc="left", weight="bold"
        )
        scale(ax, [25, 50][i])
        ax.axis("off")
    fig.legend(
        handles=[
            Patch(facecolor="#e6ebe7", edgecolor=INK, label="Timber supply area"),
            Line2D(
                [],
                [],
                color=GREEN,
                marker="o",
                ls="",
                markersize=4,
                label="Available fragment locations",
            ),
        ],
        loc="lower center",
        bbox_to_anchor=(0.60, 0.063),
        ncol=2,
        frameon=False,
        fontsize=8,
    )
    fig.text(
        0.5,
        0.018,
        "Sources: FEMIC forest estate instances; Natural Earth (1:50m).  BC Albers; GN = grid north.",
        fontsize=7.5,
        ha="center",
        color=INK,
    )
    fig.savefig(ROOT / "fig_study_landscapes.pdf")
    plt.close(fig)


if __name__ == "__main__":
    map_figure()
```
