#!/usr/bin/env python3
"""Build a block subset of a compiled WS4 dataset, for an exact-versus-heuristic comparison.

The exact lane solves the option-selection model on a small instance or subset, so a fair comparison
needs the heuristic and the exact lane to face the same dataset. This script copies a compiled
dataset and keeps the first ``--blocks`` blocks by identifier, filtering the fragment and block
tables and leaving the model tables untouched.

Command-line usage::

    python paper/subset_dataset.py --dataset path/to/ws4_official --blocks 1000 --out path/to/subset
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import pyarrow.parquet as pq

BLOCK_TABLE: str = "blocks.parquet"
FRAGMENT_TABLE: str = "fragments.parquet"
BLOCK_COLUMN: str = "block_id"


def subset(dataset: Path, out: Path, blocks: int) -> tuple[int, int]:
    """Write a subset of a compiled dataset.

    Parameters
    ----------
    dataset : Path
        The compiled dataset to subset.
    out : Path
        The directory to write. It must not exist.
    blocks : int
        The number of blocks to keep, taken as the smallest identifiers.

    Returns
    -------
    tuple of (int, int)
        The number of blocks kept and the number of fragments kept.

    Raises
    ------
    FileExistsError
        When ``out`` already exists.
    """
    if out.exists():
        raise FileExistsError(f"{out} already exists")
    out.mkdir(parents=True)

    block_table = pq.read_table(dataset / BLOCK_TABLE)
    identifiers = sorted(set(block_table.column(BLOCK_COLUMN).to_pylist()))[:blocks]
    keep = set(identifiers)

    for source in sorted(dataset.iterdir()):
        target = out / source.name
        if source.name in (BLOCK_TABLE, FRAGMENT_TABLE):
            table = pq.read_table(source)
            mask = [value in keep for value in table.column(BLOCK_COLUMN).to_pylist()]
            pq.write_table(table.filter(mask), target)
        else:
            shutil.copy2(source, target)

    kept_blocks = pq.read_metadata(out / BLOCK_TABLE).num_rows
    kept_fragments = pq.read_metadata(out / FRAGMENT_TABLE).num_rows
    return kept_blocks, kept_fragments


def main() -> None:
    """Write the subset dataset named on the command line.

    Returns
    -------
    None
        The subset is written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, type=Path, help="compiled dataset to subset")
    parser.add_argument("--blocks", required=True, type=int, help="number of blocks to keep")
    parser.add_argument("--out", required=True, type=Path, help="directory to write")
    args = parser.parse_args()

    kept_blocks, kept_fragments = subset(args.dataset, args.out, args.blocks)
    print(f"blocks {kept_blocks} fragments {kept_fragments} -> {args.out}")


if __name__ == "__main__":
    main()
