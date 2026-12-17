#!/usr/bin/env python3
r"""Build a deterministic nested block subset of a compiled dataset and its topology.

The protocol asks for nested connected subgraphs with an induced graph, so a subset keeps the
blocks of a breadth-first neighbourhood of the block topology and drops every edge that leaves
it. The neighbourhood starts at the smallest block identifier the topology names, and ties are
broken by identifier, so the same inputs always give the same subset.

Command-line usage::

    python experiments/scripts/build_nested_subset.py --dataset /path/to/compiled_tsa29 \
        --topology /path/to/topology_clean.csv --blocks 1000 --out /path/to/tsa29_subset_1000
"""

from __future__ import annotations

import argparse
import shutil
from collections import deque
from pathlib import Path

import pandas as pd


def read_edges(topology: Path) -> list[tuple[int, int]]:
    """Read the block identifiers of a topology edge list.

    Parameters
    ----------
    topology : Path
        The topology CSV; the first two columns are the block identifiers.

    Returns
    -------
    list of tuple of (int, int)
        The undirected edges.
    """
    frame = pd.read_csv(topology)
    first, second = frame.columns[0], frame.columns[1]
    return [(int(str(a)), int(str(b))) for a, b in zip(frame[first], frame[second], strict=True)]


def neighbourhood(edges: list[tuple[int, int]], blocks: int, known: set[int]) -> list[int]:
    """Return the first blocks of a breadth-first neighbourhood.

    Parameters
    ----------
    edges : list of tuple of (int, int)
        The undirected edges.
    blocks : int
        The number of blocks to keep.
    known : set of int
        The block identifiers the dataset contains.

    Returns
    -------
    list of int
        The kept block identifiers, in breadth-first order.
    """
    adjacency: dict[int, set[int]] = {}
    for source, target in edges:
        if source in known and target in known:
            adjacency.setdefault(source, set()).add(target)
            adjacency.setdefault(target, set()).add(source)
    if not adjacency:
        return []
    # The topology's components are small, so a single seed cannot fill a subset of this size.
    # Seeds are taken in ascending identifier order and each neighbourhood is grown breadth
    # first, which keeps the subset deterministic and connected inside every component.
    seen: set[int] = set()
    order: list[int] = []
    for seed in sorted(adjacency):
        if len(order) >= blocks:
            break
        if seed in seen:
            continue
        seen.add(seed)
        order.append(seed)
        queue: deque[int] = deque([seed])
        while queue and len(order) < blocks:
            current = queue.popleft()
            for neighbour in sorted(adjacency.get(current, ())):
                if neighbour in seen:
                    continue
                seen.add(neighbour)
                order.append(neighbour)
                queue.append(neighbour)
                if len(order) >= blocks:
                    break
    return order


def main() -> None:
    """Write the nested subset.

    Returns
    -------
    None
        The subset directory is written.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, type=Path, help="compiled dataset directory")
    parser.add_argument("--topology", required=True, type=Path, help="block topology CSV")
    parser.add_argument("--blocks", type=int, default=1000, help="blocks to keep")
    parser.add_argument("--out", required=True, type=Path, help="subset directory to write")
    args = parser.parse_args()

    if args.out.exists():
        raise SystemExit(f"{args.out} already exists")
    fragments = pd.read_parquet(args.dataset / "fragments.parquet")
    known = {int(str(value)) for value in fragments["block_id"].unique()}
    edges = read_edges(args.topology)
    kept = neighbourhood(edges, args.blocks, known)
    if not kept:
        raise SystemExit("the topology names no block the dataset contains")
    kept_set = set(kept)

    args.out.mkdir(parents=True)
    for table in sorted(args.dataset.glob("*.parquet")):
        if table.name in {"fragments.parquet", "blocks.parquet"}:
            frame = pd.read_parquet(table)
            frame = frame[frame["block_id"].isin(kept_set)]
            frame.to_parquet(args.out / table.name, index=False)
        else:
            shutil.copy2(table, args.out / table.name)
    for other in ("manifest.json",):
        source = args.dataset / other
        if source.is_file():
            shutil.copy2(source, args.out / other)

    topology = pd.read_csv(args.topology)
    first, second = topology.columns[0], topology.columns[1]
    induced = topology[
        topology[first].astype(str).isin({str(value) for value in kept_set})
        & topology[second].astype(str).isin({str(value) for value in kept_set})
    ]
    induced.to_csv(args.out / "topology.csv", index=False)

    written = pd.read_parquet(args.out / "fragments.parquet")
    print(f"kept {len(kept)} blocks, {len(written)} fragments -> {args.out}")
    print(f"induced edges {len(induced)} of {len(topology)}")


if __name__ == "__main__":
    main()
