#!/usr/bin/env python3
"""Build a block topology edge list for a WS4 instance from its own geometry.

WS4 reads a topology as an undirected edge list with the header
``src_block,dst_block,distance_m``. Every row is treated as adjacency, so this script emits only
pairs of blocks whose polygons touch, within a small tolerance, and records the measured distance.

Command-line usage::

    python paper/build_topology.py --gpkg path/to/model_universe.gpkg --out topology.csv

The geometry is expected in a projected, metric coordinate system, which the instances use.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import geopandas as gpd
from shapely.strtree import STRtree

TOUCH_TOLERANCE_M: float = 1.0
BLOCK_COLUMN: str = "BLOCK"


def build_edges(frame: gpd.GeoDataFrame) -> list[tuple[int, int, float]]:
    """Return the touching block pairs of a geometry frame.

    Parameters
    ----------
    frame : geopandas.GeoDataFrame
        A frame with a block identifier column and polygon geometries in metres.

    Returns
    -------
    list of tuple of (int, int, float)
        One edge per touching pair, as ``(src_block, dst_block, distance_m)``, with
        ``src_block < dst_block`` so that no pair is emitted twice.
    """
    identifiers = [int(value) for value in frame[BLOCK_COLUMN].tolist()]
    geometries = list(frame.geometry)
    tree = STRtree(geometries)

    edges: list[tuple[int, int, float]] = []
    seen: set[tuple[int, int]] = set()
    for index, geometry in enumerate(geometries):
        if geometry is None or geometry.is_empty:
            continue
        for other in tree.query(geometry.buffer(TOUCH_TOLERANCE_M)):
            other_index = int(other)
            if other_index <= index:
                continue
            distance = float(geometry.distance(geometries[other_index]))
            if distance > TOUCH_TOLERANCE_M:
                continue
            source, target = sorted((identifiers[index], identifiers[other_index]))
            if (source, target) in seen:
                continue
            seen.add((source, target))
            edges.append((source, target, round(distance, 3)))
    return sorted(edges)


def main() -> None:
    """Write the topology edge list for one instance.

    Returns
    -------
    None
        The edge list is written to the path given on the command line.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gpkg", required=True, type=Path, help="instance geometry GeoPackage")
    parser.add_argument("--out", required=True, type=Path, help="topology CSV to write")
    args = parser.parse_args()

    frame = gpd.read_file(args.gpkg, columns=[BLOCK_COLUMN])
    edges = build_edges(frame)

    lines = ["src_block,dst_block,distance_m"]
    lines.extend(f"{source},{target},{distance}" for source, target, distance in edges)
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"blocks {len(frame)} edges {len(edges)} -> {args.out}")


if __name__ == "__main__":
    main()
