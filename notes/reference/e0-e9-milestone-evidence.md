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
control, because the spread between seeds is larger than the difference between arms.

## 1. Instance and software freeze (E0, partial)

| Item | Value |
| --- | --- |
| Instance | `UBC-FRESH/femic-tsa23-instance`, release `data-2026-10-21` |
| Asset | `tsa23-runtime-bundle-2026-10-21.tar.gz`, 89,019,661 bytes |
| Checksum | SHA-256 `d7d6a2ae3ac4b17bdb27c2d25f55ed7e36d1893b20b131e1e3496965c642b775`, verified with `sha256sum -c` against the published `.sha256` |
| Members | 86 tar members inspected before extraction; no C5 or sample members |
| FEMIC parent | `cc09aac39377d83f2df1bbed936fdf4afaf24694`, gitlink `external/femic-tsa23-instance` at `83ddbfd0bdad53de5d85dfc40d54a869ba882555` |
| Local inventory | The FEMIC clone's `external/` checkout does not contain this instance, so the public bundle was downloaded once and verified |
| WS4 revision | `884876971c3d5cf5116d8dab937063ea615500f7`, installed from `git archive` into a fresh environment |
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
not finish within 600 s. With the track-scoped tables filtered the same run takes 2.13 s.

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
| Runs | 20: four arms, seeds 301 to 305 |
| Horizon | 10 years, the first decadal period of each 30-year schedule |
| Status | all 20 exit 0 |
| Wall clock | 20.16 to 22.52 s per run, 422 s in total |
| Digests | 20 distinct evaluation digests |

The recorded matrix was written by an earlier revision of the driver, which wrote its record once
at the end. The committed driver writes the record after every run and refuses to continue from a
partial output directory; the record's columns are unchanged.

## 5. Results

Per-arm means over the five seeds, with the seed range in brackets. The full 20-row table is
`paper/results/milestone_results.csv`.

| Arm | Final live biomass (t) | Final fuel (t) | Engine burned area (ha) | Distinct burned area (ha) | Largest single-offset burned area (ha) | Fire events | Harvested area (ha) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C0 | 440,583 (397,185 to 512,615) | 67,232 (60,607 to 78,079) | 72,249 (68,428 to 77,754) | 36,471 (33,337 to 40,687) | 6,709 (5,613 to 7,690) | 9,340 | 0.0 |
| S1 | 446,251 (394,129 to 497,092) | 68,087 (60,101 to 75,815) | 71,656 (64,236 to 79,871) | 35,136 (32,947 to 38,867) | 6,429 (5,546 to 7,319) | 9,269 | 559.1 |
| S2 | 418,754 (382,773 to 469,521) | 63,845 (58,275 to 71,611) | 74,684 (69,061 to 82,366) | 36,398 (33,447 to 39,747) | 6,563 (5,194 to 7,296) | 9,579 | 582.2 |
| S3 | 429,978 (406,964 to 475,791) | 65,536 (62,173 to 72,414) | 74,020 (64,245 to 90,831) | 35,582 (33,258 to 38,724) | 6,340 (6,011 to 7,341) | 9,515 | 412.3 |

The harvest is identical across seeds within an arm, as expected for a fixed schedule: ten harvest
events per run, 53 blocks in S1, 80 in S2 and 48 in S3.

The arms are not distinguishable. The seed range of final biomass within the control alone is
115,430 t, while the range of the four arm means is 27,497 t. The same holds for burned area and
fuel. Figures are in `paper/results/`:

- `fig_trajectory_state_biomass_t.pdf`, `fig_trajectory_state_fuel_t.pdf`,
  `fig_trajectory_state_snag_t.pdf`: per-offset mean and seed range by arm.
- `fig_burned_area_engine_vs_distinct.pdf`: the engine's burned-area account beside the area of
  the distinct fragments that burned, on a shared scale with the estate area marked.

### 5.1 Fire-off lane

The same 20 runs were repeated with the fire source disabled (`--ignition-rate 0`), which leaves
succession, regeneration and the scheduled harvests in place. The plan is
`experiments/run_matrix_nofire.csv`, the record is `experiments/run_matrix_nofire_recorded.csv`,
and the summary is `paper/results/nofire_results.csv`. All 20 runs exited 0 in 14.1 to 15.8 s.

| Arm | Final live biomass (t) | Final fuel (t) | Harvested area (ha) | Wall clock (s) |
| --- | --- | --- | --- | --- |
| C0 | 1,066,822 (identical in all five seeds) | 181,783 | 0.0 | 15.2 |
| S1 | 1,029,286 (1,028,605 to 1,030,036) | 174,627 | 559.1 | 15.0 |
| S2 | 1,039,069 (1,038,570 to 1,040,057) | 176,052 | 582.2 | 14.4 |
| S3 | 1,040,576 (1,039,886 to 1,040,973) | 176,493 | 412.3 | 14.5 |

With fire off the arms separate cleanly and the seed spread almost disappears: the control is
identical in all five seeds, and the three schedules sit 2.5 to 3.5 percent below it in final live
biomass, in the order their harvest level predicts. The null result in the fire lane is therefore a
property of the disturbance regime, not of the schedules. Under the default regime the seed spread
in the control (115,430 t) is four times the spread between arm means (27,497 t), and the state
defect in [ws4#1485](https://github.com/UBC-FRESH/ws4/issues/1485) inflates that noise further.

This lane is not the protocol's L1: succession and regeneration still run and establishment is
still stochastic. It is the fire-off comparison point. Figures are
`paper/results/fig_nofire_trajectory_state_biomass_t.pdf` and its fuel and snag companions.

## 6. Verification of the six protocol checks

`paper/results/verification_report.md` holds the evidence and the verdicts, produced by
`experiments/scripts/verify_milestone.py`.

| Check | Verdict | Evidence |
| --- | --- | --- |
| Schedule transfer | pass | Every schedule uses the `offset` header, every scheduled block exists in the dataset, no harvest event falls outside the horizon, and every harvested block is scheduled inside it |
| Fragment identifiers | pass | No fragment identifier in any event log is absent from the dataset |
| Spatial consistency | pass | 3,496 block edges all inside the dataset; 12,121 fragment fire edges recomputed independently match the engine's reported count; 1,000 blocks match |
| State conservation | pass with a recorded defect | Distinct burned area and harvested area never exceed the estate; the engine's burned-area account does, and its ratio to the distinct-fragment area is 1.7 to 2.7 per run |
| Reproducibility | pass | A repeat of `c0-seed301` gives an identical event digest and an identical evaluation file; a different seed gives a different digest |
| Account semantics | recorded | The process path has no harvested-volume account, so the even-flow band can only be checked on the conventional replay |

## 7. Findings filed against WS4

| Issue | Finding | Consequence for this milestone |
| --- | --- | --- |
| [ws4#1481](https://github.com/UBC-FRESH/ws4/issues/1481) | `fire.burned_area_ha` counts a fragment once per propagation event | The engine account reports up to 90,831 ha burned on a 12,850 ha estate; the milestone reports the distinct-fragment area beside it |
| [ws4#1482](https://github.com/UBC-FRESH/ws4/issues/1482) | `process_dataset.json` reports cohort rows under the key `fragments` | The run metadata disagrees with the dataset it ran on |
| [ws4#1483](https://github.com/UBC-FRESH/ws4/issues/1483) | `run-dataset` cannot use the FWI scenarios or FBP stand curves that ship with the instance | The fire regime is the engine's uncalibrated default |
| [ws4#1484](https://github.com/UBC-FRESH/ws4/issues/1484) | Schedules with a `period` column are rejected while `--initial-schedule` still documents `period` | The bundle's own fire schedules do not load; the milestone converted its schedules to `offset` |
| [ws4#1485](https://github.com/UBC-FRESH/ws4/issues/1485) | LANDIS succession scales per-hectare growth by `1 / area_fraction`, so post-fire cohorts run away | At ten years, 24.1 percent of the reported live biomass sits in cohorts above every species maximum, and the state grows without bound |

## 8. Computational performance

Measured on one Linux x86_64 host, single process, no other milestone jobs running.

| Run | Wall clock | Peak resident memory |
| --- | --- | --- |
| One year, no fire, 100 blocks | 2.35 s | not recorded |
| One year, no fire, 300 blocks | 3.71 s | not recorded |
| One year, no fire, 600 blocks | 7.43 s | not recorded |
| One year, no fire, 1,000 blocks | 14.22 s | not recorded |
| Ten years, default fire, 1,000 blocks | 20.2 to 22.5 s | 0.41 GB |
| Thirty years, no fire, 1,000 blocks | 17.2 to 18.0 s | 0.35 GB |
| Thirty years, default fire, 1,000 blocks | 619 to 748 s | 13.1 to 13.4 GB |

The cost is driven entirely by fire, and the cause is the state growth reported in
[ws4#1485](https://github.com/UBC-FRESH/ws4/issues/1485). On the 100-block subset a 30-year fire
run ends with 1,193,701 cohorts on 179 fragments and densities up to 8,704,102 t/ha, against 398
cohorts and 997 t/ha for the same horizon without fire. On the 1,000-block subset the ten-year
milestone runs already carry 86,721 cohorts against 3,778 initially.

## 9. Limitations and what was not verified

- Five seeds, not the protocol's 20 training and 30 held-out tapes. The null result is therefore
  a statement about this pilot, not a powered comparison.
- One horizon, ten years. The schedules are 30-year schedules; only their first decade was
  evaluated on the process path.
- The fire regime is the engine's default, not the instance's fire behaviour, and the bundle
  ships no historical fire-size sample to calibrate it. At the default the estate burned a mean
  of 3,590 ha per year of distinct fragment area, with single offsets up to 7,690 ha.
- The harvest reference is a pilot value derived from the subset, not the estate's documented
  target.
- The cohort state is not a valid cohort representation at ten years: 86,721 cohorts against
  3,778 initially, with densities up to 29,544 t/ha against species maxima of 266 to 381 t/ha.
  The totals remain plausible only because the affected cohorts hold 1.08 percent of the area.
- Lanes L1, L2 and L4 were not run. L4 is not reachable at the pinned revision.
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

# 4. process matrix, summary, verification and figures
python experiments/scripts/run_matrix.py --matrix experiments/run_matrix.csv \
  --record experiments/run_matrix_recorded.csv --ws4 "$WS4" --runtime "$RUNTIME"
python experiments/scripts/summarize_results.py --matrix experiments/run_matrix_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --out paper/results
python experiments/scripts/verify_milestone.py --matrix experiments/run_matrix_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --ws4 "$WS4" \
  --out paper/results/verification_report.md
python experiments/scripts/plot_trajectories.py \
  --trajectories paper/results/milestone_trajectories.csv --out paper/results --estate-ha 12850.1
```

The figure script needs matplotlib, which the pinned environment does not install; it was run
with the system interpreter. It reads only the CSV written by the summariser.

## Agent assistance

The milestone was executed by an AI coding agent in an OpenCode session on 2026-12-15. The agent
wrote the experiment scripts in `experiments/scripts/`, ran every command recorded here, opened
the five issues listed above, and drafted this note. The agent did not modify the WS4 checkout.
The scripts and results have not yet been reviewed by a human co-author; that review is the next
step before any of this reaches the manuscript.
