#!/usr/bin/env python3
"""Write the training and held-out run plans of the E9d-hybrid experiment.

The plans are written from the portfolio manifest and the frozen tape sets in
``experiments/configs/e9d_hybrid.yaml``. The portfolio schedules are copied into the runtime
directory so that a plan carries a runtime-relative path and no machine-specific path.

Command-line usage::

    python experiments/scripts/build_decision_matrix.py \
        --portfolio experiments/portfolio/portfolio.csv --runtime /path/to/runtime \
        --phase train --out experiments/run_matrix_e9d_train.csv
"""

from __future__ import annotations

import argparse
import csv
import shutil
from pathlib import Path

TRAIN_SEEDS: tuple[int, ...] = tuple(range(301, 321))
HELD_OUT_SEEDS: tuple[int, ...] = tuple(range(401, 431))
YEARS: int = 10
DATASET: str = "subset_1000"


def read_manifest(path: Path) -> list[dict[str, str]]:
    """Read the portfolio manifest.

    Parameters
    ----------
    path : Path
        The manifest CSV.

    Returns
    -------
    list of dict of str to str
        The manifest rows.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    """Write one decision plan.

    Returns
    -------
    None
        The plan is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", required=True, type=Path, help="portfolio manifest CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--phase", required=True, choices=("train", "heldout"), help="tape set")
    parser.add_argument("--out", required=True, type=Path, help="plan CSV to write")
    parser.add_argument(
        "--schedules",
        default="",
        help="comma-separated candidates to include; empty means every accepted candidate",
    )
    parser.add_argument(
        "--runtime-subdir",
        default="portfolio",
        help="runtime directory the schedules are copied into, so a new portfolio never "
        "overwrites an archived one",
    )
    parser.add_argument(
        "--seeds",
        default="",
        help="comma-separated tape seeds; empty uses the frozen set of the phase",
    )
    parser.add_argument(
        "--tag",
        default="",
        help="suffix for run identifiers and output directories, so a new plan never overwrites "
        "an archived run",
    )
    parser.add_argument(
        "--dataset",
        default=DATASET,
        help="compiled dataset directory name inside the runtime",
    )
    args = parser.parse_args()

    manifest = read_manifest(args.portfolio)
    accepted = [row for row in manifest if row["accepted"] == "True"]
    if args.schedules:
        wanted = {name.strip() for name in args.schedules.split(",") if name.strip()}
        accepted = [row for row in accepted if row["candidate"] in wanted]
    if not accepted:
        raise SystemExit("no accepted portfolio schedules for this plan")

    seeds = TRAIN_SEEDS if args.phase == "train" else HELD_OUT_SEEDS
    if args.seeds:
        seeds = tuple(int(value) for value in args.seeds.split(",") if value.strip())
    runtime_portfolio = args.runtime / args.runtime_subdir
    runtime_portfolio.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, str]] = []
    for row in accepted:
        candidate = row["candidate"]
        source = args.portfolio.parent / row["schedule"]
        target = runtime_portfolio / source.name
        shutil.copy2(source, target)
        for seed in seeds:
            rows.append(
                {
                    "run_id": f"{candidate}-{args.phase}-seed{seed}{args.tag}",
                    "lane": "fire",
                    "arm": candidate,
                    "seed": str(seed),
                    "years": str(YEARS),
                    "dataset": args.dataset,
                    "schedule": f"{args.runtime_subdir}/{source.name}",
                    "topology": f"{args.dataset}/topology.csv",
                    "output": f"e9d_{args.phase}_{candidate}_{seed}{args.tag}",
                    "extra": "",
                }
            )

    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(accepted)} schedules x {len(seeds)} tapes = {len(rows)} runs -> {args.out}")


if __name__ == "__main__":
    main()
