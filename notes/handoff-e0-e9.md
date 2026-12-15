# Handoff: E0 and minimum-viable E9 milestone, and the ws4#1485 fix

Date: 2026-12-15
Branch: `feature/p4-internal-review`, head `52a8ce4`
Evidence: `notes/reference/e0-e9-milestone-evidence.md`
Pins: `experiments/instances.lock.yaml`
For: the agent editing the manuscript with the maintainer

## What changed since the last look at this work

- The process-lane numbers in the manuscript must come from the current `paper/results/`. The
  first runs are kept under `paper/results/superseded/` and `experiments/superseded/`; do not cite
  them.
- `UBC-FRESH/ws4#1485` is fixed and merged: pull request #1486, squash commit `07054c10` on
  `main`. The lanes were run on the branch head `a1a65cfa`, whose tree `336929d1` is identical to
  the merge commit's tree, so no re-run is needed and the lock records both.
- The conventional work (subset, reference, three schedules, replays) is at `88487697` and is
  unaffected by the fix.

## Numbers to use

Ten years on the 1,000-block TSA23 subset, seeds 301 to 305.

| | Control | S1 timber | S2 spatial | S3 low harvest |
| --- | --- | --- | --- | --- |
| Fire lane, final live biomass (t) | 309,787 (298,854 to 321,549) | 314,105 | 317,423 | 312,540 |
| Fire-off lane, final live biomass (t) | 809,295 (identical in all five seeds) | 778,904 | 787,721 | 786,597 |
| Harvested area (ha) | 0.0 | 559.1 | 582.2 | 412.3 |

- Fire lane: the control's seed spread is 22,695 t against 7,636 t between the four arm means, so
  the arms are not distinguishable.
- Fire-off lane: the three schedules sit 2.7 to 3.8 percent below the control.
- Burned area over the fire lane: 18,944 ha of distinct fragment area. The engine account reports
  35,882 ha, which is defect `ws4#1481`.
- Performance: a thirty-year fire run takes 31.5 s and 0.42 GB; before the fix the same run took
  748 s and 13.4 GB. Ten-year runs take 18.8 to 20.6 s.

## Claim boundary

The manuscript may say:

- Three conventional schedules were optimised on a compiled subset, transferred unchanged into
  the native process engine, and evaluated on five common seeds, with the six protocol checks
  run. Four checks pass, state conservation passes with a recorded defect, and account semantics
  is recorded rather than reconciled.
- Under the engine's default fire regime the three schedules are not distinguishable from the
  no-action control at ten years.
- With the fire source disabled the same schedules separate cleanly.

The manuscript may not say:

- That the E9d-hybrid decision experiment was run. It needs a portfolio of 12 to 20 schedules, 20
  training tapes, an H0 against H1 ranking and 30 held-out tapes; none of that was done.
- That the fire regime is calibrated. `run-dataset` cannot read the instance's FWI scenarios or
  FBP stand curves (`ws4#1483`), and the bundle ships no historical fire-size sample.
- That the harvest reference is the estate's target. It is a pilot value derived from the subset.
- That lanes L1, L2 or L4 were run. L4 is unreachable at the pinned revision.
- Anything about seed sensitivity. `ws4#1480` is still open, and the runs used no greedy seeding.
- Burned area from the engine account without the distinct-fragment figure beside it
  (`ws4#1481`).
- Fragment counts taken from `process_dataset.json` (`ws4#1482`).
- That the even-flow band was checked on the process path. The process path has no
  harvested-volume account, so only the conventional replay can check it.

## Files

| Purpose | Path |
| --- | --- |
| Fire-lane results | `paper/results/milestone_results.csv`, `milestone_trajectories.csv` |
| Fire-off results | `paper/results/nofire_results.csv`, `nofire_trajectories.csv` |
| Figures | `paper/results/fig_trajectory_state_*.pdf`, `fig_nofire_trajectory_state_*.pdf`, `fig_burned_area_engine_vs_distinct.pdf` |
| Verification | `paper/results/verification_report.md` |
| Superseded runs | `paper/results/superseded/`, `experiments/superseded/` |
| Reproduction | section 10 of the evidence note; scripts in `experiments/scripts/`, unit-tested in `tests/test_experiments.py` and `tests/test_experiments_plotting.py` |

## Still open

- In `UBC-FRESH/ws4`: #1481, #1482, #1483, #1484.
- In this project: the rest of E0 (the other instances and the public TSR crosswalk), the
  E9d-hybrid decision experiment, and lanes L1, L2 and L4.
