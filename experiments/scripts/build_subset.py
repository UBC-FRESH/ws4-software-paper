#!/usr/bin/env python3
"""Build a connected block subset of a compiled WS4 dataset, with its induced topology.

The subset is deterministic: it grows a breadth-first neighbourhood over the instance topology from
a documented seed block until it holds the requested number of blocks, keeps the fragments that
belong to those blocks, and writes the edges whose two endpoints both survive.

Every block-scoped and track-scoped table is filtered to the subset, not only fragments and blocks.
That matters for the process engine, whose initialisation cost follows the track, feature, product,
treatment, strata, and group tables rather than the fragment count: a fragment-filtered copy of the
estate still carries the whole estate's tracks and curves.

Command-line usage::

    python experiments/scripts/build_subset.py \
        --dataset runtime/ws4/compiled_ft_econ \
        --topology runtime/ws4/topology_tsa23.csv \
        --blocks 1000 --out runtime/subset_1k
"""

from __future__ import annotations

import argparse
import shutil
from collections import deque
from pathlib import Path

BLOCK_TABLE: str = "blocks.parquet"
FRAGMENT_TABLE: str = "fragments.parquet"
TRACK_TABLE: str = "tracks.parquet"
TREATMENT_TABLE: str = "treatments.parquet"
FEATURE_TABLE: str = "features.parquet"
PRODUCT_TABLE: str = "products.parquet"
CURVE_TABLE: str = "curves.parquet"
STRATA_TABLE: str = "strata.parquet"
GROUP_TABLE: str = "groups.parquet"
BLOCK_COLUMN: str = "block_id"
TRACK_COLUMN: str = "track_id"
CURVE_COLUMN: str = "curve_id"


def read_edges(topology: Path) -> dict[int, list[int]]:
    """Read a topology edge list into an adjacency map.

    Parameters
    ----------
    topology : Path
        The ``src_block,dst_block,distance_m`` edge list.

    Returns
    -------
    dict of int to list of int
        The neighbours of each block that appears in the edge list.
    """
    adjacency: dict[int, list[int]] = {}
    with topology.open(encoding="utf-8") as handle:
        next(handle)
        for line in handle:
            parts = line.strip().split(",")
            if len(parts) < 3:
                continue
            source, target = int(parts[0]), int(parts[1])
            adjacency.setdefault(source, []).append(target)
            adjacency.setdefault(target, []).append(source)
    return adjacency


def choose_seed(adjacency: dict[int, list[int]]) -> int:
    """Choose the seed block of the neighbourhood.

    The seed is the smallest block identifier with at least four neighbours, so that the
    neighbourhood starts from a block that is connected to the rest of the estate rather than from
    an isolated fragment.

    Parameters
    ----------
    adjacency : dict of int to list of int
        The adjacency map from :func:`read_edges`.

    Returns
    -------
    int
        The chosen seed block identifier.

    Raises
    ------
    ValueError
        When no block has at least four neighbours.
    """
    candidates = sorted(block for block, neighbours in adjacency.items() if len(neighbours) >= 4)
    if not candidates:
        raise ValueError("no block has at least four neighbours")
    return candidates[0]


def neighbourhood(adjacency: dict[int, list[int]], seed: int, blocks: int) -> list[int]:
    """Grow a breadth-first neighbourhood from the seed block.

    Parameters
    ----------
    adjacency : dict of int to list of int
        The adjacency map from :func:`read_edges`.
    seed : int
        The block the neighbourhood starts from.
    blocks : int
        The number of blocks to keep.

    Returns
    -------
    list of int
        The kept block identifiers, in discovery order.
    """
    seen = [seed]
    visited = {seed}
    queue = deque([seed])
    while queue and len(seen) < blocks:
        current = queue.popleft()
        for neighbour in sorted(adjacency.get(current, [])):
            if neighbour in visited:
                continue
            visited.add(neighbour)
            seen.append(neighbour)
            queue.append(neighbour)
            if len(seen) >= blocks:
                break
    return seen


def filter_table(source: Path, target: Path, column: str, keep: set[int]) -> int:
    """Write the rows of a table whose identifier column is in a keep set.

    Parameters
    ----------
    source : Path
        The table to filter.
    target : Path
        Where the filtered table is written.
    column : str
        The identifier column to test.
    keep : set of int
        The identifiers to keep.

    Returns
    -------
    int
        The number of rows written.
    """
    import pyarrow.parquet as pq

    table = pq.read_table(source)
    mask = [value in keep for value in table.column(column).to_pylist()]
    filtered = table.filter(mask)
    pq.write_table(filtered, target)
    return int(filtered.num_rows)


def write_subset(dataset: Path, out: Path, keep: set[int], topology: Path) -> dict[str, int]:
    """Write the subset dataset and its induced topology.

    Parameters
    ----------
    dataset : Path
        The compiled dataset to subset.
    out : Path
        The directory to write. It must not exist.
    keep : set of int
        The block identifiers to keep.
    topology : Path
        The full topology, which is filtered to the kept blocks.

    Returns
    -------
    dict of str to int
        The number of rows written for each filtered table, and the edge count under ``edges``.

    Raises
    ------
    FileExistsError
        When ``out`` already exists.
    """
    import pyarrow.parquet as pq

    if out.exists():
        raise FileExistsError(f"{out} already exists")
    out.mkdir(parents=True)

    counts: dict[str, int] = {}
    counts["blocks"] = filter_table(dataset / BLOCK_TABLE, out / BLOCK_TABLE, BLOCK_COLUMN, keep)
    counts["fragments"] = filter_table(
        dataset / FRAGMENT_TABLE, out / FRAGMENT_TABLE, BLOCK_COLUMN, keep
    )
    counts["groups"] = filter_table(dataset / GROUP_TABLE, out / GROUP_TABLE, BLOCK_COLUMN, keep)

    fragments = pq.read_table(out / FRAGMENT_TABLE, columns=[TRACK_COLUMN])
    tracks = set(fragments.column(TRACK_COLUMN).to_pylist())
    treatments = pq.read_table(dataset / TREATMENT_TABLE)
    reachable = set(tracks)
    for _ in range(8):
        added = {
            int(value)
            for value, track in zip(
                treatments.column("new_track").to_pylist(),
                treatments.column(TRACK_COLUMN).to_pylist(),
                strict=True,
            )
            if track in reachable and value is not None and int(value) not in reachable
        }
        if not added:
            break
        reachable |= added
    tracks = reachable

    counts["tracks"] = filter_table(dataset / TRACK_TABLE, out / TRACK_TABLE, TRACK_COLUMN, tracks)
    counts["treatments"] = filter_table(
        dataset / TREATMENT_TABLE, out / TREATMENT_TABLE, TRACK_COLUMN, tracks
    )
    counts["features"] = filter_table(
        dataset / FEATURE_TABLE, out / FEATURE_TABLE, TRACK_COLUMN, tracks
    )
    counts["products"] = filter_table(
        dataset / PRODUCT_TABLE, out / PRODUCT_TABLE, TRACK_COLUMN, tracks
    )
    counts["strata"] = filter_table(
        dataset / STRATA_TABLE, out / STRATA_TABLE, TRACK_COLUMN, tracks
    )

    curves: set[int] = set()
    for table_name in (FEATURE_TABLE, PRODUCT_TABLE):
        table = pq.read_table(out / table_name, columns=[CURVE_COLUMN])
        curves |= {int(value) for value in table.column(CURVE_COLUMN).to_pylist()}
    counts["curves"] = filter_table(dataset / CURVE_TABLE, out / CURVE_TABLE, CURVE_COLUMN, curves)

    for source in sorted(dataset.iterdir()):
        if not (out / source.name).exists():
            shutil.copy2(source, out / source.name)

    edges = 0
    with (
        topology.open(encoding="utf-8") as handle,
        (out / "topology.csv").open("w", encoding="utf-8", newline="\n") as writer,
    ):
        writer.write("src_block,dst_block,distance_m\n")
        next(handle)
        for line in handle:
            parts = line.strip().split(",")
            if len(parts) < 3:
                continue
            if int(parts[0]) in keep and int(parts[1]) in keep:
                writer.write(f"{parts[0]},{parts[1]},{parts[2]}\n")
                edges += 1
    counts["edges"] = edges
    return counts


def main() -> None:
    """Write the subset named on the command line.

    Returns
    -------
    None
        The subset dataset and its topology are written to the output directory.
    """
    import pyarrow.parquet as pq

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, type=Path, help="compiled dataset to subset")
    parser.add_argument("--topology", required=True, type=Path, help="full topology edge list")
    parser.add_argument("--blocks", required=True, type=int, help="number of blocks to keep")
    parser.add_argument("--out", required=True, type=Path, help="directory to write")
    args = parser.parse_args()

    adjacency = read_edges(args.topology)
    seed = choose_seed(adjacency)
    kept = neighbourhood(adjacency, seed, args.blocks)
    counts = write_subset(args.dataset, args.out, set(kept), args.topology)

    table = pq.read_table(args.out / FRAGMENT_TABLE, columns=["area_ha"])
    area = sum(table.column("area_ha").to_pylist())
    print(f"seed block {seed}")
    for name in sorted(counts):
        print(f"  {name} {counts[name]:,}")
    print(f"  area {area:,.1f} ha")
    print(f"subset written to {args.out}")


if __name__ == "__main__":
    main()
