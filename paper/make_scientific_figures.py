"""Draw the model schematic and preliminary results from the archived CSVs.

Run from any directory with Python, matplotlib, NumPy and pandas installed.
No simulation or alteration of the recorded data is performed.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

plt.switch_backend("Agg")

ROOT = Path(__file__).resolve().parent
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
        "savefig.dpi": 180,
    }
)

# Illustrative fragment geometry; not geographical data.
fig, ax = plt.subplots(figsize=(7.0, 3.7))
ax.set(xlim=(0, 10), ylim=(0, 5))
ax.set_aspect("equal")
ax.axis("off")
polygons = [
    [(0.3, 2.85), (1.65, 2.85), (1.9, 1.8), (0.3, 1.8)],
    [(0.3, 1.8), (1.9, 1.8), (1.3, 0.75), (0.3, 0.75)],
    [(1.65, 2.85), (3.0, 2.85), (3.0, 1.7), (1.9, 1.8)],
    [(1.9, 1.8), (3.0, 1.7), (3.0, 0.75), (1.3, 0.75)],
]
for i, vertices in enumerate(polygons):
    color = ["#c5dac2", "#e1e9b3", "#a8ccd4", "#d8e3ec"][i]
    ax.add_patch(Polygon(vertices, closed=True, facecolor=color, edgecolor="#354e45", lw=0.8))
    x, y = np.asarray(vertices).mean(axis=0)
    ax.text(x, y, f"$f_{i + 1}$", ha="center", va="center")
ax.add_patch(Rectangle((0.3, 0.75), 2.7, 2.1, fill=False, edgecolor="#223f39", lw=1.8))
ax.plot([1.65, 1.9, 1.3], [2.85, 1.8, 0.75], color="#223f39", lw=2.2)
ax.text(0.97, 3.03, "Block 1", ha="center", weight="bold")
ax.text(2.32, 3.03, "Block 2", ha="center", weight="bold")
ax.text(1.65, 3.88, "Forest inventory", ha="center", weight="bold", fontsize=11)
ax.text(
    1.65,
    3.47,
    "Fragment-specific tracks, ages,\ncurves and treatment eligibility",
    ha="center",
    va="center",
)
ax.text(1.65, 0.35, "A schedule treats whole blocks", ha="center", fontsize=8.5)
# Use plain boxes and arrows to represent actual model relations.
for left, bottom, width, height, title, body, fill in [
    (
        3.75,
        3.05,
        2.65,
        1.25,
        "Conventional model",
        "Growth and yield\nSpatial schedule search",
        "#ecf2ef",
    ),
    (
        3.75,
        0.55,
        2.65,
        1.45,
        "Stochastic model",
        "Cohort development\nFire, mortality, regeneration",
        "#eff2f6",
    ),
    (
        7.25,
        1.72,
        2.45,
        1.50,
        "Outcomes",
        "Harvest and target attainment\nBiomass, fire footprint",
        "#f6f4e9",
    ),
]:
    ax.add_patch(
        Rectangle((left, bottom), width, height, facecolor=fill, edgecolor="#56676a", lw=0.9)
    )
    ax.text(left + width / 2, bottom + height - 0.32, title, ha="center", weight="bold")
    ax.text(
        left + width / 2, bottom + height / 2 - 0.18, body, ha="center", va="center", fontsize=8.2
    )
for start, end in [
    ((3.0, 2.55), (3.75, 3.60)),
    ((3.0, 1.05), (3.75, 1.30)),
    ((5.08, 3.05), (5.08, 2.00)),
    ((6.4, 3.6), (7.25, 2.85)),
    ((6.4, 1.3), (7.25, 2.1)),
]:
    ax.add_patch(
        FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=11, color="#506065", lw=1.15)
    )
ax.text(5.27, 2.52, "Same schedule", fontsize=8, va="center")
fig.savefig(ROOT / "fig_model_concept.pdf", bbox_inches="tight", pad_inches=0.09)
plt.close(fig)

# Both figures explicitly concern the historical partial-block policy.
fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.5), layout="constrained")
palette = {0.6: "#1d72a4", 0.8: "#91803a", 1.0: "#38865b", 1.2: "#a23d56"}
for ax, file_name, name in zip(
    axes, ["e9d_v3_ranking.csv", "tsa29_ranking.csv"], ["TSA23", "TSA29"], strict=True
):
    data = pd.read_csv(ROOT / "results" / file_name)
    bound = (max(data["h0_decade1_m3"].max(), data["h1_mean_m3"].max()) / 1000) * 1.12
    ax.plot([0, bound], [0, bound], ls="--", lw=0.8, color="#819097")
    for row in data.itertuples(index=False):
        ax.scatter(
            row.h0_decade1_m3 / 1000,
            row.h1_mean_m3 / 1000,
            color=palette[row.level],
            marker="o" if row.spatial == "open" else "^",
            s=36,
            edgecolors="white",
            linewidths=0.45,
            zorder=3,
        )
    for which in ["h0_rank", "h1_rank"]:
        row = data.loc[data[which].idxmin()]
        both = row.h0_rank == 1 and row.h1_rank == 1
        if which == "h1_rank" and both:
            continue
        label = "D=S" if both else ("D" if which == "h0_rank" else "S")
        dx, dy = (-27, 9) if both else ((-12, -14) if label == "D" else (5, 7))
        ax.annotate(
            label,
            (row.h0_decade1_m3 / 1000, row.h1_mean_m3 / 1000),
            xytext=(dx, dy),
            textcoords="offset points",
            weight="bold",
            fontsize=8,
        )
    ax.set(xlim=(0, bound), ylim=(0, bound), title=name, xlabel="Conventional harvest (10³ m³)")
    ax.grid(alpha=0.20)
axes[0].set_ylabel("Mean realized harvest (10³ m³)")
legend = [
    Line2D(
        [0],
        [0],
        marker="o",
        color="none",
        markerfacecolor=c,
        markeredgecolor="none",
        label=f"{k:.0%}",
        markersize=6,
    )
    for k, c in palette.items()
]
legend += [
    Line2D(
        [0],
        [0],
        marker=m,
        color="none",
        markerfacecolor="#555555",
        markeredgecolor="none",
        label=lab,
        markersize=6,
    )
    for m, lab in [("o", "Unrestricted"), ("^", "Restricted")]
]
fig.legend(handles=legend, loc="outside lower center", ncol=6, fontsize=7.6, frameon=False)
fig.savefig(ROOT / "fig_preliminary_rankings.pdf")
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.9), layout="constrained")
for ax, file_name, name, target, labels in zip(
    axes,
    ["e9d_v3_heldout_comparison.csv", "tsa29_confirmation.csv"],
    ["TSA23", "TSA29"],
    [89457 * 1.2, 32629.2],
    [
        ("Deterministic\nselection", "Ensemble\nselection"),
        ("Second\nensemble rank", "First\nensemble rank"),
    ],
    strict=True,
):
    data = pd.read_csv(ROOT / "results" / file_name)
    columns = [c for c in data if c.endswith("_harvest_m3") and not c.startswith("difference_")]
    restricted = data[columns[0]].to_numpy() / 1000
    unrestricted = data[columns[1]].to_numpy() / 1000
    ax.axhspan(
        target * 0.95 / 1000,
        target * 1.05 / 1000,
        color="#d8e6cf",
        alpha=0.85,
        label="Harvest band",
        zorder=0,
    )
    # A fixed deterministic jitter separates realizations without altering values.
    jitter = np.linspace(-0.12, 0.12, len(data))
    for xoff, a, b in zip(jitter, unrestricted, restricted, strict=True):
        ax.plot([xoff, 1 + xoff], [a, b], color="#8b9497", alpha=0.45, lw=0.55)
    ax.scatter(jitter, unrestricted, s=13, c="#a23d56", alpha=0.9, zorder=3)
    ax.scatter(1 + jitter, restricted, s=13, c="#1d7275", alpha=0.9, zorder=3)
    ax.scatter(
        [0, 1],
        [np.mean(unrestricted), np.mean(restricted)],
        marker="D",
        s=45,
        c=["#a23d56", "#1d7275"],
        edgecolors="#172327",
        linewidths=1.1,
        zorder=5,
    )
    ax.set(xlim=(-0.32, 1.32), ylim=(0, target * 1.16 / 1000), title=name)
    ax.set_xticks([0, 1], labels)
    ax.grid(axis="y", alpha=0.20)
axes[0].set_ylabel("First-decade harvested volume (10³ m³)")
fig.savefig(ROOT / "fig_preliminary_harvest.pdf")
plt.close(fig)
