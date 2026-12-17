# E9d treatment-eligibility gate: evidence

Date: 2026-12-16
Task: P4.3 (#36), branch `feature/p4-internal-review`
Handoff implemented: `notes/handoff-e9d-treatment-eligibility.md`
Software issue: [WS4 #1439](https://github.com/UBC-FRESH/ws4/issues/1439); related [#1442](https://github.com/UBC-FRESH/ws4/issues/1442)
Fix: [WS4 pull request #1495](https://github.com/UBC-FRESH/ws4/pull/1495), draft, branch `issue-1439-age-aware-treatments`, commit `acd829d0`
Execution pin of the 440 archived runs: `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`; merged comparison revision `0274027af77a5af7682bf6a4e516ed330139b18c`

The archived runs are preserved and were not repeated because of the merge: the two revisions
carry the same tree `7bc9b3d3e429e4fc50fdad37f7055354d20ffeec`.

## A. Diagnosis

### A.1 What the frozen subset actually contains

`experiments/scripts/diagnose_treatment_eligibility.py` reads the compiled tables of the frozen
TSA23 subset (`subset_1000`) and writes `paper/results/e9d_treatment_table_audit.csv`.

| Treatment | Rows | Keys | Windows per key | Overlap | Relative rows | Retention | Window | Used by the portfolio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CC | 1,900 | 1,900 | 1 | none | 0 | 0 | 70 to 1,000 | yes |
| FT | 2,116 | 529 | 4 | none | 0 | 0 | 30 to 60 | no |

Three facts follow, and they decide what the defect can and cannot have done to this experiment.

1. **The action set is clear-cut only.** The 16 portfolio schedules carry `CC` rows and no other
   treatment, so the four-window fuel treatment, which is where the last-row lookup misclassifies,
   is never applied.
2. **`CC` has exactly one compiled window per track.** For a single-window key the last row *is*
   the union of windows, so the last-row lookup cannot misclassify a clear-cut exposure on this
   dataset. The old diagnostic and the union-of-windows measure coincide for `CC`.
3. **Products carry no age window.** The compiled `products` table is keyed by
   `(track_id, treatment)` and has no `begin` or `end` column, so product pricing is the same for
   every window of a key. Only the destination track and age offset differ between windows.

No key on this dataset has overlapping windows, so the conflict case does not arise here; it is
implemented and tested because the contract has to define it.

### A.2 The contract

The contract is implemented in `ws4/sim/treatment_windows.py` and shared by the conventional
simulator, its chain helpers, and the process management path.

| Status | Meaning | Strict policy | Legacy policy |
| --- | --- | --- | --- |
| `absent` | the track does not offer the treatment | not applied | not applied |
| `outside` | the age is outside every compiled window | not applied; state preserved; no product | applied with the last row |
| `single` | exactly one eligible row | applied | applied |
| `equivalent` | several eligible rows that agree on the transition | applied once | applied |
| `conflict` | several eligible rows that disagree | refused and reported | applied with the last row |

Windows are inclusive at both ends. A relative offset is added to the pre-event age. Eligibility,
products, and the transition are all read from the same pre-event state. Under the strict policy a
block may be treated only in part; the process path reports how many blocks that happened to.

The block policy adopted here is the one the handoff proposed as primary: skip the ineligible
cohort area, preserve its state, credit no treatment products, report the missed planned area, and
flag partial block execution. It matches the optimizer, which only schedules ages inside a
compiled window. **The maintainer still has to confirm that this is the intended prescription
semantics**; the alternative, refusing a whole block when any cohort is ineligible, is not what
was run.

## B. Fix and verification

### B.1 What changed in WS4

Pull request #1495 (draft, not merged, no tag, no release). Every last-row transition map in the
package now goes through the shared resolver:

- `ws4/sim/treatment_windows.py`: the resolver, with the statuses above.
- `ws4/sim/engine.py`: the simulator resolves every treatment on the fragment's pre-event age;
  its chain helpers do the same at each event year; `apply_treatments` records a per-block
  eligibility report; `ws4 simulate` exposes `--treatment-eligibility`, `--treatment-report`, and
  `--final-state`.
- `ws4/sim/kernels.py`: the numba product kernel no longer carries a `(track, treatment)` to
  transition table. It carries a window index per key, resolves the age inside the kernel, refuses
  conflicting eligible rows, and is rebuilt when the policy changes.
- `ws4/opt/factorized_effects.py` and `ws4/opt/model2_trajectory.py`: the option descriptor, the
  Model II block cells, the spliced timeline, and the period rows resolve on the pre-event age at
  the event year, and honour a relative age offset, which the last-row maps ignored.
- `ws4/ecosystem/treatments.py` and `ws4/ecosystem/management.py`: the process path resolves by
  cohort age, prices products only for eligible cohorts, reports the area by reason, separates the
  last-row diagnostic from the union-of-windows exposure, and flags partly treated blocks;
  `ws4 ecosystem run-dataset` exposes `--treatment-eligibility`.

The only remaining readers of the legacy map are the fallback for a table without age bounds and
two places that enumerate treatment labels.

The 320 strict training runs, the 60 strict held-out runs, and the legacy parity sample were made
before the kernel and optimizer changes. The process path and `apply_treatments` are untouched by
those changes, and the paired conventional replays still show a legacy residual of 0.0 against the
archived replays, so those runs stand.

### B.2 Tests

`tests/test_treatment_windows.py` adds 32 cases whose expected values are computed by hand from a
two-fragment fixture: two disjoint windows with different destinations, inclusive endpoints and a
gap, equivalent and conflicting overlaps, a relative transition, a mixed-age and mixed-track
block, two treatments in one year, a repeated rotation, a no-treatment control, an ineligible
cohort that keeps its state and makes no product, batch versus scalar equivalence, a disturbance
that resets the age before a planned treatment, a partly treated block, and deterministic replay.

`tests/test_ecosystem_treatments.py` no longer asserts the last-row behaviour as if it were
correct: the window test now asserts the strict result and the legacy result separately.

Five further tests close the cached and optimizer paths: the cached per-block product path
returns exactly what a full replay records, on a fresh simulator and on a warm cache, under both
policies and with the native kernel disabled; a kernel built under one policy is not reused under
the other; and the factorized descriptor and the Model II block cells skip a fragment whose age is
outside every window.

On the branch: **2,724 tests pass**; `ruff format` and `ruff check` are clean; `mypy --strict`
passes on all 537 configured files (`ws4`, `scripts`, `tests`, `docs/conf.py`); and the repository
dashboard is green on every gate. The example notebooks were refreshed with
`scripts/check_notebooks.py --refresh`, and the check now reports 42 cells compared and 0 drifted:
the strict policy changes what the examples replay.

### B.3 The archived runs are reproducible under the legacy policy

`experiments/scripts/check_legacy_parity.py` replays ten archived training runs under the legacy
policy with the corrected engine and compares every account cell
(`paper/results/e9d_legacy_parity.csv`): **315 cells, largest difference 0.0**.

### B.4 Paired conventional replays of the 16 schedules

`experiments/scripts/compare_replay_policies.py` replays each schedule over 30 years under both
policies and compares with the archived replay (`paper/results/e9d_conventional_replay_policy.csv`).

- **Legacy residual is 0.0** for both the product and the feature accounts of all 16 candidates,
  against the archived replays.
- **Strict changes the deterministic replay**: the first-decade harvest falls by 0.00 to 3.38
  percent, because a block whose fragments are not all inside the compiled window loses the
  ineligible fragments.
- **13 of the 16 candidates leave their plus or minus 5 percent decadal band** under the strict
  replay. `L060-open-s7`, `L060-spatial-s42`, and `L100-open-s42` still meet it.

The conventional candidates therefore cease to meet their targets on the corrected engine. That is
recorded rather than repaired by re-tuning a band.

**Per-year products and final state.** The comparison is also written per year
(`paper/results/e9d_conventional_replay_policy_by_year.csv`, 469 candidate-years) and per
fragment. Of the 469 candidate-years, 95 have a different harvested volume under the strict policy;
the largest single-year difference is `L120-open-s7` in year 28, from 26,938 m3 to 13,216 m3. At
the end of the 30-year replay, over the 1,797 fragments of each candidate, between 0 and 3 fragments
end on a different track and between 1 and 18 on a different age; the largest age difference is
106 years, because a refused cohort keeps the age it had while the permissive policy reset it. The
legacy residual against the archived replays is still 0.0 for both the product and the feature
accounts, so the later kernel and optimizer changes did not move the replay.

### B.5 Spatial rules on the blocks a replay actually treated

`experiments/scripts/audit_replay_spatial.py` applies the 40 ha opening and ten-year green-up
rules, with the same independent implementation as the portfolio audit, to the blocks whose
treated area is positive in each replay's per-block treatment report
(`paper/results/e9d_replay_spatial_audit.csv`).

- **Every spatial-regime candidate keeps zero opening and zero green-up violations** under both
  policies, on the realized disturbance and not only on the schedule rows.
- The strict replay treats fewer blocks, so an open-regime candidate's violations fall rather
  than rise: for example `L120-open-s42` goes from 12 opening and 59 green-up violations to 9 and
  49.
- The legacy column reproduces the schedule-based audit exactly, which is the expected consistency
  check.

## C. Re-evaluation on the same inputs

The configuration, the 16 schedules, the training tapes 301 to 320, the held-out tapes 401 to 430,
the ranking objectives, and the tie-break are unchanged; only the eligibility policy differs. The
archived permissive results are left intact, and every new artefact carries a `_strict` or
`_legacy` name.

This is a **paired correction and sensitivity exercise, not a new independent confirmatory test**:
the held-out tapes were already inspected in the original pilot.

### C.1 Per-reason area and volume, 320 training runs

`experiments/scripts/publish_eligibility_events.py` writes one row per harvest event
(`paper/results/e9d_eligibility_events_strict.csv`, 3,100 events).

| Measure | Permissive (archived) | Strict (corrected) |
| --- | --- | --- |
| Area scheduled | 155,355.2 ha | 155,355.2 ha |
| Area harvested | 112,568.5 ha | 46,788.1 ha |
| Area refused: track does not offer the treatment | 42,786.9 ha | 42,786.9 ha |
| Area refused: no window contains the age | 0 ha (not refused) | 65,780.3 ha |
| Exposure outside the union of windows | not reported | 65,780.3 ha |
| Exposure outside the last row's window | 65,763.6 ha | 65,780.3 ha |
| Harvested volume, all runs | 10,945,741 m3 | 10,889,638 m3 |
| Mean harvested volume per run | 34,205 m3 | 34,030 m3 |

The strict policy refuses 42.34 percent of the scheduled area and 58.44 percent of the area the
permissive policy harvested, but the harvested **volume** falls by only 0.51 percent: the refused
cohorts are young stands that carry little merchantable volume. The refusal grows with the
horizon, from 3.6 percent of scheduled area in year 0 to between 47 and 56 percent in years 5 to
9, because disturbance resets cohort ages while the schedule keeps applying the same treatment.
Across the 3,100 events, 16,600 block-events were only partly treated.

### C.2 Rankings

`paper/results/e9d_ranking_strict.csv` and `paper/results/e9d_policy_rank_comparison.csv`.

- **H1, the process-ensemble ranking, is unchanged**: all 16 ranks are identical under the two
  policies, rank correlation 1.000. The mean harvest of a candidate changes by between -785 and
  +11 m3.
- **H0, the deterministic ranking, changes for 10 of the 16 candidates.** The H0 top moves from
  `L120-open-s42` to `L120-spatial-s7`.
- **Under the corrected engine H0 and H1 no longer select the same schedule.** The frozen rule
  therefore compares the H0 top `L120-spatial-s7` with the H1 top `L120-open-s42`.

| Rank | H0 (strict) | H0 m3 | H1 (strict) | H1 mean m3 | H1 CVaR m3 |
| --- | --- | --- | --- | --- | --- |
| 1 | L120-spatial-s7 | 102,556 | L120-open-s42 | 57,318 | 50,085 |
| 2 | L120-open-s7 | 102,484 | L120-spatial-s42 | 48,556 | 43,919 |
| 3 | L120-open-s42 | 102,431 | L120-spatial-s7 | 40,991 | 35,453 |
| 4 | L120-spatial-s42 | 102,020 | L100-spatial-s7 | 40,940 | 34,676 |
| 5 | L100-open-s42 | 88,677 | L120-open-s7 | 40,694 | 33,588 |

### C.3 Held-out comparison of the two selected schedules

30 held-out tapes, paired by seed (`paper/results/e9d_heldout_comparison_strict.csv`), H1 top
minus H0 top:

| Outcome | Mean difference | Standard error | Tapes favouring the H1 top |
| --- | --- | --- | --- |
| Harvested volume (m3) | +15,545.3 | 966.5 | 30 of 30 |
| Final live biomass (t) | +5,622.9 | 1,864.8 | 23 of 30 |
| Burned footprint (ha) | -23.7 | 21.6 | 13 of 30 |
| Target attainment | 0.0 | 0.0 | 0 of 30 |

The H1 selection harvests about 15,500 m3 more than the H0 selection on every held-out tape, and
the biomass difference is about three standard errors. The burned-footprint difference is inside
its standard error. Neither schedule attains the conventional decadal band on any tape.

### C.4 Common random numbers under the strict policy

`paper/results/e9d_crn_check_strict.csv`, ten tapes and 150 pairs: severity is identical on every
fragment both schedules burned in the same year, maximum difference 0.0. Ignition sets are not
identical: of 23,230 ignitions, 23,073 were shared and 157 were drawn by only one schedule, because
a harvested fragment carries no fuel and is not ignited.

### C.5 Conventional feasibility

Only `L100-open-s42`, `L060-spatial-s42`, and `L060-open-s7` still meet their decadal band on the
corrected engine. Neither schedule selected in C.2 does. The original comparison is retained.

The portfolio was regenerated on the corrected engine with the same targets, levels, spatial
regimes, seeds, and optimizer budget (`experiments/portfolio_v2`, runtime directories suffixed
`_v2`):

- **The optimizer produced the same 16 schedules.** Every regenerated schedule is byte-identical
  to the original, and the manifest hashes agree. The corrected engine therefore does not change
  the search for these targets.
- **The strict replay accepts 3 of the 16**, the same three as in B.4. A prospectively frozen
  feasible portfolio on the corrected engine is *not* obtained by re-running the optimizer.

The reason is a block-policy gap, not a search failure. The optimizer schedules a block when its
own accounting says the treatment is eligible; the strict replay resolves eligibility fragment by
fragment, and a block whose fragments are not all inside the compiled window loses the ineligible
fragments. The paired replays show the size of that gap: between 11 and 154 ha of outside-window
area per candidate over 30 years, and 16,600 partly treated block-events in the 320 strict
training runs. Closing it needs a decision the maintainer has to make: require every fragment of a
block to be eligible before the optimizer may schedule it, re-derive the targets from the strict
replay, or keep the band defined on the permissive replay and report the strict shortfall.

### C.6 Cost

| Stage | Runs | Summed wall clock | Mean per run |
| --- | --- | --- | --- |
| Strict training | 320 | 9,485 s | 29.6 s |
| Strict held-out | 60 | 1,700 s | 28.3 s |
| Legacy parity sample | 10 | 308 s | 30.8 s |

## Commands

Run from the runtime directory, with `PYTHONPATH` pointing at the branch worktree and the pinned
interpreter:

```
python experiments/scripts/diagnose_treatment_eligibility.py --runtime . --dataset subset_1000 \
    --portfolio experiments/portfolio/portfolio.csv --out paper/results/e9d_treatment_table_audit.csv
python experiments/scripts/check_legacy_parity.py --record experiments/run_matrix_e9d_parity_legacy_recorded.csv \
    --runtime . --out paper/results/e9d_legacy_parity.csv
python experiments/scripts/compare_replay_policies.py --runtime . --dataset subset_1000 \
    --portfolio experiments/portfolio/portfolio.csv --ws4 ./ws4pin/bin/ws4 \
    --out paper/results/e9d_conventional_replay_policy.csv
python experiments/scripts/derive_policy_plan.py --matrix experiments/run_matrix_e9d_train.csv \
    --policy strict --out experiments/run_matrix_e9d_train_strict.csv
python experiments/scripts/run_plan_parallel.py --matrix run_matrix_e9d_train_strict.csv \
    --record run_matrix_e9d_train_strict_recorded.csv --ws4 ./ws4pin/bin/ws4 --runtime . --workers 6
python experiments/scripts/publish_eligibility_events.py --record experiments/run_matrix_e9d_train_strict_recorded.csv \
    --runtime . --out paper/results/e9d_eligibility_events_strict.csv
python experiments/scripts/rank_portfolio.py --portfolio experiments/portfolio/portfolio.csv \
    --record experiments/run_matrix_e9d_train_strict_recorded.csv --runtime . \
    --h0-table paper/results/e9d_conventional_replay_policy.csv --h0-column strict_decade1_m3 \
    --feasible-column strict_feasible --out paper/results/e9d_ranking_strict.csv
python experiments/scripts/compare_policy_rankings.py --left paper/results/e9d_ranking.csv \
    --right paper/results/e9d_ranking_strict.csv --left-name legacy --right-name strict \
    --out paper/results/e9d_policy_rank_comparison.csv
python experiments/scripts/verify_crn.py --record experiments/run_matrix_e9d_train_strict_recorded.csv \
    --runtime . --seeds 301,302,303,304,305,306,307,308,309,310 --out paper/results/e9d_crn_check_strict.csv
python experiments/scripts/compare_selected.py --record experiments/run_matrix_e9d_heldout_strict_recorded.csv \
    --portfolio experiments/portfolio/portfolio.csv --runtime . --selected "L120-open-s42,L120-spatial-s7" \
    --out paper/results/e9d_heldout_comparison_strict.csv
```

## Return report

| Item | Value |
| --- | --- |
| WS4 issue | [#1439](https://github.com/UBC-FRESH/ws4/issues/1439) |
| Related issue | [#1442](https://github.com/UBC-FRESH/ws4/issues/1442), not fixed here |
| WS4 pull request | [#1495](https://github.com/UBC-FRESH/ws4/pull/1495), draft, not merged |
| WS4 branch and commit | `issue-1439-age-aware-treatments`, runs at `acd829d0`, head `5da1361c` with green CI |
| Treatment contract | section A.2 |
| Regression output | 32 new hand-computed cases, including the cached and optimizer paths against the full replay; full suite 2,724 passed; `ruff format`, `ruff check`, and `mypy --strict` (537 files) clean; repository dashboard green; notebooks refreshed, 0 drifted |
| Per-reason area and volume | section C.1 |
| Old and new outcomes and ranks | sections B.4, C.2, C.3 |
| Paper dashboard | GREEN on every gate |
| LaTeX build | `latexmk -pdf paper.tex` succeeds with the Elsevier class, 25 pages |
| WS4 CI on the branch head | run 49739836095: Notebook outputs, Pre-commit parity, Green dashboard summary, Clean-checkout contract, and Quality gates all `success` |
| Paper pull request #38 | unchanged, draft and open |

### Verdict for TSA29: NO-GO

Do not start TSA29 confirmatory process runs. The gate is not passed, for five reasons.

1. **The fix is unmerged.** Pull request #1495 is a draft. It needs review and a merge decision,
   and the maintainer has to confirm that skipping ineligible cohort area, rather than refusing a
   whole block, is the intended prescription semantics.
2. **The corrected engine leaves the portfolio infeasible, and re-running the optimizer does not
   fix it.** Only 3 of 16 candidates meet their decadal band, neither selected schedule does, and
   a regeneration on the corrected engine reproduces the same 16 schedules. A feasible portfolio
   needs a block-policy decision: schedule a block only when every fragment is eligible, re-derive
   the targets from the strict replay, or keep the band on the permissive replay.
3. **#1442 is still open.** The chain helpers disagree with `simulate()` on the post-event age
   fill, on the product criterion's denominator for a partly treated block, and
   `SplicedTimeline.state_at` returns 0.0 beyond its cached horizon. Those helpers price
   candidates, so they do not affect the replay results reported here, but they do affect the
   objective of any regenerated portfolio.
4. **Retention is undefined.** Neither engine reads retention and every compiled value in the TSA23
   subset is 0, so it does not affect this paper's numbers; the semantics are still unstated.
5. **TSA29 input qualification is a separate milestone** that has not started: public TSR input
   qualification, independent account and geometry checks, a justified disturbance scenario, and
   distinct confirmation seed sets and decision rules frozen before scoring.

### What the paper may say now

- The archived 440 runs are a **permissive-replay** demonstration, reproducible exactly by the
  corrected engine under the named legacy policy.
- Under the corrected strict policy, the deterministic and the process-ensemble ranking **select
  different schedules**, and on the 30 held-out tapes the process-ensemble selection harvests
  about 15,500 m3 more, on 30 of 30 tapes.
- The strict policy refuses 58 percent of the area the permissive policy harvested and 0.5 percent
  of its volume, because the refused stands are young.
- Nothing here is a calibrated ecological projection; the fire regime is the engine's default and
  the public bundle ships no historical fire-size sample.
