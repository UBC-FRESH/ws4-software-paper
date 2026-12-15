# E0 and minimum-viable E9 milestone: experimental evidence

Status: first milestone complete on the pilot subset; confirmatory runs not started
Date: 2026-12-15
Task: P4.3 (#36), parent #5, PR #38, branch `feature/p4-internal-review`
Protocol: `notes/ems-simulation-plan.md`, sections E0, E9c and E9d-hybrid
Pinned inputs: `experiments/instances.lock.yaml`

## What this milestone demonstrates, and what it does not

It demonstrates the hybrid workflow end to end on one public instance: three conventional
schedules optimised against a compiled subset, transferred unchanged into the native stochastic
process engine, evaluated on five common seeds, and checked against the six protocol
verifications. Every step is reproducible from pinned inputs, tracked code and tracked
configuration.

It does not demonstrate the E9d-hybrid decision experiment. That experiment needs a portfolio of
12 to 20 schedules, 20 training tapes per candidate, an H0 against H1 ranking and 30 held-out
tapes. This milestone covers only the first stage: schedule generation, transfer and process
evaluation. The protocol's lanes L1, L2 and L4 were not run; L4 cannot be run at the pinned
revision. The estate's documented harvest target was not available, so the harvest reference is a
pilot value derived from the subset. The fire regime is the engine's uncalibrated default.

The main scientific result is a null result, and it is reported as such: at a ten-year horizon
under the default fire regime, the three schedules are not distinguishable from the no-action
control, because the spread between seeds is larger than the difference between arms. With the
fire source disabled the same schedules separate cleanly.

## 1. Instance and software freeze (E0, partial)

| Item | Value |
| --- | --- |
| Instance | `UBC-FRESH/femic-tsa23-instance`, release `data-2026-10-21` |
| Asset | `tsa23-runtime-bundle-2026-10-21.tar.gz`, 89,019,661 bytes |
| Checksum | SHA-256 `d7d6a2ae3ac4b17bdb27c2d25f55ed7e36d1893b20b131e1e3496965c642b775`, verified with `sha256sum -c` against the published `.sha256` |
| Members | 86 tar members inspected before extraction; no C5 or sample members |
| FEMIC parent | `cc09aac39377d83f2df1bbed936fdf4afaf24694`, gitlink `external/femic-tsa23-instance` at `83ddbfd0bdad53de5d85dfc40d54a869ba882555` |
| Local inventory | The FEMIC clone's `external/` checkout does not contain this instance, so the public bundle was downloaded once and verified |
| WS4 revision, conventional work | `884876971c3d5cf5116d8dab937063ea615500f7`, installed from `git archive` into a fresh environment |
| WS4 revision, reported process lanes | `a1a65cfa7ac3282585be50263e5652a13216f69f`, merged into `main` as `07054c10b92029490f35b26b73df62f09b5130b2` by pull request #1486; both commits carry the tree `336929d14a006d52fe8ae582ddad571005a5c9f6` |
| Environment | Python 3.12.3, numpy 2.5.5, pandas 3.1.2, pyarrow 26.0.1, scipy 1.18.1, numba 0.68.1, networkx 3.7, pyproj 3.8.0 |

The revision was chosen because it carries `ws4/ecosystem/`, which the v0.2.0 release does not; the
package version string is still `0.2.0`. Because the install came from an archive rather than a
checkout, the optimiser's run manifest records `code.git.commit: null`; the pin is recorded in
`experiments/instances.lock.yaml` instead.

E0 is not complete. The protocol's E0 also requires the reference, pilot, flagship and scale
instances and the public TSR crosswalk; only the TSA23 transfer instance was materialised here.

## 2. The experimental subset

`experiments/scripts/build_subset.py` grows a breadth-first neighbourhood over the instance
topology from the smallest block identifier with at least four neighbours (block 1) and keeps
1,000 blocks.

| Quantity | Value |
| --- | --- |
| Blocks | 1,000 unique identifiers, 1,797 block rows |
| Fragments | 1,797 |
| Area | 12,850.1 ha total, 8,633.9 ha managed |
| Block edges | 3,496, all with both endpoints inside the subset |
| Fragment fire edges | 12,121, recomputed independently from the topology and the fragment-to-block map |
| Track-scoped tables | 3,219 tracks, 4,016 treatments, 62,272 features, 73,430 products, 7,602 curves, 3,219 strata, 1,797 groups |
| Validation | `ws4 validate` reports the subset valid |

The builder filters the track-scoped tables as well as the block-scoped ones. That is not
cosmetic: an earlier build that filtered only fragments and blocks left the whole estate's 143,258
tracks and 2.9 million feature rows in place, and a one-year process run on 100 blocks then did
not finish within 600 s. With the track-scoped tables filtered the same run takes 2.26 s.

## 3. Conventional schedules

The public bundle ships fuel-treatment targets only, so it carries no conventional timber target.
The pilot reference is derived from the subset itself:

- Rule: the increase in `feature.Yield.managed.Total` between offset 0 and offset 9 of the
  no-action replay.
- Value: 89,457 m3 per decade, a mean annual increment of 8,945.7 m3.
- Status: a pilot reference, not the estate's documented target. The plan requires the estate
  target for confirmatory runs.

`experiments/scripts/build_targets.py` regenerates the three target files from that replay, and
`experiments/scripts/filter_schedule.py` regenerates the three schedules from the optimiser
output. Both were checked against the tracked configuration files and reproduce them byte for
byte.

| Arm | Band | Spatial rules | Strategy | Wall clock | Blocks scheduled | Clear-cut rows |
| --- | --- | --- | --- | --- | --- | --- |
| S1 timber | 84,984.1 to 93,929.9 m3 | none | penalize | 43.65 s | 191 | 160 |
| S2 spatial | the same band | 40 ha opening, ten-year green-up | repair | 311.21 s | 239 | 208 |
| S3 low harvest | 67,987.3 to 75,143.9 m3 | the same rules | repair | 308.63 s | 169 | 150 |

All three runs used `--engine state-sa --seed 42 --iterations 20000 --time-limit 00:05:00
--threads 4` over a 30-year horizon. Each met all three decadal targets with zero constraint
violations:

| Arm | Decade 1 | Decade 2 | Decade 3 | Objective |
| --- | --- | --- | --- | --- |
| S1 | 90,797 | 88,961 | 92,309 | 1.09e-10 |
| S2 | 85,956 | 85,072 | 87,953 | 1.24e-10 |
| S3 | 68,630 | 68,501 | 71,491 | 5.82e-11 |

The spatial rules were binding: in S2 the search proposed 19,960 candidates, of which 10,400 were
feasible, 8,188 rejected and 1,372 repaired; S3 is almost identical.

Two checks were run on the schedules before they were transferred:

- The optimiser schedules both clear-cut and fuel-treatment rows. A conventional arm is one
  treatment, so each schedule was filtered to its clear-cut rows. Replaying the filtered schedule
  reproduced the optimiser's decadal harvest exactly, which shows the fuel-treatment rows
  contribute nothing to the clear-cut target account.
- Each filtered schedule was replayed in a fresh `ws4 simulate` run and reproduced the optimiser's
  decadal harvest with a maximum difference of 0.0 m3.

The run manifests record `greedy_seed: false`, so the open greedy-seeding anomaly
(`UBC-FRESH/ws4#1480`) does not affect these runs. No claim about seed sensitivity is made.

## 4. Process evaluation

`experiments/run_matrix.csv` is the plan and `experiments/run_matrix_recorded.csv` is the record.
Each run evaluates one schedule on one seed for ten years on the pinned subset, with the subset
topology, the engine's default fire regime and the documented defaults for establishment and
batching.

| Item | Value |
| --- | --- |
| Runs | 20 per lane: four arms, seeds 301 to 305 |
| Horizon | 10 years, the first decadal period of each 30-year schedule |
| Status | all 40 runs exit 0 |
| Wall clock | 18.8 to 20.6 s per run with fire, 15.5 to 29.9 s without |
| Digests | 20 distinct evaluation digests per lane |

The first process runs of this milestone were made at `88487697`, before the LANDIS area-scaling
defect was fixed. They are kept in `paper/results/superseded/` and `experiments/superseded/` and
are not the milestone's results; the lanes reported here were re-run at the fix revision.

## 5. Results

Per-arm means over the five seeds, with the seed range in brackets. The full 20-row table is
`paper/results/milestone_results.csv`.

| Arm | Final live biomass (t) | Final fuel (t) | Engine burned area (ha) | Distinct burned area (ha) | Largest single-offset burned area (ha) | Fire events | Harvested area (ha) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C0 | 309,787 (298,854 to 321,549) | 50,252 (48,042 to 52,496) | 36,778 (31,810 to 39,684) | 19,469 (18,283 to 20,312) | 5,437 (4,816 to 5,893) | 4,973 | 0.0 |
| S1 | 314,105 (298,954 to 327,267) | 50,701 (48,281 to 53,293) | 35,497 (29,225 to 38,052) | 18,667 (18,194 to 19,653) | 5,360 (4,754 to 5,725) | 4,831 | 559.1 |
| S2 | 317,423 (298,515 to 333,335) | 51,041 (48,556 to 52,455) | 37,567 (30,980 to 47,789) | 19,063 (18,814 to 19,377) | 5,339 (4,799 to 5,884) | 5,078 | 582.2 |
| S3 | 312,540 (284,679 to 326,842) | 50,616 (46,410 to 52,683) | 35,477 (30,985 to 39,413) | 18,576 (17,342 to 19,611) | 5,421 (4,806 to 5,876) | 4,741 | 412.3 |

The harvest is identical across seeds within an arm, as expected for a fixed schedule: ten harvest
events per run, 53 blocks in S1, 80 in S2 and 48 in S3.

The arms are not distinguishable under this regime. The seed range of final biomass within the
control alone is 22,695 t, while the range of the four arm means is 7,636 t. The same holds for
burned area and fuel. Figures are in `paper/results/`:

- `fig_trajectory_state_biomass_t.pdf`, `fig_trajectory_state_fuel_t.pdf`,
  `fig_trajectory_state_snag_t.pdf`: per-offset mean and seed range by arm.
- `fig_burned_area_engine_vs_distinct.pdf`: the engine's burned-area account beside the area of
  the distinct fragments that burned, on a shared scale with the estate area marked.

### 5.1 Fire-off lane

The same 20 runs were repeated with the fire source disabled (`--ignition-rate 0`), which leaves
succession, regeneration and the scheduled harvests in place. The plan is
`experiments/run_matrix_nofire.csv`, the record is `experiments/run_matrix_nofire_recorded.csv`,
and the summary is `paper/results/nofire_results.csv`.

| Arm | Final live biomass (t) | Final fuel (t) | Harvested area (ha) |
| --- | --- | --- | --- |
| C0 | 809,295 (identical in all five seeds) | 144,718 | 0.0 |
| S1 | 778,904 (778,046 to 779,495) | 138,487 | 559.1 |
| S2 | 787,721 (786,697 to 788,445) | 139,799 | 582.2 |
| S3 | 786,597 (785,453 to 787,082) | 139,857 | 412.3 |

With fire off the arms separate cleanly and the seed spread disappears: the control is identical in
all five seeds, and the three schedules sit 2.7 to 3.8 percent below it in final live biomass. The
null result in the fire lane is therefore a property of the disturbance regime, not of the
schedules. Under the default regime the seed spread in the control (22,695 t) is three times the
spread between arm means (7,636 t).

This lane is not the protocol's L1: succession and regeneration still run and establishment is
still stochastic. It is the fire-off comparison point. Figures are
`paper/results/fig_nofire_trajectory_state_biomass_t.pdf` and its fuel and snag companions.

## 6. Verification of the six protocol checks

`paper/results/verification_report.md` holds the evidence and the verdicts, produced by
`experiments/scripts/verify_milestone.py` on the reported lane.

| Check | Verdict | Evidence |
| --- | --- | --- |
| Schedule transfer | pass | Every schedule uses the `offset` header, every scheduled block exists in the dataset, no harvest event falls outside the horizon, and every harvested block is scheduled inside it |
| Fragment identifiers | pass | No fragment identifier in any event log is absent from the dataset |
| Spatial consistency | pass | 3,496 block edges all inside the dataset; 12,121 fragment fire edges recomputed independently match the engine's reported count; 1,000 blocks match |
| State conservation | pass with a recorded defect | Distinct burned area and harvested area never exceed the estate; the engine's burned-area account does, and its ratio to the distinct-fragment area is 1.89 to 1.97 per run |
| Reproducibility | pass | A repeat of the first control run gives an identical event digest and an identical evaluation file; a different seed gives a different digest |
| Account semantics | recorded | The process path has no harvested-volume account, so the even-flow band can only be checked on the conventional replay |

## 7. Findings filed against WS4

| Issue | Finding | Status |
| --- | --- | --- |
| [ws4#1481](https://github.com/UBC-FRESH/ws4/issues/1481) | `fire.burned_area_ha` counts a fragment once per propagation event | open; the milestone reports the distinct-fragment area beside the engine account |
| [ws4#1482](https://github.com/UBC-FRESH/ws4/issues/1482) | `process_dataset.json` reports cohort rows under the key `fragments` | open |
| [ws4#1483](https://github.com/UBC-FRESH/ws4/issues/1483) | `run-dataset` cannot use the FWI scenarios or FBP stand curves that ship with the instance | open; the fire regime is the engine's uncalibrated default |
| [ws4#1484](https://github.com/UBC-FRESH/ws4/issues/1484) | Schedules with a `period` column are rejected while `--initial-schedule` still documents `period` | open; the milestone converted its schedules to `offset` |
| [ws4#1485](https://github.com/UBC-FRESH/ws4/issues/1485) | LANDIS succession scaled per-hectare growth by `1 / area_fraction`, so post-fire cohorts ran away | fixed and merged: [ws4#1486](https://github.com/UBC-FRESH/ws4/pull/1486), squash commit `07054c10` |

The effect of the #1485 fix on this milestone's own configuration, ten years on the 1,000-block
subset with the S1 schedule and seed 301:

| | before | after |
| --- | --- | --- |
| Cohorts | 86,721 | 20,230 |
| Largest density (t/ha) | 29,544.5 | 224.7 |
| Cohorts above 400 t/ha | 1,537 | 0 |
| Share of live biomass above 400 t/ha | 24.1 percent | 0 percent |
| Total live biomass (t) | 457,889 | 323,047 |

## 8. Computational performance

Measured on one Linux x86_64 host, single process.

| Run | Wall clock | Peak resident memory |
| --- | --- | --- |
| One year, no fire, 100 blocks | 2.26 s | not recorded |
| One year, no fire, 300 blocks | 3.99 s | not recorded |
| One year, no fire, 600 blocks | 7.06 s | not recorded |
| One year, no fire, 1,000 blocks | 14.55 s | not recorded |
| Ten years, default fire, 1,000 blocks | 18.8 to 20.6 s | not recorded |
| Thirty years, no fire, 1,000 blocks | 18.9 s | 0.36 GB |
| Thirty years, default fire, 1,000 blocks | 31.5 s | 0.42 GB |

Before the #1485 fix the same thirty-year fire run needed 748 s and 13.4 GB and produced 33,932
events, because the cohort state was growing without bound; it now produces 7,603 events. Wall-clock figures are qualified by the host: the fire-off lane
was re-run while other work was in flight and its per-run times ranged from 15.5 to 29.9 s.

## 9. Limitations and what was not verified

- Five seeds, not the protocol's 20 training and 30 held-out tapes. The null result is therefore
  a statement about this pilot, not a powered comparison.
- One horizon, ten years. The schedules are 30-year schedules; only their first decade was
  evaluated on the process path.
- The fire regime is the engine's default, not the instance's fire behaviour, and the bundle
  ships no historical fire-size sample to calibrate it. At the default the estate burned a mean of
  1,894 ha per year of distinct fragment area, with single offsets up to 5,893 ha.
- The harvest reference is a pilot value derived from the subset, not the estate's documented
  target.
- Cohort count still grows with fire splitting: 3,778 cohorts initially, 20,230 at ten years and
  88,196 at thirty years on the 1,000-block subset. Densities are now bounded, but the state size
  is not, and that is the remaining cost driver at long horizons.
- Lanes L1, L2 and L4 were not run. L4 is not reachable at the pinned revision.
- The reported process lanes were run on the head of the fix branch and merged unchanged, so no
  re-run is needed; the exact revisions and the shared tree are pinned in
  `experiments/instances.lock.yaml`.
- No claim is made about seed sensitivity, the greedy-seeding anomaly, or any ranking of
  schedules.
- The E0 freeze is partial: only the TSA23 instance was materialised.

## 10. Reproduction

```
# 1. materialise the instance and verify it
gh release download data-2026-10-21 --repo UBC-FRESH/femic-tsa23-instance \
  --pattern 'tsa23-runtime-bundle-2026-10-21.tar.gz*'
sha256sum -c tsa23-runtime-bundle-2026-10-21.tar.gz.sha256
tar -tzf tsa23-runtime-bundle-2026-10-21.tar.gz    # inspect members before extracting
tar -xzf tsa23-runtime-bundle-2026-10-21.tar.gz -C "$RUNTIME"

# 2. build and validate the subset
python experiments/scripts/build_subset.py \
  --dataset "$RUNTIME/tsa23/runtime/ws4/compiled_ft_econ" \
  --topology "$RUNTIME/tsa23/runtime/ws4/topology_tsa23.csv" \
  --blocks 1000 --out "$RUNTIME/subset_1000"
"$WS4" validate --dataset "$RUNTIME/subset_1000"

# 3. no-action replay, then the three conventional arms
"$WS4" simulate --dataset "$RUNTIME/subset_1000" --schedule experiments/configs/sched_c0_empty.csv \
  --years 30 --out "$RUNTIME/replay_c0_filtered"
python experiments/scripts/build_targets.py --replay "$RUNTIME/replay_c0_filtered" \
  --out-dir experiments/configs
"$WS4" optimize --dataset "$RUNTIME/subset_1000" --targets experiments/configs/targets_s1_timber.yaml \
  --years 30 --engine state-sa --seed 42 --iterations 20000 --time-limit 00:05:00 --threads 4 \
  --out "$RUNTIME/opt_s1"
# repeat for targets_s2_spatial.yaml with --topology and --max-opening-ha 40 \
#   --min-green-up-years 10 --constraint-strategy repair, and for targets_s3_low.yaml
python experiments/scripts/filter_schedule.py --schedule "$RUNTIME/opt_s1/schedule.csv" \
  --treatment CC --out experiments/configs/sched_s1_cc.csv

# 4. process lanes, summary, verification and figures
python experiments/scripts/run_matrix.py --matrix experiments/run_matrix.csv \
  --record experiments/run_matrix_recorded.csv --ws4 "$WS4" --runtime "$RUNTIME"
python experiments/scripts/run_matrix.py --matrix experiments/run_matrix_nofire.csv \
  --record experiments/run_matrix_nofire_recorded.csv --ws4 "$WS4" --runtime "$RUNTIME"
python experiments/scripts/summarize_results.py --matrix experiments/run_matrix_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --out paper/results
python experiments/scripts/summarize_results.py --matrix experiments/run_matrix_nofire_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --out paper/results --prefix nofire_
python experiments/scripts/verify_milestone.py --matrix experiments/run_matrix_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --ws4 "$WS4" \
  --out paper/results/verification_report.md
python experiments/scripts/plot_trajectories.py \
  --trajectories paper/results/milestone_trajectories.csv --out paper/results --estate-ha 12850.1
```

The process lanes need the revision pinned in `experiments/instances.lock.yaml`; that revision is
merged into `main` as `07054c10`, and the pinned tree is the same. The figure script needs matplotlib, which
the pinned environment does not install; it was run with the system interpreter and reads only the
CSV written by the summariser.

## Agent assistance

The milestone was executed by an AI coding agent in an OpenCode session on 2026-12-15. The agent
wrote the experiment scripts in `experiments/scripts/`, ran every command recorded here, opened the
five issues listed above, and drafted this note. It also wrote the #1485 fix, its tests and pull
request #1486 in `UBC-FRESH/ws4`. The scripts and results have not yet been reviewed by a human
co-author; that review is the next step before any of this reaches the manuscript.


## Editorial reconciliation of current CSV and handoff

The manuscript editor independently recomputed arithmetic means and extrema from the 20 current rows of each lane at paper commit `7f849a1d5bf06f863a031eaec8830384013d9f0e`, not the superseded directories. Biomass means and harvested areas agree with the per-arm summary to rounding. Across the 20 fire-on rows, `engine_burned_ha` averages 36,329.64935 ha and `distinct_burned_ha` averages 18,943.4033 ha. The latter counts each fragment once per offset and sums offsets, not once per decade. The handoff's 35,882 ha engine mean does not match these CSV rows; 18,944 ha is approximate. Use the current CSV means. The whole-run distinct fragment area in `paper/results/verification_report.md` ranges from 9,379.2 to 10,060.5 ha; its denominator differs from the per-offset sums. The earlier verification summary's 1.89–1.97 per-run ratio is not a reliable description of the current rows (CSV ratio range 1.487–2.540; whole-run ratios differ). No raw run outputs changed. The seed-range comparison is descriptive, not a formal equivalence or significance test. The GitHub commit objects for `a1a65cfa` and `07054c10` were checked and both report tree `336929d14a006d52fe8ae582ddad571005a5c9f6`. No repeat runs needed for tree-identical merge; no new execution by the manuscript editor.
