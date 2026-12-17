#!/usr/bin/env python3
"""Verify that a common seed gives common random draws across different schedules.

The random tape is keyed by process, spatial unit, year and draw index, so the same seed should
give the same draws whatever schedule is evaluated. That is what makes a paired comparison
meaningful. This script checks it on real runs instead of assuming it: for a seed, it compares
the ignition events of two schedules, and the severity of every fragment both schedules burned in
the same year.

Realized fire events may still differ between the schedules, because the edge-crossing
probability depends on the realized fuel of the target fragment, which a schedule changes. That
difference is the point of the comparison, not a defect.

Command-line usage::

    python experiments/scripts/verify_crn.py \
        --record experiments/run_matrix_e9d_train_recorded.csv --runtime /path/to/runtime \
        --seed 301 --out paper/results/e9d_crn_check.csv
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from _values import as_float, as_int, as_int_list


def load_events(run_dir: Path) -> list[dict[str, object]]:
    """Read the event log of one run.

    Parameters
    ----------
    run_dir : Path
        The run directory.

    Returns
    -------
    list of dict of str to object
        The events.
    """
    payload = json.loads((run_dir / "process_events.json").read_text())
    events: list[dict[str, object]] = payload["events"]
    return events


def ignition_signature(events: list[dict[str, object]]) -> list[tuple[int, tuple[int, ...]]]:
    """Return the ignition events of a log as comparable tuples.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.

    Returns
    -------
    list of tuple of (int, tuple of int)
        The year and the fragments of each ignition, sorted.
    """
    signature = [
        (as_int(event["year"], "year"), tuple(sorted(as_int_list(event.get("fragment_ids")))))
        for event in events
        if event.get("event_type") == "fire_ignition"
    ]
    return sorted(signature)


def burned_severity(events: list[dict[str, object]]) -> dict[tuple[int, int], float]:
    """Return the severity of every burned fragment-year of a log.

    Parameters
    ----------
    events : list of dict of str to object
        The event log.

    Returns
    -------
    dict of tuple of (int, int) to float
        The severity value of each burned fragment-year.
    """
    burned: dict[tuple[int, int], float] = {}
    for event in events:
        if event.get("event_type") != "fire":
            continue
        severity = event.get("severity_value")
        for fragment in as_int_list(event.get("fragment_ids")):
            key = (as_int(event["year"], "year"), fragment)
            burned[key] = as_float(severity, "severity_value") if severity is not None else 0.0
    return burned


def main() -> None:
    """Compare the draws of two schedules at one seed.

    Returns
    -------
    None
        The comparison is written to the output path.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", required=True, type=Path, help="run record CSV")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument(
        "--seeds",
        required=True,
        help="comma-separated tape seeds to compare, for example 301,302,303",
    )
    parser.add_argument("--out", required=True, type=Path, help="CSV to write")
    args = parser.parse_args()

    seeds = [int(value) for value in args.seeds.split(",") if value.strip()]
    with args.record.open(encoding="utf-8", newline="") as handle:
        all_rows = list(csv.DictReader(handle))

    comparisons: list[dict[str, object]] = []
    for seed in seeds:
        rows = [row for row in all_rows if int(row["seed"]) == seed]
        if len(rows) < 2:
            print(f"seed {seed}: fewer than two schedules, skipped")
            continue
        reference = rows[0]
        reference_events = load_events(args.runtime / reference["output"])
        reference_ignitions = ignition_signature(reference_events)
        reference_burned = burned_severity(reference_events)
        for row in rows[1:]:
            events = load_events(args.runtime / row["output"])
            ignitions = ignition_signature(events)
            burned = burned_severity(events)
            shared = sorted(set(burned) & set(reference_burned))
            severity_equal = [abs(burned[key] - reference_burned[key]) <= 1e-9 for key in shared]
            reference_set = set(reference_ignitions)
            compared_set = set(ignitions)
            comparisons.append(
                {
                    "seed": seed,
                    "reference": reference["arm"],
                    "compared": row["arm"],
                    "ignitions_reference": len(reference_ignitions),
                    "ignitions_compared": len(ignitions),
                    "ignitions_shared": len(reference_set & compared_set),
                    "ignitions_only_reference": len(reference_set - compared_set),
                    "ignitions_only_compared": len(compared_set - reference_set),
                    "ignitions_identical": ignitions == reference_ignitions,
                    "burned_reference": len(reference_burned),
                    "burned_compared": len(burned),
                    "burned_shared": len(shared),
                    "severity_identical_on_shared": all(severity_equal) if shared else True,
                    "severity_max_difference": (
                        max(abs(burned[key] - reference_burned[key]) for key in shared)
                        if shared
                        else 0.0
                    ),
                }
            )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(comparisons[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(comparisons)

    severity_ok = all(bool(row["severity_identical_on_shared"]) for row in comparisons)
    ignitions_ok = all(bool(row["ignitions_identical"]) for row in comparisons)
    only_one = sum(
        as_int(row["ignitions_only_reference"], "ignitions_only_reference")
        + as_int(row["ignitions_only_compared"], "ignitions_only_compared")
        for row in comparisons
    )
    shared_ignitions = sum(
        as_int(row["ignitions_shared"], "ignitions_shared") for row in comparisons
    )
    print(f"seeds {seeds} | comparisons {len(comparisons)} -> {args.out}")
    print(f"severity identical on every shared burn: {severity_ok}")
    print(f"ignition sets identical in every pair: {ignitions_ok}")
    print(f"shared ignitions {shared_ignitions} | ignitions drawn by only one schedule {only_one}")
    print(
        f"common random draws verified: {severity_ok}; "
        f"ignition opportunity differs by schedule: {not ignitions_ok}"
    )
    for row in comparisons[:4]:
        print(
            f"  {row['compared']:<22} ignitions {row['ignitions_compared']:>4} "
            f"burned {row['burned_compared']:>5} shared {row['burned_shared']:>5} "
            f"max severity difference {row['severity_max_difference']:.2e}"
        )


if __name__ == "__main__":
    main()
