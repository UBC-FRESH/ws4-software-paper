#!/usr/bin/env python3
"""Build the E9d-hybrid portfolio of conventional schedules.

Each candidate is a target file derived from the pilot harvest reference, an optimizer run, a
clear-cut filter, and a fresh conventional replay. A candidate enters the portfolio only when the
replay meets every decadal target and its schedule differs from every schedule already kept.

Command-line usage::

    python experiments/scripts/build_portfolio.py --replay replay_c0_filtered \
        --ws4 /path/to/ws4 --runtime /path/to/runtime --dataset subset_1000 \
        --out experiments/portfolio
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

HARVEST_ACCOUNT: str = "product.HarvestedVolume.managed.Total.CC"
YEARS: int = 30
PERIOD_WIDTH: int = 10
BAND: float = 0.05
LEVELS: tuple[float, ...] = (0.6, 0.8, 1.0, 1.2)
SPATIAL: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("open", ()),
    (
        "spatial",
        (
            "--topology",
            "{topology}",
            "--max-opening-ha",
            "40",
            "--min-green-up-years",
            "10",
            "--constraint-strategy",
            "repair",
        ),
    ),
)
SEEDS: tuple[int, ...] = (42, 7)


def decadal_reference(replay: Path) -> float:
    """Return the harvest reference of the pilot.

    Parameters
    ----------
    replay : Path
        The no-action replay directory.

    Returns
    -------
    float
        The increase in managed standing volume over the first decade, in cubic metres.
    """
    values: dict[int, float] = {}
    with (replay / "account_values.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["account"] == "feature.Yield.managed.Total":
                values[int(row["offset"])] = float(row["value"])
    return float(round(values[PERIOD_WIDTH - 1] - values[0]))


def write_targets(path: Path, reference: float, level: float, label: str) -> None:
    """Write one even-flow target file.

    Parameters
    ----------
    path : Path
        The file to write.
    reference : float
        The decadal reference in cubic metres.
    level : float
        The factor applied to the reference.
    label : str
        The candidate label used in the note.

    Returns
    -------
    None
        The target file is written.
    """
    target = reference * level
    rows: list[dict[str, object]] = []
    for period in range(1, YEARS // PERIOD_WIDTH + 1):
        rows.append(
            {
                "account": HARVEST_ACCOUNT,
                "period": period,
                "year": period * PERIOD_WIDTH,
                "period_width": PERIOD_WIDTH,
                "flow": "",
                "minimum": round(target * (1.0 - BAND), 1),
                "maximum": round(target * (1.0 + BAND), 1),
                "min_weight": 1.0,
                "max_weight": 1.0,
                "shape": "linear",
                "normalization": "none",
                "priority": 1,
                "active": True,
                "notes": f"{label}: band within 5 percent of {level} times the reference.",
                "index": period - 1,
            }
        )
    body = "targets:\n"
    body += "\n".join(
        "- " + "\n  ".join(f"{key}: {json.dumps(value)}" for key, value in row.items())
        for row in rows
    )
    path.write_text(body + "\n", encoding="utf-8")


def filter_clearcut(source: Path, target: Path) -> int:
    """Write the clear-cut rows of an optimizer schedule.

    Parameters
    ----------
    source : Path
        The optimizer schedule.
    target : Path
        The schedule to write.

    Returns
    -------
    int
        The number of rows written.
    """
    with source.open(encoding="utf-8", newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row["treatment"] == "CC"]
    with target.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["block_id", "treatment", "offset"])
        for row in rows:
            writer.writerow([row["block_id"], "CC", row["offset"]])
    return len(rows)


def replay_harvest(replay: Path) -> list[float]:
    """Return the decadal harvest of a conventional replay.

    Parameters
    ----------
    replay : Path
        The replay directory.

    Returns
    -------
    list of float
        The harvested volume of each decade.
    """
    totals = [0.0] * (YEARS // PERIOD_WIDTH)
    with (replay / "product_values.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["account"] != HARVEST_ACCOUNT:
                continue
            index = int(row["offset"]) // PERIOD_WIDTH
            if 0 <= index < len(totals):
                totals[index] += float(row["value"])
    return totals


def main() -> None:
    """Build the portfolio and write its manifest.

    Returns
    -------
    None
        The manifest is written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", required=True, type=Path, help="no-action replay directory")
    parser.add_argument("--ws4", required=True, type=Path, help="ws4 executable")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, type=str, help="dataset directory name")
    parser.add_argument("--out", required=True, type=Path, help="portfolio directory")
    parser.add_argument("--iterations", type=int, default=20000, help="optimizer iterations")
    parser.add_argument("--time-limit", default="00:05:00", help="optimizer time limit")
    parser.add_argument("--threads", type=int, default=4, help="optimizer threads")
    parser.add_argument(
        "--tag",
        default="",
        help="suffix for the runtime optimizer and replay directories, so a regeneration never "
        "overwrites an archived portfolio",
    )
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    targets_dir = args.out / "targets"
    targets_dir.mkdir(exist_ok=True)
    reference = decadal_reference(args.replay)
    dataset = args.runtime / args.dataset
    topology = args.runtime / args.dataset / "topology.csv"

    manifest: list[dict[str, object]] = []
    seen: set[str] = set()
    for level in LEVELS:
        for spatial_name, spatial_flags in SPATIAL:
            for seed in SEEDS:
                candidate = f"L{round(level * 100):03d}-{spatial_name}-s{seed}"
                targets = targets_dir / f"targets_{candidate}.yaml"
                write_targets(targets, reference, level, candidate)
                optimizer_out = args.runtime / f"portfolio_opt_{candidate}{args.tag}"
                if optimizer_out.exists():
                    shutil.rmtree(optimizer_out)
                command = [
                    str(args.ws4),
                    "optimize",
                    "--dataset",
                    str(dataset),
                    "--targets",
                    str(targets),
                    "--years",
                    str(YEARS),
                    "--engine",
                    "state-sa",
                    "--seed",
                    str(seed),
                    "--iterations",
                    str(args.iterations),
                    "--time-limit",
                    args.time_limit,
                    "--threads",
                    str(args.threads),
                    "--out",
                    str(optimizer_out),
                ]
                command.extend(flag.replace("{topology}", str(topology)) for flag in spatial_flags)
                subprocess.run(command, capture_output=True, text=True, check=False)

                schedule = args.out / f"sched_{candidate}.csv"
                rows = filter_clearcut(optimizer_out / "schedule.csv", schedule)
                digest = hashlib.sha256(schedule.read_bytes()).hexdigest()
                replay_dir = args.runtime / f"portfolio_replay_{candidate}{args.tag}"
                if replay_dir.exists():
                    shutil.rmtree(replay_dir)
                subprocess.run(
                    [
                        str(args.ws4),
                        "simulate",
                        "--dataset",
                        str(dataset),
                        "--schedule",
                        str(schedule),
                        "--years",
                        str(YEARS),
                        "--out",
                        str(replay_dir),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                harvest = replay_harvest(replay_dir)
                band = reference * level
                feasible = all(
                    band * (1.0 - BAND) <= value <= band * (1.0 + BAND) for value in harvest
                )
                distinct = digest not in seen
                seen.add(digest)
                manifest.append(
                    {
                        "candidate": candidate,
                        "level": level,
                        "spatial": spatial_name,
                        "seed": seed,
                        "clear_cut_rows": rows,
                        "decade1_m3": round(harvest[0], 1),
                        "decade2_m3": round(harvest[1], 1),
                        "decade3_m3": round(harvest[2], 1),
                        "band_m3": round(band, 1),
                        "feasible": feasible,
                        "distinct": distinct,
                        "accepted": feasible and distinct,
                        "schedule": schedule.name,
                        "schedule_sha256": digest,
                        "replay": replay_dir.name,
                    }
                )
                print(
                    f"{candidate:<22} rows={rows:>4} feasible={feasible} distinct={distinct} "
                    f"decades={[round(value) for value in harvest]}",
                    flush=True,
                )

    with (args.out / "portfolio.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(manifest[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(manifest)
    accepted = [row for row in manifest if row["accepted"]]
    print(f"candidates {len(manifest)} | accepted {len(accepted)} -> {args.out / 'portfolio.csv'}")


if __name__ == "__main__":
    main()
