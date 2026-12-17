# Handoff: E0 and minimum-viable E9 milestone, and the process-path capabilities

Date: 2026-12-15
Branch: `feature/p4-internal-review`
Evidence: `notes/reference/e0-e9-milestone-evidence.md`
Pins: `experiments/instances.lock.yaml`
For: the agent editing the manuscript with the maintainer

## What changed since the last handoff

- The process lanes were re-run on a single frozen WS4 revision,
  `680c27004d2308b1f6064a291e74d1d751c38a8f`, which integrates pull requests #1487, #1489, #1490
  and #1492. None of them is merged; the revision is pinned in the lock and the lanes have to be
  re-run if any of them changes.
- The run matrix now has three lanes over the same subset, schedules, topology, horizon and
  seeds: `fire`, `nofire`, and `behaviour`, which reads the instance's own documented FWI table.
- The process path now reports harvested volume, salvage volume, mortality volume and five named
  burned-area measures. The account names in the results and figures changed with it.
- The earlier result sets are under `paper/results/superseded/` and `experiments/superseded/`;
  do not cite them.

## Numbers to use

Ten years on the 1,000-block TSA23 subset, seeds 301 to 305, per-arm means.

| Lane | Arm | Final live biomass (t) | Standing volume (m3) | Harvest volume (m3) | Footprint (ha) |
| --- | --- | --- | --- | --- | --- |
| nofire | C0 | 809,295 | 1,456,289 | 0 | 0 |
| nofire | S1 | 784,129 | 1,362,914 | 90,797 | 0 |
| nofire | S2 | 790,967 | 1,367,406 | 85,956 | 0 |
| nofire | S3 | 790,712 | 1,385,150 | 68,630 | 0 |
| fire | C0 | 312,083 | 403,540 | 0 | 9,959 |
| fire | S1 | 311,137 | 384,860 | 35,847 | 9,917 |
| fire | S2 | 314,945 | 379,221 | 42,854 | 9,842 |
| fire | S3 | 311,243 | 391,533 | 29,092 | 9,882 |
| behaviour | C0 | 89,758 | 8,548 | 0 | 11,446 |
| behaviour | S1 | 89,400 | 8,359 | 16,933 | 11,437 |
| behaviour | S2 | 89,414 | 8,318 | 14,762 | 11,444 |
| behaviour | S3 | 89,239 | 8,375 | 11,795 | 11,436 |

- In the fire-off lane the process path's harvested volume equals the conventional replay
  exactly, so the even-flow band can be checked on the process path.
- In the default fire lane the realized harvest is about 40 percent of the conventional one,
  because fire mortality removes the stock first. The arms are still not distinguishable from the
  control.
- Under the instance's p90 fire weather the estate burns over: the footprint reaches 11,446 ha of
  12,850.1 ha and the standing volume falls to about 8,500 m3.
- The engine's cumulative annual burned area matches an independent count of the event log in all
  60 runs.

## Claim boundary

The manuscript may say:

- The process path reproduces the conventional harvested volume exactly when nothing disturbs
  the stand, and reports what disturbance does to it when something does.
- Burned area is reported as five named measures, and the engine's cumulative annual area matches
  an independent count.
- The fire-behaviour path reads a documented FWI scenario table, and the realized fuel load of a
  fragment decides whether spread reaches it.
- A realized state can be exported as a compiled dataset that preserves area, age, track, block
  and group.

The manuscript may not say:

- That the E9d-hybrid decision experiment was run. It needs a portfolio of 12 to 20 schedules, 20
  training tapes, an H0 against H1 ranking and 30 held-out tapes; none of that was done.
- That the fire regime is calibrated. The behaviour lane parameterizes how fire burns, not how
  often it does, and the bundle ships no historical fire-size sample.
- That the raster fire-growth sources or the FBP stand curves were used. The compiled dataset
  carries neither a fragment raster nor an analysis-unit identifier.
- That the harvest reference is the estate's target. It is a pilot value derived from the subset.
- That a restart reproduces an uninterrupted run. It preserves structure and re-derives biomass,
  fuel, snags and species composition.
- That lanes L1 or L2 were run, or anything about seed sensitivity; `ws4#1480` is still open and
  the runs used no greedy seeding.

## Files

| Purpose | Path |
| --- | --- |
| Plan and record | `experiments/run_matrix.csv`, `experiments/run_matrix_recorded.csv` |
| Results | `paper/results/milestone_results.csv` (has a `lane` column), `milestone_trajectories.csv` |
| Figures | `paper/results/fig_<lane>_trajectory_state_*.pdf`, `fig_<lane>_burned_area_engine_vs_distinct.pdf` |
| Verification | `paper/results/verification_report.md` |
| Superseded sets | `paper/results/superseded/`, `experiments/superseded/` |
| Reproduction | section 10 of the evidence note; scripts in `experiments/scripts/`, unit-tested in `tests/test_experiments.py` and `tests/test_experiments_plotting.py` |

## Manuscript numbers to refresh

Commit `2ee4194` updated `paper/paper.tex` against the previous result set, the one at paper
commit `7f849a1`. The results in this branch supersede that set: the lanes are three instead of
two, the account names changed, and the burned-area columns `engine_burned_ha` and
`distinct_burned_ha` no longer exist. The manuscript's pilot numbers, table and figure
references need a pass against `paper/results/milestone_results.csv` and the lane-prefixed
figures. Nothing in `paper.tex` was changed by this branch.

## Still open

- In `UBC-FRESH/ws4`: #1480. Pull requests #1487, #1489, #1490 and #1492 are open and green.
- In this project: the rest of E0 (the other instances and the public TSR crosswalk), the
  E9d-hybrid decision experiment, and lanes L1 and L2.
