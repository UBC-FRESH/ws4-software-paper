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

Pull request #1495 (draft, not merged, no tag, no release):

- `ws4/sim/treatment_windows.py`: the resolver, with the statuses above.
- `ws4/sim/engine.py`: the simulator resolves every treatment on the fragment's pre-event age;
  its chain helpers do the same at each event year; `apply_treatments` records a per-block
  eligibility report; `ws4 simulate` exposes `--treatment-eligibility` and `--treatment-report`.
- `ws4/ecosystem/treatments.py` and `ws4/ecosystem/management.py`: the process path resolves by
  cohort age, prices products only for eligible cohorts, reports the area by reason, separates the
  last-row diagnostic from the union-of-windows exposure, and flags partly treated blocks;
  `ws4 ecosystem run-dataset` exposes `--treatment-eligibility`.

### B.2 Tests

`tests/test_treatment_windows.py` adds 27 cases whose expected values are computed by hand from a
two-fragment fixture: two disjoint windows with different destinations, inclusive endpoints and a
gap, equivalent and conflicting overlaps, a relative transition, a mixed-age and mixed-track
block, two treatments in one year, a repeated rotation, a no-treatment control, an ineligible
cohort that keeps its state and makes no product, batch versus scalar equivalence, a disturbance
that resets the age before a planned treatment, a partly treated block, and deterministic replay.

`tests/test_ecosystem_treatments.py` no longer asserts the last-row behaviour as if it were
correct: the window test now asserts the strict result and the legacy result separately.

Full suite on the branch: **2,718 passed**; `ruff format`, `ruff check`, and `mypy` are clean.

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
