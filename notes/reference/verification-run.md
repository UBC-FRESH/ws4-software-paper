# Verification run

Status: record of one run
Date: 2026-12-14
Related: `notes/reference/claim-basis.md`, `notes/section-plan.md` (Illustrative examples)

This run is the source of the paper's illustrative example. It was made from a clean environment
against the published release, and it reproduces the values that the release documents for the same
landscape.

## Environment

- Interpreter: Python 3.12.3, in a fresh virtual environment.
- Package: `ws4==0.2.0`, installed from PyPI with `pip install "ws4==0.2.0"`.
- Inputs: `examples/synthetic/recipe.xml` and `examples/synthetic/fragments.csv`, fetched from the
  `v0.2.0` tag.
- Host: Linux.

## Commands, in order

```bash
python -m venv ws4venv
ws4venv/bin/python -m pip install "ws4==0.2.0"
ws4 build --xml recipe.xml --fragments fragments.csv --out build/compiled
ws4 validate --dataset build/compiled
ws4 simulate --dataset build/compiled --schedule schedule_empty.csv --years 3 --out out/sim_empty
ws4 simulate --dataset build/compiled --schedule schedule_cc.csv --years 3 --out out/sim_cc
ws4 report --run out/sim_empty
```

The two schedules are two-line files with the header `block_id,treatment,offset`. The empty one has
no rows. The second has one row, `1,CC,0`, which applies the clearcut treatment to block 1 in the
first simulation year.

## What each step returned

| Step | Output |
| --- | --- |
| Install | `ws4` 0.2.0 imports, and `ws4 --help` lists 14 commands: `build`, `simulate`, `carbon`, `gcbm`, `optimize`, `quality`, `solve-mip`, `watch`, `calibrate`, `ingest`, `report`, `disturbance`, `validate`, `serve` |
| Build | `Built dataset → build/compiled`, writing `manifest.json` and nine Parquet tables, including `fragments`, `blocks`, `curves`, `features`, `products`, and `accounts` |
| Validate | `Dataset is valid → build/compiled` |
| Simulate | `Simulation complete → out/sim_empty` and `Simulation complete → out/sim_cc`, each writing `account_values.csv`, `product_values.csv`, `schedule.csv`, and `dataset.json` |
| Report | `Report written → out/sim_empty`, adding `report_accounts.csv`, `report_targets.csv`, and `ending_inventory.csv` |

## The illustrative example, checked against the documented values

The release documents the expected values for this landscape: with no schedule, `feature.Volume` is
700.0 at the pre-simulation snapshot and at offset 0, and 712.5 at offset 1. With the clearcut
treatment on block 1 at offset 0, `feature.Volume` at offset 0 is 340.0, because fragment 1 leaves
the natural track.

| Case | Offset | Account | Obtained | Documented |
| --- | --- | --- | --- | --- |
| No schedule | -1 | `feature.Volume` | 700.0 | 700.0 |
| No schedule | 0 | `feature.Volume` | 700.0 | 700.0 |
| No schedule | 1 | `feature.Volume` | 712.5 | 712.5 |
| No schedule | 2 | `feature.Volume` | 725.0 | not documented |
| Clearcut on block 1 | 0 | `feature.Volume` | 340.0 | 340.0 |
| Clearcut on block 1 | 0 | `product.Volume` | 360.0 | not documented |

The run reproduces every documented value. It also shows the two behaviours the paper describes: the
pre-simulation snapshot at offset -1, and a treatment that moves a fragment from one track to
another, which changes the feature account and adds a product account in the same year.

## Claims this run supports

- WS4 installs from PyPI in a clean environment and its command-line interface runs.
- A dataset compiles from an XML recipe and a fragment table, writes a manifest, and validates.
- The simulator is deterministic for a given schedule: the same inputs gave the documented values.
- Accounts are written per offset, and the report command summarises a run.

## Claims this run does not support, and what happens to them

| Claim in the release notes | Decision |
| --- | --- |
| The route-event cache was 8.25 times faster than the full path, with parity within `1.9e-8` | **Dropped from the paper.** The measurement needs the full instance it was made on, which this environment does not have, so it cannot be re-measured here |
| Carbon, hydrology screening, and disturbance consumers | **Not claimed.** They need optional extras and external data, and the paper describes the core |
| Search and optimisation performance | **Not claimed.** No search was run, so the paper makes no performance claim about the optimiser |
| The optional web surface | **Mentioned as optional only.** The paper reviews the command-line interface and the library |

## Reproduction check, P3.3

On 2026-12-14 the example was built and simulated again, from the same inputs, into a new output
directory, and every account row was compared with `paper/example_accounts.csv`.

| Measure | Value |
| --- | --- |
| Recorded rows | 9 |
| Rows from the fresh run | 9 |
| Mismatches | 0 |

The check passed. The committed CSV is therefore the same data the example produces, which is what
the figure plots.

## What would strengthen this record

- A run on a named public instance, with its wall-clock time and its account outputs, which would
  let the paper show a realistic landscape rather than a two-fragment fixture.
- A second run on a different machine, to show that the values do not depend on the host.
