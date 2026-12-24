# Scientific editorial revision — 2026-12-24

Manuscript task P4.3 (#36); author review #49; based on computational commits `6ec5325e035e6eb29c14f325dc4546fd2cc40453` and `b8fee7f67e2e67edd0a96bdf03de11bbbdf70209`. This editorial branch is separate from the remote computational agent's branch so no results or experiment scripts are overwritten. This is not phase closure or submission approval.

## Evidence
- Treatment logic and execution revision: `notes/reference/block-eligibility-corrected-evidence.md`, `experiments/configs/block_eligibility_replacement_protocol.yaml`, `experiments/instances.lock.yaml`, and WS4 #1498/#1499.
- Model architecture: `notes/reference/unified-architecture-evidence.md`, scientific formulation retained and clarified. The graph fire scenario is distinguished from FBP/raster capabilities.
- Results: `paper/results/block_eligibility_replacement/` (rankings, admissibility, screening, holdout, fire-off, no-action and accounting tables). The preliminary archived schedule evaluation is no longer a main result. Recomputed selected means, paired interval endpoints, attainment counts, screening shortfalls and no-action footprint from the committed tables. Fire-off refused area is not universally zero: 14.574 ha on TSA23 L120-spatial-s42; 0.513 ha on TSA29 L120-spatial-s7. Corrected the manuscript accordingly.
- The overall TSA23 contrast varies spatial policy as well as schedule. The supplemental fixed-policy holdout comparison was completed at b8fee7f6. Independently paired the 30 rows in holdout_outcomes_tsa23_open.csv with existing L120-open-s7 rows on seeds 801–830; all new runs were ok and used the same software revision. Mean harvest 29,205.682 vs 19,237.274 m3, difference 9,968.408 m3 (95% paired t CI 8,023.157–11,913.660, 29/30 favour ensemble choice); treated area difference +46.626 ha [36.841, 56.411]; biomass difference -1,556.098 t [-3,987.357, 875.162]; distinct-fragment footprint difference -17.395 ha [-55.180, 20.389]; target 0/30 for both. The fixed-policy contrast now anchors the abstract, results and discussion; the across-policy contrast remains distinct. In TSA29 both criteria selected the same plan; the top-two comparison is not a selection-method effect.
- Study area context: provincial outline from Natural Earth 1:50m admin-1 (`nvkelso/natural-earth-vector/geojson/ne_50m_admin_1_states_provinces.geojson`, blob `1a362ae0bfbe1f2768071e58a2905a5561039703`); selected British Columbia feature projected to BC Albers with GDAL as `paper/bc_albers.geojson`. The TSA and visible subset paths were reproduced from the existing vector figure using its labelled axis tick coordinates; no missing fragment geometries have been fabricated. Coverage stated in caption. The figure is for geographic context, not spatial measurement.
- The figure recipe below reads the committed results and vector map; it performs no simulations. The two new harvest plots show observed screening ranges and paired holdout outcomes rather than implying independent groups.

## Editorial and verification
ChatGPT assisted with the scientific rewrite, analysis of recorded outputs, figure creation, and editorial review. No simulation engine was independently executed here; the software and data provenance come from the remote agent's committed work. The complete revised 25-page PDF was compiled locally with pdfLaTeX and BibTeX using the existing Elsevier template; the compiled manuscript and figures were visually inspected. No repository dashboard run is claimed here: the workspace contains the manuscript and evidence files but not a complete source checkout. GitHub CI is the remaining repository-wide check. No changes to the software repository, frozen protocol, or raw simulation outputs.

Before submission: confirm software merge and immutable source/version reference; verify actual final PDF in Overleaf; confirm funding and competing-interest/AI declarations with author; complete outstanding independent installation test and journal package. No author approval or journal submission is implied.

## Figure reproduction recipe

Save the following Python code as `paper/make_editorial_figures.py` and run it with Python, Matplotlib, NumPy, pandas and PyMuPDF available. The three generated PDFs are committed alongside the manuscript; there is no build dependency on this optional recipe. The three holdout comparisons include the supplemental fixed-policy analysis.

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
    prov = json.loads((ROOT / "bc_albers.geojson").read_text())["features"][0]["geometry"]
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
        patches = [PathPatch(p) for p in fragments[i]]
        ax.add_collection(PatchCollection(patches, facecolor=GREEN, edgecolor=GREEN, lw=0.14))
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
            Patch(facecolor=GREEN, edgecolor=GREEN, label="Available subset fragment geometry"),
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


def screen_figure():
    fig, axs = plt.subplots(1, 2, figsize=(7, 3.4), layout="constrained")
    for ax, t, title in zip(axs, ["tsa23", "tsa29"], ["(a) TSA 23", "(b) TSA 29"]):
        r = pd.read_csv(DATA / f"ranking_{t}.csv")
        s = pd.read_csv(DATA / f"screening_outcomes_{t}.csv")
        top = 0
        for _, row in r.iterrows():
            d = row.deterministic_decade1_m3 / 1000
            ys = s.loc[s.candidate == row.candidate, "harvested_volume_m3"].to_numpy() / 1000
            col, mark = (GREEN, "o") if row.spatial == "spatial" else (ORANGE, "s")
            ax.vlines(d, ys.min(), ys.max(), color=col, alpha=0.47, lw=0.85, zorder=1)
            ax.scatter(
                d,
                ys.mean(),
                marker=mark,
                color=col,
                edgecolors="white",
                linewidths=0.4,
                s=35,
                zorder=3,
            )
            top = max(top, d, ys.max())
        limit = top * 1.1
        ax.plot([0, limit], [0, limit], color="#89979d", ls="--", lw=1)
        ax.set(
            xlim=(0, limit), ylim=(0, limit), title=title, xlabel="Conventional harvest (1,000 m³)"
        )
        ax.set_aspect("equal", adjustable="box")
        ax.xaxis.set_major_locator(MaxNLocator(5))
        ax.yaxis.set_major_locator(MaxNLocator(5))
    axs[0].set_ylabel("Harvest with wildfire (1,000 m³)")
    axs[1].legend(
        handles=[
            Line2D([], [], color=GREEN, marker="o", ls="", label="Spatial limits"),
            Line2D([], [], color=ORANGE, marker="s", ls="", label="No spatial limits"),
            Line2D([], [], color="#89979d", ls="--", label="Equal harvest"),
        ],
        loc="upper left",
        frameon=False,
        fontsize=8,
    )
    fig.savefig(ROOT / "fig_screening_harvest.pdf")
    plt.close(fig)


def holdout_figure():
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 3.1), layout="constrained")
    tsa23 = pd.concat(
        [
            pd.read_csv(DATA / "holdout_outcomes_tsa23.csv"),
            pd.read_csv(DATA / "holdout_outcomes_tsa23_open.csv"),
        ]
    )
    tsa29 = pd.read_csv(DATA / "holdout_outcomes_tsa29.csv")
    items = [
        (tsa23, "L120-open-s7", "L120-open-s42", "(a) TSA 23\nFixed policy"),
        (tsa23, "L120-open-s7", "L120-spatial-s42", "(b) TSA 23\nAcross policies"),
        (tsa29, "L120-spatial-s42", "L120-spatial-s7", "(c) TSA 29\nTop two"),
    ]
    for i, (ax, (h, a, b, title)) in enumerate(zip(axs, items)):
        p = h.pivot(index="tape", columns="candidate", values="harvested_volume_m3")
        x, y = p[a] / 1000, p[b] / 1000
        if i < 2:
            lo = tsa23.harvested_volume_m3.min() / 1000
            hi = tsa23.harvested_volume_m3.max() / 1000
        else:
            lo, hi = min(x.min(), y.min()), max(x.max(), y.max())
        pad = (hi - lo) * 0.10
        ax.plot([lo - pad, hi + pad], [lo - pad, hi + pad], ls="--", color="#89979d", lw=1)
        ax.scatter(x, y, s=20, alpha=0.82, color=GREEN, edgecolor="white", linewidth=0.35)
        ax.scatter(
            x.mean(), y.mean(), s=60, marker="D", facecolor="white", edgecolor=INK, lw=1.2, zorder=3
        )
        ax.set(xlim=(lo - pad, hi + pad), ylim=(lo - pad, hi + pad), title=title)
        ax.set_aspect("equal", adjustable="box")
        ax.xaxis.set_major_locator(MaxNLocator(4))
        ax.yaxis.set_major_locator(MaxNLocator(4))
    fig.supxlabel("Comparator harvest (1,000 m³)", fontsize=10)
    fig.supylabel("Selected schedule harvest (1,000 m³)", fontsize=10)
    fig.savefig(ROOT / "fig_holdout_harvest.pdf")
    plt.close(fig)


if __name__ == "__main__":
    map_figure()
    screen_figure()
    holdout_figure()
```
