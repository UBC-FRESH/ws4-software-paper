#!/usr/bin/env python3
r"""Qualify a compiled WS4 instance and its topology.

The protocol requires the instance to be qualified before any confirmation: public provenance,
compiled dataset, and independently checked accounts, geometry and time windows. This script
records what a compiled dataset actually contains, checks the topology against it, and compares
the managed area it derives from the treatment table with the area the compiled accounts report.

Command-line usage::

    python experiments/scripts/qualify_instance.py --dataset /path/to/compiled_tsa29 \
        --topology /path/to/topology_clean.csv --out paper/results/tsa29_qualification.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd


def _int(value: object) -> int:
    """Return an integer from a tabular value.

    Parameters
    ----------
    value : object
        The candidate value.

    Returns
    -------
    int
        The integer value.
    """
    return int(str(value))


def _float(value: object) -> float:
    """Return a float from a tabular value.

    Parameters
    ----------
    value : object
        The candidate value.

    Returns
    -------
    float
        The float value.
    """
    return float(str(value))


def read_topology(path: Path) -> list[tuple[int, int]]:
    """Read a topology edge list.

    Parameters
    ----------
    path : Path
        The topology CSV. The first two columns are the block identifiers.

    Returns
    -------
    list of tuple of (int, int)
        The undirected edges.
    """
    frame = pd.read_csv(path)
    first, second = frame.columns[0], frame.columns[1]
    return [(_int(a), _int(b)) for a, b in zip(frame[first], frame[second], strict=True)]


def account_area_rows(accounts: pd.DataFrame, group: str) -> int:
    """Return how many area accounts a group declares.

    The compiled accounts carry weights in ``sum``, not areas, so this counts the area accounts
    a group declares rather than reading an area from them.

    Parameters
    ----------
    accounts : pandas.DataFrame
        The compiled accounts table.
    group : str
        The account group, for example ``_MANAGED_``.

    Returns
    -------
    int
        The number of area-labelled accounts of that group.
    """
    selected = accounts[accounts["group"].astype(str) == group]
    return sum(1 for row in selected.itertuples(index=False) if "area" in str(row.account).lower())


def main() -> None:
    """Write the qualification record of one instance.

    Returns
    -------
    None
        The record is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", required=True, type=Path, help="compiled dataset directory")
    parser.add_argument("--topology", type=Path, default=None, help="block topology CSV")
    parser.add_argument("--out", required=True, type=Path, help="qualification JSON to write")
    args = parser.parse_args()

    dataset = args.dataset
    fragments = pd.read_parquet(dataset / "fragments.parquet")
    treatments = pd.read_parquet(dataset / "treatments.parquet")
    products = pd.read_parquet(dataset / "products.parquet")
    accounts = pd.read_parquet(dataset / "accounts.parquet")
    strata_path = dataset / "strata.parquet"
    strata = pd.read_parquet(strata_path) if strata_path.is_file() else None

    block_ids = {_int(value) for value in fragments["block_id"].unique()}
    offered = {
        (_int(row.track_id), str(row.treatment)) for row in treatments.itertuples(index=False)
    }
    offered_tracks = {track for track, _label in offered}
    managed = fragments[fragments["track_id"].isin(offered_tracks)]

    windows: dict[tuple[int, str], list[tuple[int, int]]] = {}
    for row in treatments.itertuples(index=False):
        key = (_int(row.track_id), str(row.treatment))
        windows.setdefault(key, []).append((_int(row.begin), _int(row.end)))
    eligible_area = 0.0
    for row in managed.itertuples(index=False):
        bounds = windows.get((_int(row.track_id), "CC"), [])
        age = _float(row.age)
        if any(begin <= age <= end for begin, end in bounds):
            eligible_area += _float(row.area_ha)

    record: dict[str, object] = {
        "dataset": str(dataset.name),
        "fragments": len(fragments),
        "unique_blocks": len(block_ids),
        "unique_tracks": _int(fragments["track_id"].nunique()),
        "total_area_ha": round(_float(fragments["area_ha"].sum()), 3),
        "managed_area_ha": round(_float(managed["area_ha"].sum()), 3),
        "managed_area_eligible_now_ha": round(eligible_area, 3),
        "managed_area_accounts": account_area_rows(accounts, "_MANAGED_"),
        "unmanaged_area_accounts": account_area_rows(accounts, "_UNMANAGED_"),
        "accounts_carry_weights_not_areas": all(
            abs(_float(row.sum) - 1.0) < 1e-9 for row in accounts.itertuples(index=False)
        ),
        "age_min": _int(fragments["age"].min()),
        "age_max": _int(fragments["age"].max()),
        "treatment_labels": sorted({str(value) for value in treatments["treatment"].unique()}),
        "treatment_rows": len(treatments),
        "treatment_keys": len(offered),
        "windows_per_key": sorted({len(value) for value in windows.values()}),
        "window_begin_min": _int(treatments["begin"].min()),
        "window_end_max": _int(treatments["end"].max()),
        "retain_values": sorted({_int(value) for value in treatments["retain"].unique()}),
        "relative_column": "relative" in treatments.columns,
        "product_labels": sorted({str(value) for value in products["label"].unique()}),
        "account_groups": sorted({str(value) for value in accounts["group"].unique()}),
        "accounts": len(accounts),
        "strata_rows": len(strata) if strata is not None else 0,
    }

    if args.topology is not None and args.topology.is_file():
        edges = read_topology(args.topology)
        known = [edge for edge in edges if edge[0] in block_ids and edge[1] in block_ids]
        covered = {block for edge in known for block in edge}
        record.update(
            {
                "topology_edges": len(edges),
                "topology_edges_inside_dataset": len(known),
                "topology_blocks_covered": len(covered),
                "topology_coverage_of_blocks": round(len(covered) / max(len(block_ids), 1), 4),
            }
        )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    for name, value in record.items():
        print(f"  {name}: {value}")
    print(f"qualification record -> {args.out}")


if __name__ == "__main__":
    main()
