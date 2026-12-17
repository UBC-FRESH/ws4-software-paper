# E0 and minimum-viable E9 milestone: experimental evidence

Status: first milestone complete on the pilot subset; confirmatory runs not started
Date: 2026-12-15
Task: P4.3 (#36), parent #5, PR #38, branch `feature/p4-internal-review`
Protocol: `notes/ems-simulation-plan.md`, sections E0, E9c and E9d-hybrid
Pinned inputs: `experiments/instances.lock.yaml`

## What this milestone demonstrates, and what it does not

It demonstrates the hybrid workflow end to end on one public instance, with timber and
ecological accounting that can be defended: three conventional schedules optimised against a
compiled subset, transferred unchanged into the native stochastic process engine, evaluated on
five common seeds in three lanes, and checked against the six protocol verifications.

The result that matters is that the process path now reproduces the conventional timber
accounting exactly when nothing disturbs the stand, and reports what disturbance does to it when
something does. In the fire-off lane the harvested volume of each schedule equals the
conventional replay to the cubic metre. In the default fire lane the same schedules harvest
about 40 percent of that, because fire mortality removes the stock before the harvest.

This milestone alone does not demonstrate the E9d-hybrid decision experiment; the subsequent
16-candidate experiment is recorded separately in `notes/reference/e9d-hybrid-evidence.md`. The protocol's lanes L1 and L2 were not run, and the raster fire-growth sources cannot run
on this instance. The estate's documented harvest target was not available, so the harvest
reference is a pilot value derived from the subset. The fire lanes are the engine's regime with a
documented fire-weather parameterization, not a calibrated regime.

## 1. Instance and software freeze (E0, partial)

| Item | Value |
| --- | --- |
| Instance | `UBC-FRESH/femic-tsa23-instance`, release `data-2026-10-21` |
| Asset | `tsa23-runtime-bundle-2026-10-21.tar.gz`, 89,019,661 bytes |
| Checksum | SHA-256 `d7d6a2ae3ac4b17bdb27c2d25f55ed7e36d1893b20b131e1e3496965c642b775`, verified with `sha256sum -c` against the published `.sha256` |
| Members | 86 tar members inspected before extraction; no C5 or sample members |
| FEMIC parent | `cc09aac39377d83f2df1bbed936fdf4afaf24694`, gitlink `external/femic-tsa23-instance` at `83ddbfd0bdad53de5d85dfc40d54a869ba882555` |
| Local inventory | The FEMIC clone's `external/` checkout does not contain this instance, so the public bundle was downloaded once and verified |
| WS4 revision, conventional work | `884876971c3d5cf5116d8dab937063ea615500f7` |
| WS4 revision, process lanes | `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`, the integration of pull requests #1487, #1489, #1490, #1492 and #1494 on top of that revision; not merged when the runs were made |
| Reproduction | The 60 runs were repeated at that revision. Every account matches the previous set except `harvest.area_ha_total`, which now reports the area a treatment actually harvested instead of the area it scheduled, and one run in which the previous set had lost a year of ignitions to the fuel-cache defect `UBC-FRESH/ws4#1493`. A repeat of that run at the fixed revision reproduces its accounts and its event digest exactly |
| Environment | Python 3.12.3, numpy 2.5.5, pandas 3.1.2, pyarrow 26.0.1, scipy 1.18.1, numba 0.68.1, networkx 3.7, pyproj 3.8.0 |

The revision was chosen because it carries `ws4/ecosystem/`, which the v0.2.0 release does not.
The process lanes ran on a pre-merge integration revision; `experiments/instances.lock.yaml`
records it, and the lanes have to be re-run if any of the five pull requests changes.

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

The builder filters the track-scoped tables as well as the block-scoped ones. An earlier build
that filtered only fragments and blocks left the whole estate's 143,258 tracks and 2.9 million
feature rows in place, and a one-year process run on 100 blocks then did not finish within 600 s.
With the track-scoped tables filtered the same run takes 2.26 s.

## 3. Conventional schedules

The public bundle ships fuel-treatment targets only, so it carries no conventional timber target.
The pilot reference is derived from the subset itself:

- Rule: the increase in `feature.Yield.managed.Total` between offset 0 and offset 9 of the
  no-action replay.
- Value: 89,457 m3 per decade, a mean annual increment of 8,945.7 m3.
- Status: a pilot reference, not the estate's documented target.

`experiments/scripts/build_targets.py` regenerates the three target files from that replay, and
`experiments/scripts/filter_schedule.py` regenerates the three schedules from the optimiser
output. Both reproduce the tracked configuration files byte for byte.

| Arm | Band | Spatial rules | Strategy | Wall clock | Blocks scheduled | Clear-cut rows |
| --- | --- | --- | --- | --- | --- | --- |
| S1 timber | 84,984.1 to 93,929.9 m3 | none | penalize | 43.65 s | 191 | 160 |
| S2 spatial | the same band | 40 ha opening, ten-year green-up | repair | 311.21 s | 239 | 208 |
| S3 low harvest | 67,987.3 to 75,143.9 m3 | the same rules | repair | 308.63 s | 169 | 150 |

All three runs used `--engine state-sa --seed 42 --iterations 20000 --time-limit 00:05:00
--threads 4` over a 30-year horizon, and each met all three decadal targets with zero constraint
violations. The spatial rules were binding: in S2 the search proposed 19,960 candidates, of which
10,400 were feasible, 8,188 rejected and 1,372 repaired.

The run manifests record `greedy_seed: false`, so the open greedy-seeding anomaly
(`UBC-FRESH/ws4#1480`) does not affect these runs. No claim about seed sensitivity is made.

## 4. Process evaluation

`experiments/run_matrix.csv` is the plan and `experiments/run_matrix_recorded.csv` is the record:
60 runs, three lanes over the same subset, schedules, topology, ten-year horizon and five seeds.

| Lane | Extra flags | Runs | Wall clock |
| --- | --- | --- | --- |
| `fire` | none | 20 | 471 s |
| `nofire` | `--ignition-rate 0` | 20 | 361 s |
| `behaviour` | `--fwi-scenarios tsa23/runtime/fire/fwi_scenarios.csv --fwi-scenario p90 --fbp-fuel-type C3` | 20 | 2,252 s |

The wall clock is from the first run of the lanes, when the machine was shared with other jobs.

All 60 runs exit 0 and carry 60 distinct evaluation digests. The behaviour lane reads the
instance's own documented fire-weather table; it is a fire-behaviour parameterization, not a
calibrated regime.

## 5. Results

Per-arm means over the five seeds, with the seed range in brackets. The full 60-row table is
`paper/results/milestone_results.csv`; figures are `paper/results/fig_<lane>_*.pdf`.

### 5.1 Fire-off lane

| Arm | Final live biomass (t) | Standing volume (m3) | Harvest volume (m3) | Conventional harvest (m3) |
| --- | --- | --- | --- | --- |
| C0 | 809,295 (identical) | 1,456,289 (identical) | 0 | 0 |
| S1 | 784,129 (783,523 to 784,702) | 1,362,914 (identical) | 90,797 | 90,797 |
| S2 | 790,967 (790,264 to 791,428) | 1,367,406 (identical) | 85,956 | 85,956 |
| S3 | 790,712 (789,628 to 791,536) | 1,385,150 (identical) | 68,630 | 68,630 |

The process path's harvested volume equals the conventional replay exactly, and the even-flow
band each schedule was optimised against can now be checked on the process path.

### 5.2 Default fire lane

| Arm | Final live biomass (t) | Standing volume (m3) | Harvest volume (m3) | Cumulative annual burned (ha) | Footprint (ha) | Mortality volume (m3) |
| --- | --- | --- | --- | --- | --- | --- |
| C0 | 312,083 (301,665 to 321,549) | 403,540 (391,449 to 427,071) | 0 | 19,243 (18,283 to 19,749) | 9,959 (9,868 to 10,045) | 966,332 (943,890 to 977,965) |
| S1 | 311,137 (298,124 to 322,135) | 384,860 (369,718 to 408,020) | 35,847 (30,618 to 38,446) | 18,853 (18,336 to 19,526) | 9,917 (9,826 to 10,003) | 949,204 (927,580 to 960,281) |
| S2 | 314,945 (304,324 to 323,109) | 379,221 (360,865 to 400,667) | 42,854 (35,696 to 46,873) | 18,858 (18,231 to 19,622) | 9,842 (9,660 to 10,021) | 947,503 (928,274 to 961,596) |
| S3 | 312,669 (301,750 to 326,667) | 391,598 (377,081 to 414,948) | 29,092 (24,422 to 32,822) | 18,772 (18,139 to 19,607) | 9,875 (9,694 to 10,018) | 948,937 (923,409 to 963,648) |

Fire mortality removes the stock before the harvest, so the realized harvest is about 40 percent
of the conventional one. The descriptive control seed spread is larger than the spread of the arm means: the seed spread
of final biomass in the control (19,884 t) is larger than the spread of the four arm means
(3,808 t).

### 5.3 Documented fire-weather lane

| Arm | Final live biomass (t) | Standing volume (m3) | Harvest volume (m3) | Cumulative annual burned (ha) | Footprint (ha) | Mortality volume (m3) |
| --- | --- | --- | --- | --- | --- | --- |
| C0 | 89,758 (81,284 to 96,014) | 8,548 (6,159 to 9,907) | 0 | 102,232 (101,550 to 102,473) | 11,446 (identical) | 1,328,180 (1,325,077 to 1,330,318) |
| S1 | 89,400 (81,006 to 95,590) | 8,359 (6,072 to 9,631) | 16,933 (13,431 to 19,485) | 101,497 (100,755 to 101,720) | 11,437 (11,427 to 11,446) | 1,311,209 (1,309,421 to 1,312,528) |
| S2 | 89,414 (81,269 to 95,507) | 8,318 (6,105 to 9,567) | 14,762 (9,831 to 18,092) | 101,486 (100,872 to 101,819) | 11,444 (11,436 to 11,450) | 1,313,453 (1,312,229 to 1,315,247) |
| S3 | 89,239 (81,057 to 95,277) | 8,375 (6,105 to 9,617) | 11,795 (8,912 to 14,217) | 101,524 (100,811 to 101,927) | 11,436 (11,430 to 11,441) | 1,316,390 (1,315,677 to 1,317,092) |

Under the instance's p90 fire weather with a C3 fuel type the estate burns over: the footprint
reaches 11,446 ha of 12,850.1 ha, the cumulative annual burned area is about eight times the
estate, and the standing volume falls from 1,315,784 m3 to about 8,500 m3. The lane is a
parameterization of how fire burns, not a statement about how often it does.

## 6. Verification of the six protocol checks

`paper/results/verification_report.md` holds the evidence and the verdicts, produced by
`experiments/scripts/verify_milestone.py` over the 60 runs.

| Check | Verdict | Evidence |
| --- | --- | --- |
| Schedule transfer | pass | Every schedule uses the `offset` header, every scheduled block exists in the dataset, no harvest event falls outside the horizon, and every harvested block is scheduled inside it |
| Fragment identifiers | pass | No fragment identifier in any event log is absent from the dataset |
| Spatial consistency | pass | 3,496 block edges all inside the dataset; 12,121 fragment fire edges recomputed independently match the engine's reported count; 1,000 blocks match |
| State conservation | pass | Every run keeps the footprint and the harvested area inside the estate, keeps the partial area at or below the cumulative annual area, keeps the event sum at or above it, and reproduces the engine's cumulative annual area from an independent count of the event log |
| Reproducibility | pass | A repeat of the first control run gives an identical event digest and an identical evaluation file; a different seed gives a different digest |
| Account semantics | pass | In the fire-off lane the harvested volume equals the conventional replay exactly; in the fire lanes it differs, because the realized pre-treatment state differs |

## 7. Capabilities and findings in WS4

| Issue | Finding or capability | State |
| --- | --- | --- |
| [ws4#1481](https://github.com/UBC-FRESH/ws4/issues/1481) | `fire.burned_area_ha` counted a fragment once per propagation event | fixed by [ws4#1487](https://github.com/UBC-FRESH/ws4/pull/1487): five named measures, and the engine's cumulative annual area matches an independent count in all 60 runs |
| [ws4#1482](https://github.com/UBC-FRESH/ws4/issues/1482) | run metadata reported cohort rows as `fragments` | fixed by #1487: `fragments` counts distinct fragments and `cohorts` counts cohort rows |
| [ws4#1483](https://github.com/UBC-FRESH/ws4/issues/1483) | `run-dataset` could not use documented FWI inputs | partly fixed by [ws4#1490](https://github.com/UBC-FRESH/ws4/pull/1490): the behaviour path reads a documented FWI scenario table. The raster growth sources stay library-only, and the FBP stand curves cannot be joined to fragments |
| [ws4#1484](https://github.com/UBC-FRESH/ws4/issues/1484) | `period`-keyed schedules were rejected while the help documented `period` | fixed by #1487: the help names `offset`, and both loaders state the conversion |
| [ws4#1485](https://github.com/UBC-FRESH/ws4/issues/1485) | LANDIS succession scaled per-hectare growth by `1 / area_fraction` | fixed and merged as `07054c10` |
| [ws4#1488](https://github.com/UBC-FRESH/ws4/issues/1488) | the process path had no harvested-volume account | [ws4#1489](https://github.com/UBC-FRESH/ws4/pull/1489) adds one from the compiled treatment and product definitions |
| [ws4#1491](https://github.com/UBC-FRESH/ws4/issues/1491) | a realized state could not initialize a later optimization | [ws4#1492](https://github.com/UBC-FRESH/ws4/pull/1492) adds an export; it preserves structure and re-derives ecology |

### 7.1 What the fire process reads from the state

The realized fuel load of a fragment decides whether spread reaches it: with the FBP behaviour
path, a fragment whose cohorts carry no fuel is never reached, and the same fragment with fuel
is. The FBP fuel type and the weather are global inputs and do not vary with the stand's age,
species, or treatment.

### 7.2 What a restart can and cannot carry

An interrupted run and an uninterrupted run agree on structure and disagree on ecology. On the
synthetic fixture, six years in one run against three years, an export, a re-import, and three
more years, the `(track, age)` areas are identical and the live biomass is not (150.82 t against
161.26 t), because the management schema has no column for biomass, fuel, or snags and a restart
re-derives them from the compiled curves at the exported age.

## 8. Computational performance

Measured on one Linux x86_64 host, single process.

| Run | Wall clock | Peak resident memory |
| --- | --- | --- |
| One year, no fire, 1,000 blocks | 14.55 s | not recorded |
| Ten years, default fire, 1,000 blocks | 23.6 s mean | not recorded |
| Ten years, fire off, 1,000 blocks | 18.0 s mean | not recorded |
| Ten years, documented fire weather, 1,000 blocks | 112.6 s mean | not recorded |
| Thirty years, default fire, 1,000 blocks | 31.5 s | 0.42 GB |

The FBP behaviour path costs about five times the default graph path, because it spreads fire
further and therefore evaluates more fire events.

## 9. Limitations and what was not verified

- The pilot ran on a pre-merge integration revision. If any of the five pull requests changes,
  the lanes have to be re-run.
- Five seeds, not the protocol's 20 training and 30 held-out tapes.
- One horizon, ten years. The schedules are 30-year schedules; only their first decade was
  evaluated on the process path.
- The fire lanes are not calibrated. The default regime burns 77 percent of the estate at least
  once in ten years, and the documented p90 weather burns 89 percent. A calibrated regime needs a
  historical fire-size sample, which the public bundle does not ship.
- The harvest reference is a pilot value derived from the subset, not the estate's documented
  target.
- The raster fire-growth sources and the FBP stand curves cannot run on this instance: the
  compiled dataset carries neither a fragment raster nor an analysis-unit identifier.
- The restart export preserves area, age, track, block and group, and re-derives biomass, fuel,
  snags and species composition. It cannot reproduce an uninterrupted run's ecological trajectory.
- Lanes L1 and L2 were not run.
- No claim is made here about optimizer seed sensitivity; `ws4#1480` is still open and
  the runs used no greedy seeding.
- The E0 freeze is partial: only the TSA23 instance was materialised.

## 10. Reproduction

```
# 1. materialise the instance and verify it
gh release download data-2026-10-21 --repo UBC-FRESH/femic-tsa23-instance \
  --pattern 'tsa23-runtime-bundle-2026-10-21.tar.gz*'
sha256sum -c tsa23-runtime-bundle-2026-10-21.tar.gz.sha256
tar -xzf tsa23-runtime-bundle-2026-10-21.tar.gz -C "$RUNTIME"

# 2. build and validate the subset
python experiments/scripts/build_subset.py \
  --dataset "$RUNTIME/tsa23/runtime/ws4/compiled_ft_econ" \
  --topology "$RUNTIME/tsa23/runtime/ws4/topology_tsa23.csv" \
  --blocks 1000 --out "$RUNTIME/subset_1000"
"$WS4" validate --dataset "$RUNTIME/subset_1000"

# 3. no-action replay, targets, and the three conventional arms
"$WS4" simulate --dataset "$RUNTIME/subset_1000" --schedule experiments/configs/sched_c0_empty.csv \
  --years 30 --out "$RUNTIME/replay_c0_filtered"
python experiments/scripts/build_targets.py --replay "$RUNTIME/replay_c0_filtered" \
  --out-dir experiments/configs
# ws4 optimize for each arm, then filter each schedule to its clear-cut rows

# 4. process lanes, summary, verification and figures
python experiments/scripts/run_matrix.py --matrix experiments/run_matrix.csv \
  --record experiments/run_matrix_recorded.csv --ws4 "$WS4" --runtime "$RUNTIME"
python experiments/scripts/summarize_results.py --matrix experiments/run_matrix_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --out paper/results
python experiments/scripts/verify_milestone.py --matrix experiments/run_matrix_recorded.csv \
  --runtime "$RUNTIME" --dataset subset_1000 --ws4 "$WS4" \
  --out paper/results/verification_report.md
for lane in fire nofire behaviour; do
  python experiments/scripts/plot_trajectories.py \
    --trajectories paper/results/milestone_trajectories.csv --out paper/results \
    --prefix "fig_${lane}_" --lane "$lane" --estate-ha 12850.1
done
```

`"$WS4"` has to be the revision pinned in `experiments/instances.lock.yaml`. The figure script
needs matplotlib, which the pinned environment does not install; it reads only the CSV written by
the summariser.

## Agent assistance

The milestone was executed by an AI coding agent in an OpenCode session on 2026-12-15. The agent
wrote the experiment scripts in `experiments/scripts/`, ran every command recorded here, opened
the issues listed above, and drafted this note. It also wrote the ws4 changes behind pull
requests #1487, #1489, #1490 and #1492, with their tests. The scripts and results have not yet
been reviewed by a human co-author; that review is the next step before any of this reaches the
manuscript.

## Editorial reconciliation of the previous result set

The section below is the manuscript editor's reconciliation, written against the result set
at paper commit `7f849a1d5bf06f863a031eaec8830384013d9f0`. The results in this note supersede
that set, and the columns it names (`engine_burned_ha`, `distinct_burned_ha`) are no longer in
`paper/results/milestone_results.csv`.

The manuscript editor independently recomputed arithmetic means and extrema from the 20 current rows of each lane at paper commit `7f849a1d5bf06f863a031eaec8830384013d9f0e`, not the superseded directories. Biomass means and harvested areas agree with the per-arm summary to rounding. Across the 20 fire-on rows, `engine_burned_ha` averages 36,329.64935 ha and `distinct_burned_ha` averages 18,943.4033 ha. The latter counts each fragment once per offset and sums offsets, not once per decade. The handoff's 35,882 ha engine mean does not match these CSV rows; 18,944 ha is approximate. Use the current CSV means. The whole-run distinct fragment area in `paper/results/verification_report.md` ranges from 9,379.2 to 10,060.5 ha; its denominator differs from the per-offset sums. The earlier verification summary's 1.89–1.97 per-run ratio is not a reliable description of the current rows (CSV ratio range 1.487–2.540; whole-run ratios differ). No raw run outputs changed. The seed-range comparison is descriptive, not a formal equivalence or significance test. The GitHub commit objects for `a1a65cfa` and `07054c10` were checked and both report tree `336929d14a006d52fe8ae582ddad571005a5c9f6`. No repeat runs needed for tree-identical merge; no new execution by the manuscript editor.


## 2026-12-15 integration and editorial audit

At manuscript commit `4c26ccd7f7fb5735f13328812911542e6aa6b5e3`, the editor independently inspected the 60-row
`paper/results/milestone_results.csv`, not the superseded result sets. All 60 rows succeeded,
with 60 unique event digests and independent annual-area agreement. With the fuel-cache fix, the
S3 default-fire mean biomass is 312,669 t (301,750--326,667 t), not the earlier 311,243 t. The
S3 row above has been corrected from the current CSV. Actual harvested areas for S1, S2 and S3
are 414.753, 420.885 and 308.470 ha, respectively; scheduled area is not harvested area.
The manuscript does not reuse the earlier trajectory figures because the final cache-fix rerun
modified at least one input trajectory and the figure PDFs were not regenerated in that commit.
The report's residual sentence claiming the fragments field counts cohorts is stale: it reports
1,797 fragments, matching the inventory, after #1487. The age-window divergence between optimizer
and replay remains a limitation. Partial burned area is a mortality-weighted model quantity,
not observed burn coverage. No new process runs were executed by the editor.

All five WS4 PRs were merged on 2026-12-15 after individually passing CI. The final merged revision
is `0274027af77a5af7682bf6a4e516ed330139b18c`. The experimental revision `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`
remains the actual execution pin; GitHub could not resolve it at audit time. Publish that exact
commit (or provide its independently verifiable source-tree hash) and compare to the merged tree.
Do not silently replace the execution pin, or assert tree equality before verification.
