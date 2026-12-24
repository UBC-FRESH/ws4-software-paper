#!/usr/bin/env python3
"""Regenerate one 16-slot replacement portfolio with non-overwriting outputs.

Runs the original four harvest levels, two spatial regimes and two optimizer seeds against
the derived decadal reference, filters clear-cut rows, replays conventionally with the
default block policy, and writes a manifest retaining every slot including inadmissible or
duplicate candidates.

Command-line usage::

    python experiments/scripts/build_replacement_portfolios.py \
        --runtime /path/to/runtime --dataset subset_1000 \
        --replay /path/to/runtime/base_empty \
        --ws4 /path/to/ws4 --out experiments/portfolio_replacement_tsa23
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_portfolio as bp


def run_job(
    runtime: Path,
    dataset: str,
    replay: Path,
    out: Path,
    ws4: Path,
    tag: str,
    env: dict[str, str],
    reference: float,
    slot: tuple[float, str, tuple[str, ...], int],
) -> dict[str, object]:
    """Run one candidate slot and return its manifest values.

    Parameters
    ----------
    runtime : Path
        Runtime directory.
    dataset : str
        Compiled dataset directory name.
    replay : Path
        No-action replay directory used for the reference.
    out : Path
        Portfolio output directory.
    ws4 : Path
        WS4 executable.
    tag : str
        Runtime suffix preserving archived outputs.
    env : dict of str to str
        Environment passed to the WS4 subprocess.
    reference : float
        Derived decadal reference in cubic metres.
    slot : tuple
        Harvest level, spatial name, spatial flags, and optimizer seed.

    Returns
    -------
    dict of str to object
        The candidate schedule, digest, and replay harvest values.
    """
    level, spatial_name, spatial_flags, seed = slot
    candidate = f"L{round(level * 100):03d}-{spatial_name}-s{seed}"
    target = out / "targets" / f"targets_{candidate}.yaml"
    bp.write_targets(target, reference, level, candidate)
    optimizer_out = runtime / f"portfolio_opt_{candidate}{tag}"
    if optimizer_out.exists():
        shutil.rmtree(optimizer_out)
    command = [
        str(ws4),
        "optimize",
        "--dataset",
        str(runtime / dataset),
        "--targets",
        str(target),
        "--years",
        str(bp.YEARS),
        "--engine",
        "state-sa",
        "--seed",
        str(seed),
        "--iterations",
        "20000",
        "--time-limit",
        "00:05:00",
        "--threads",
        "4",
        "--out",
        str(optimizer_out),
    ]
    topology = runtime / dataset / "topology.csv"
    command.extend(flag.replace("{topology}", str(topology)) for flag in spatial_flags)
    started = time.perf_counter()
    log_dir = out / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    completed = subprocess.run(command, capture_output=True, text=True, check=False, env=env)
    (log_dir / f"{candidate}.opt.log").write_text(
        completed.stdout + completed.stderr, encoding="utf-8"
    )
    if completed.returncode != 0:
        raise RuntimeError(f"{candidate} optimizer failed: {completed.stderr[-500:]}")
    schedule = out / f"sched_{candidate}.csv"
    rows = bp.filter_clearcut(optimizer_out / "schedule.csv", schedule)
    digest = hashlib.sha256(schedule.read_bytes()).hexdigest()
    replay_dir = runtime / f"portfolio_replay_{candidate}{tag}"
    if replay_dir.exists():
        shutil.rmtree(replay_dir)
    replay_command = [
        str(ws4),
        "simulate",
        "--dataset",
        str(runtime / dataset),
        "--schedule",
        str(schedule),
        "--years",
        str(bp.YEARS),
        "--out",
        str(replay_dir),
    ]
    replay_completed = subprocess.run(
        replay_command, capture_output=True, text=True, check=False, env=env
    )
    (log_dir / f"{candidate}.replay.log").write_text(
        replay_completed.stdout + replay_completed.stderr, encoding="utf-8"
    )
    if replay_completed.returncode != 0:
        raise RuntimeError(f"{candidate} replay failed: {replay_completed.stderr[-500:]}")
    harvest = bp.replay_harvest(replay_dir)
    elapsed = time.perf_counter() - started
    print(
        f"{candidate:<20} rows={rows:>4} decades={[round(value, 1) for value in harvest]} "
        f"elapsed={elapsed:.1f}s",
        flush=True,
    )
    return {
        "candidate": candidate,
        "level": level,
        "spatial": spatial_name,
        "seed": seed,
        "rows": rows,
        "digest": digest,
        "harvest": harvest,
        "schedule": schedule.name,
        "replay": replay_dir.name,
    }


def main() -> None:
    """Generate all 16 slots, replay them, and write the portfolio manifest.

    Returns
    -------
    None
        Files are written to the portfolio output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument("--dataset", required=True, help="compiled dataset directory name")
    parser.add_argument("--replay", required=True, type=Path, help="no-action replay directory")
    parser.add_argument("--ws4", required=True, type=Path, help="ws4 executable")
    parser.add_argument("--out", required=True, type=Path, help="portfolio output directory")
    parser.add_argument("--tag", default="_repl", help="suffix for optimizer and replay outputs")
    parser.add_argument("--workers", type=int, default=4, help="parallel candidate slots")
    args = parser.parse_args()

    env = dict(os.environ)
    reference = bp.decadal_reference(args.replay)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "targets").mkdir(exist_ok=True)
    print(f"reference {reference:,.1f} m3", flush=True)

    slots: list[tuple[float, str, tuple[str, ...], int]] = [
        (level, spatial_name, spatial_flags, seed)
        for level in bp.LEVELS
        for spatial_name, spatial_flags in bp.SPATIAL
        for seed in bp.SEEDS
    ]
    results: dict[str, dict[str, object]] = {}
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {
            pool.submit(
                run_job,
                args.runtime,
                args.dataset,
                args.replay,
                args.out,
                args.ws4,
                args.tag,
                env,
                reference,
                slot,
            ): slot
            for slot in slots
        }
        for future in as_completed(futures):
            result = future.result()
            results[str(result["candidate"])] = result

    manifest: list[dict[str, object]] = []
    seen: set[str] = set()
    for level, spatial_name, _spatial_flags, seed in slots:
        candidate = f"L{round(level * 100):03d}-{spatial_name}-s{seed}"
        result = results[candidate]
        harvest = result["harvest"]
        assert isinstance(harvest, list)
        band = reference * level
        feasible = all(
            band * (1.0 - bp.BAND) <= float(value) <= band * (1.0 + bp.BAND) for value in harvest
        )
        digest = str(result["digest"])
        distinct = digest not in seen
        seen.add(digest)
        manifest.append(
            {
                "candidate": candidate,
                "level": level,
                "spatial": spatial_name,
                "seed": seed,
                "clear_cut_rows": result["rows"],
                "decade1_m3": round(float(harvest[0]), 1),
                "decade2_m3": round(float(harvest[1]), 1),
                "decade3_m3": round(float(harvest[2]), 1),
                "band_m3": round(band, 1),
                "feasible": feasible,
                "distinct": distinct,
                "accepted": feasible and distinct,
                "schedule": result["schedule"],
                "schedule_sha256": digest,
                "replay": result["replay"],
            }
        )
    with (args.out / "portfolio.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(manifest[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(manifest)
    accepted = sum(1 for row in manifest if row["accepted"])
    print(f"candidates {len(manifest)} accepted {accepted} -> {args.out / 'portfolio.csv'}")


if __name__ == "__main__":
    main()
