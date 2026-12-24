#!/usr/bin/env python3
r"""Audit the spatial rules of the portfolio on the schedules the process path actually runs.

The optimizer satisfied the opening and green-up rules on the schedule it produced, which carries
clear-cut and fuel-treatment rows. The portfolio runs the clear-cut rows only. This script applies
the same rules, with the same library functions, to both versions of every candidate, so the
effect of the filter on spatial compliance is visible.

The rules mirror ``ws4/patch/constraints.py``: an opening is a connected patch of blocks
disturbed in the same year, and a green-up violation is an adjacent pair whose closest
disturbance years are closer than the interval. They are recomputed here rather than imported,
so the check is independent of the optimizer's own constraint report.

Command-line usage::

    python experiments/scripts/audit_portfolio_spatial.py \
        --portfolio experiments/portfolio/portfolio.csv --runtime /path/to/runtime \
        --dataset subset_1000 --out paper/results/e9d_portfolio_spatial_audit.csv
"""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

MAX_OPENING_HA: float = 40.0
MIN_GREEN_UP_YEARS: int = 10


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


def block_areas(dataset: Path) -> dict[int, float]:
    """Return the area of each block of a compiled dataset.

    Parameters
    ----------
    dataset : Path
        The compiled dataset directory.

    Returns
    -------
    dict of int to float
        The summed fragment area of each block, in hectares.
    """
    import pyarrow.parquet as pq

    table = pq.read_table(dataset / "fragments.parquet", columns=["block_id", "area_ha"])
    areas: dict[int, float] = defaultdict(float)
    for block, area in zip(
        table.column("block_id").to_pylist(), table.column("area_ha").to_pylist(), strict=True
    ):
        areas[int(block)] += float(area)
    return dict(areas)


def block_edges(topology: Path) -> list[tuple[int, int]]:
    """Return the block adjacency edges of a topology file.

    Parameters
    ----------
    topology : Path
        The topology CSV.

    Returns
    -------
    list of tuple of (int, int)
        The undirected edges.
    """
    edges: list[tuple[int, int]] = []
    with topology.open(encoding="utf-8") as handle:
        next(handle)
        for line in handle:
            parts = line.strip().split(",")
            if len(parts) >= 2:
                edges.append((int(parts[0]), int(parts[1])))
    return edges


def connected_patches(selected: list[int], edges: list[tuple[int, int]]) -> list[list[int]]:
    """Return the connected patches of a set of blocks.

    Parameters
    ----------
    selected : list of int
        The blocks disturbed in one year.
    edges : list of tuple of (int, int)
        The block adjacency edges.

    Returns
    -------
    list of list of int
        The connected components, each sorted, in ascending order of their smallest block.
    """
    adjacency: dict[int, set[int]] = {block: set() for block in selected}
    for source, target in edges:
        if source in adjacency and target in adjacency:
            adjacency[source].add(target)
            adjacency[target].add(source)
    seen: set[int] = set()
    patches: list[list[int]] = []
    for block in sorted(adjacency):
        if block in seen:
            continue
        stack = [block]
        component: list[int] = []
        seen.add(block)
        while stack:
            current = stack.pop()
            component.append(current)
            for neighbour in adjacency[current]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    stack.append(neighbour)
        patches.append(sorted(component))
    return sorted(patches)


def opening_violations(
    by_year: dict[int, list[int]],
    edges: list[tuple[int, int]],
    areas: dict[int, float],
    limit: float,
) -> list[dict[str, object]]:
    """Return one record per patch whose area exceeds the maximum opening size.

    Parameters
    ----------
    by_year : dict of int to list of int
        The blocks disturbed in each year.
    edges : list of tuple of (int, int)
        The block adjacency edges.
    areas : dict of int to float
        The area of each block.
    limit : float
        The maximum permitted opening area.

    Returns
    -------
    list of dict of str to object
        One record per violating patch.
    """
    records: list[dict[str, object]] = []
    for year, selected in by_year.items():
        for patch in connected_patches(selected, edges):
            area = sum(areas.get(block, 0.0) for block in patch)
            if area > limit:
                records.append({"kind": "opening", "year": int(year), "area_ha": area})
    return records


def green_up_violations(
    by_block: dict[int, list[int]], edges: list[tuple[int, int]], min_years: int
) -> list[dict[str, object]]:
    """Return one record per adjacent pair disturbed within the green-up interval.

    Parameters
    ----------
    by_block : dict of int to list of int
        The years each block is disturbed.
    edges : list of tuple of (int, int)
        The block adjacency edges.
    min_years : int
        The minimum number of years between disturbances of adjacent blocks.

    Returns
    -------
    list of dict of str to object
        One record per violating pair.
    """
    records: list[dict[str, object]] = []
    for source, target in edges:
        years_source = by_block.get(source)
        years_target = by_block.get(target)
        if not years_source or not years_target:
            continue
        gap = min(abs(int(a) - int(b)) for a in years_source for b in years_target)
        if gap < min_years:
            records.append({"kind": "green_up", "block_a": source, "block_b": target})
    return records


def disturbance(schedule: Path) -> tuple[dict[int, list[int]], dict[int, list[int]]]:
    """Return the blocks disturbed in each year and the years each block is disturbed.

    Parameters
    ----------
    schedule : Path
        The schedule CSV.

    Returns
    -------
    tuple of (dict of int to list of int, dict of int to list of int)
        The blocks of each year, and the years of each block.
    """
    by_year: dict[int, list[int]] = defaultdict(list)
    by_block: dict[int, list[int]] = defaultdict(list)
    for row in read_rows(schedule):
        block = int(row["block_id"])
        year = int(row["offset"])
        by_year[year].append(block)
        by_block[block].append(year)
    return dict(by_year), dict(by_block)


def audit_schedule(
    schedule: Path, edges: list[tuple[int, int]], areas: dict[int, float]
) -> dict[str, object]:
    """Apply the opening and green-up rules to one schedule.

    Parameters
    ----------
    schedule : Path
        The schedule CSV.
    edges : list of tuple of (int, int)
        The block adjacency edges.
    areas : dict of int to float
        The area of each block.

    Returns
    -------
    dict of str to object
        The largest opening, the opening violations, and the green-up violations.
    """
    by_year, by_block = disturbance(schedule)
    openings = opening_violations(by_year, edges, areas, MAX_OPENING_HA)
    green = green_up_violations(by_block, edges, MIN_GREEN_UP_YEARS)
    largest = max(
        (
            sum(areas.get(block, 0.0) for block in blocks)
            for blocks in by_year.values()
            for blocks in [blocks]
        ),
        default=0.0,
    )
    return {
        "years_with_harvest": len(by_year),
        "blocks_harvested": len(by_block),
        "opening_violations": len(openings),
        "green_up_violations": len(green),
        "largest_same_year_block_area_ha": round(largest, 3),
    }


def main() -> None:
    """Write the spatial audit of the portfolio.

    Returns
    -------
    None
        The audit table is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, type=str, help="dataset directory name")
    parser.add_argument(
        "--optimizer-tag",
        default="",
        help="suffix of the optimizer output directory (for example _repl)",
    )
    parser.add_argument("--out", required=True, type=Path, help="audit CSV to write")
    args = parser.parse_args()

    dataset = args.runtime / args.dataset
    areas = block_areas(dataset)
    edges = block_edges(dataset / "topology.csv")

    rows: list[dict[str, object]] = []
    for entry in read_rows(args.portfolio):
        candidate = entry["candidate"]
        filtered = args.portfolio.parent / entry["schedule"]
        optimizer = args.runtime / f"portfolio_opt_{candidate}{args.optimizer_tag}" / "schedule.csv"
        row: dict[str, object] = {
            "candidate": candidate,
            "spatial_regime": entry["spatial"],
            "max_opening_ha": MAX_OPENING_HA,
            "min_green_up_years": MIN_GREEN_UP_YEARS,
        }
        for label, path in (("filtered", filtered), ("optimizer", optimizer)):
            if not path.is_file():
                row[f"{label}_available"] = False
                continue
            result = audit_schedule(path, edges, areas)
            row[f"{label}_available"] = True
            for key, value in result.items():
                row[f"{label}_{key}"] = value
        rows.append(row)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"audited {len(rows)} candidates -> {args.out}")
    for row in rows:
        print(
            f"  {row['candidate']:<20} {row['spatial_regime']:<8} "
            f"filtered openings {row.get('filtered_opening_violations')} "
            f"green-up {row.get('filtered_green_up_violations')} | "
            f"optimizer openings {row.get('optimizer_opening_violations')} "
            f"green-up {row.get('optimizer_green_up_violations')}"
        )


if __name__ == "__main__":
    main()
