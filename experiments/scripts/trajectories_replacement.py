#!/usr/bin/env python3
"""Write annual trajectories and per-offset summaries for the replacement runs.

Reads the per-offset engine values of every recorded screening, hold-out, no-action
control, and fire-off run, and writes a long table of raw trajectories and a summary
table with the mean, standard deviation, minimum, and maximum across tapes.

Command-line usage::

    python experiments/scripts/trajectories_replacement.py \
        --prefix tsa23 --runtime /path/to/runtime \
        --account record=path/to/record.csv ... --out-dir paper/results/...
"""

from __future__ import annotations

import argparse
import csv
import statistics
from collections import defaultdict
from pathlib import Path

ACCOUNTS: tuple[str, ...] = (
    "state.biomass_t",
    "state.fuel_t",
    "state.snag_t",
    "bridge.volume_m3",
    "product.HarvestedVolume.managed.Total.CC",
    "fire.burned_area_ha_annual_unique",
    "fire.burned_area_ha_cumulative_annual",
)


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


def write_rows(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    """Write rows to CSV with LF endings.

    Parameters
    ----------
    path : Path
        The destination file.
    fieldnames : list of str
        The columns in order.
    rows : list of dict of str to object
        The rows to write.

    Returns
    -------
    None
        The file is written.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def records_from(spec: str) -> tuple[str, Path]:
    """Parse a phase=path record specification.

    Parameters
    ----------
    spec : str
        One ``phase=path`` argument.

    Returns
    -------
    tuple of (str, Path)
        The phase label and record path.
    """
    phase, separator, path_text = spec.partition("=")
    if not separator or not phase or not path_text:
        raise argparse.ArgumentTypeError(f"expected phase=path, got {spec!r}")
    return phase, Path(path_text)


def main() -> None:
    """Extract raw and summary trajectories for every requested phase.

    Returns
    -------
    None
        Both trajectory tables are written to the output directory.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", required=True, help="instance prefix, e.g. tsa23")
    parser.add_argument("--runtime", required=True, type=Path, help="runtime directory")
    parser.add_argument(
        "--record",
        action="append",
        required=True,
        metavar="PHASE=PATH",
        help="phase label and run record CSV; repeat for each phase",
    )
    parser.add_argument("--out-dir", required=True, type=Path, help="output directory")
    args = parser.parse_args()

    phases = [records_from(value) for value in args.record]
    raw: list[dict[str, object]] = []
    for phase, path in phases:
        for record in read_rows(path):
            if record.get("status") != "ok":
                continue
            run_dir = args.runtime / record["output"]
            for row in read_rows(run_dir / "process_evaluation_values.csv"):
                if row["account"] not in ACCOUNTS:
                    continue
                raw.append(
                    {
                        "phase": phase,
                        "run_id": record["run_id"],
                        "candidate": record["arm"],
                        "tape": int(record["seed"]),
                        "offset": int(row["offset"]),
                        "account": row["account"],
                        "value": float(row["value"]),
                    }
                )

    raw_fields = ["phase", "run_id", "candidate", "tape", "offset", "account", "value"]
    write_rows(args.out_dir / f"trajectories_{args.prefix}.csv", raw_fields, raw)

    grouped: dict[tuple[str, str, int, str], list[float]] = defaultdict(list)
    for row in raw:
        key = (str(row["phase"]), str(row["candidate"]), int(row["offset"]), str(row["account"]))
        grouped[key].append(float(row["value"]))

    summary: list[dict[str, object]] = []
    for (phase, candidate, offset, account), values in sorted(grouped.items()):
        summary.append(
            {
                "phase": phase,
                "candidate": candidate,
                "offset": offset,
                "account": account,
                "tapes": len(values),
                "mean": round(float(statistics.fmean(values)), 6),
                "sd": round(
                    float(statistics.stdev(values)) if len(values) > 1 else 0.0,
                    6,
                ),
                "min": round(min(values), 6),
                "max": round(max(values), 6),
            }
        )
    write_rows(
        args.out_dir / f"trajectory_summary_{args.prefix}.csv",
        ["phase", "candidate", "offset", "account", "tapes", "mean", "sd", "min", "max"],
        summary,
    )
    print(
        f"{args.prefix}: {len(raw)} raw rows, {len(summary)} summary rows "
        f"from {len(phases)} phases -> {args.out_dir}"
    )


if __name__ == "__main__":
    main()
