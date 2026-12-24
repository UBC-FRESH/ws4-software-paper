#!/usr/bin/env python3
"""Plot whole-block treatment eligibility at the base year for the two pinned subsets.

The figure has two panels per subset: the blocks classified by the reason their managed part is
inoperable (or unmanaged when the block has no managed fragment), and the fragment area split
into operable managed, inoperable managed, and unmanaged area.

Command-line usage::

    python experiments/scripts/plot_block_eligibility.py \
        --root paper/results/block_eligibility \
        --out paper/results/block_eligibility/fig_block_eligibility.pdf
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

COLOURS: dict[str, str] = {
    "operable": "#5b7f6b",
    "missing": "#b3541e",
    "age": "#7a5c99",
    "unmanaged": "#8a8f98",
    "inoperable": "#c2a25a",
}


def read_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV into row mappings."""
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def classify(rows: list[dict[str, str]]) -> dict[str, float]:
    """Return the block counts and areas by class for one treatment."""
    operable = [r for r in rows if r["operable"] == "True"]
    unmanaged = [r for r in rows if r["veto"] == "unmanaged"]
    missing = [
        r for r in rows if r["veto"] not in ("unmanaged", "") and "absent" in r["veto"].split(";")
    ]
    age = [
        r
        for r in rows
        if r["veto"] not in ("unmanaged", "") and "absent" not in r["veto"].split(";")
    ]
    mixed = [
        r for r in rows if 0.0 < float(r["operable_fragment_area_ha"]) < float(r["managed_area_ha"])
    ]
    return {
        "blocks": len(rows),
        "operable": len(operable),
        "missing": len(missing),
        "age": len(age),
        "unmanaged": len(unmanaged),
        "mixed": len(mixed),
        "area_total": sum(float(r["area_ha"]) for r in rows),
        "area_managed": sum(float(r["managed_area_ha"]) for r in rows),
        "area_operable": sum(float(r["operable_fragment_area_ha"]) for r in rows),
        "area_inoperable": sum(float(r["inoperable_fragment_area_ha"]) for r in rows),
        "area_unmanaged": sum(float(r["unmanaged_area_ha"]) for r in rows),
    }


def main() -> None:
    """Draw and write the eligibility figure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="audit output directory")
    parser.add_argument("--out", required=True, type=Path, help="PDF to write")
    args = parser.parse_args()

    instances = [
        ("TSA23 subset", args.root / "tsa23_subset1000" / "block_eligibility_by_block_CC.csv"),
        ("TSA29 subset", args.root / "tsa29_subset1000" / "block_eligibility_by_block_CC.csv"),
    ]
    stats = [(name, classify(read_rows(path))) for name, path in instances]

    fig, (left, right) = plt.subplots(1, 2, figsize=(9.0, 3.8), constrained_layout=True)
    names = [name for name, _ in stats]

    # Panel A: blocks by operability class.
    operable = [s["operable"] for _, s in stats]
    age_only = [s["age"] for _, s in stats]
    missing = [s["missing"] for _, s in stats]
    unmanaged = [s["unmanaged"] for _, s in stats]
    left.barh(names, operable, color=COLOURS["operable"], label="operable (managed part)")
    left.barh(
        names,
        age_only,
        left=operable,
        color=COLOURS["age"],
        label="managed part inoperable: age/window",
    )
    left.barh(
        names,
        missing,
        left=[o + a for o, a in zip(operable, age_only, strict=True)],
        color=COLOURS["missing"],
        label="managed part inoperable: treatment absent",
    )
    left.barh(
        names,
        unmanaged,
        left=[o + a + m for o, a, m in zip(operable, age_only, missing, strict=True)],
        color=COLOURS["unmanaged"],
        label="unmanaged (no managed fragment)",
    )
    for index, (_name, s) in enumerate(stats):
        left.text(
            s["blocks"] * 1.01,
            index,
            f"operable {s['operable']}; unmanaged {s['unmanaged']}",
            va="center",
            fontsize=8,
        )
    left.set_xlim(0, max(s["blocks"] for _, s in stats) * 1.55)
    left.set_xlabel("blocks (clear-cut, base year)")
    left.set_title("(a) Block operability", fontsize=10)
    left.legend(fontsize=6.5, loc="lower right", frameon=False)

    # Panel B: fragment area by operability class.
    operable_area = [s["area_operable"] for _, s in stats]
    inoperable_area = [s["area_inoperable"] for _, s in stats]
    unmanaged_area = [s["area_unmanaged"] for _, s in stats]
    right.barh(
        names,
        operable_area,
        color=COLOURS["operable"],
        label="managed, operable",
    )
    right.barh(
        names,
        inoperable_area,
        left=operable_area,
        color=COLOURS["inoperable"],
        label="managed, inoperable",
    )
    right.barh(
        names,
        unmanaged_area,
        left=[o + i for o, i in zip(operable_area, inoperable_area, strict=True)],
        color=COLOURS["unmanaged"],
        label="unmanaged",
    )
    for index, (_name, s) in enumerate(stats):
        right.text(
            s["area_total"] * 1.01,
            index,
            f"{s['area_operable']:,.0f} of {s['area_total']:,.0f} ha operable",
            va="center",
            fontsize=8,
        )
    right.set_xlim(0, max(s["area_total"] for _, s in stats) * 1.6)
    right.set_xlabel("fragment area (ha)")
    right.set_title("(b) Area by operability", fontsize=10)
    right.legend(fontsize=6.5, loc="lower right", frameon=False)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out)
    plt.close(fig)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
