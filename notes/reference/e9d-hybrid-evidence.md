# E9d-hybrid decision experiment: evidence

Status: Stage A stabilization complete; Stage B decision experiment executed on the pilot subset
Date: 2026-12-15
Task: P4.3 (#36), protocol `notes/ems-simulation-plan.md` section E9d-hybrid
Software: `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`, pinned in `experiments/instances.lock.yaml`
Configuration: `experiments/configs/e9d_hybrid.yaml`, frozen before any tape was scored

## What was run

A conventional portfolio of 16 schedules was ranked twice: once by the deterministic conventional
replay (H0) and once by a process ensemble over 20 common stochastic realizations (H1). The common winner and ensemble runner-up were then compared on 30 independent held-out realizations. In all, 440 process
runs were made at the pinned revision: 320 training runs, 60 held-out runs, and 60 runs
reproducing the earlier milestone.

The scenario is the engine's default fire regime at a ten-year horizon. It is a **hypothetical
stress test, not a calibrated ecological projection**: the regime is not calibrated to a
historical fire record, and the public bundle ships none.

## 1. Stabilization

### 1.1 Pull requests reviewed and prepared

| Pull request | Capability | State |
| --- | --- | --- |
| [#1487](https://github.com/UBC-FRESH/ws4/pull/1487) | five named burned-area measures, run metadata, schedule conversion message | merged (see audit below) |
| [#1489](https://github.com/UBC-FRESH/ws4/pull/1489) | harvested volume from the compiled treatment and product definitions | merged (see audit below) |
| [#1490](https://github.com/UBC-FRESH/ws4/pull/1490) | documented FWI inputs for the fire-behaviour path | merged (see audit below) |
| [#1492](https://github.com/UBC-FRESH/ws4/pull/1492) | export of a realized cohort state as a compiled dataset | merged (see audit below) |
| [#1494](https://github.com/UBC-FRESH/ws4/pull/1494) | fire fuel cache keyed by frame content | merged (see audit below) |

The five PRs were merged after individual green CI, retaining dependency ancestry. The
final merged revision and execution-pin caveat are recorded in the editorial audit below.

### 1.2 Two defects found and fixed

**Harvested area overstated the area a treatment touched.** A harvest event reported the area of
the scheduled blocks. With compiled treatment definitions a harvest now applies only where the
track offers the treatment, and the event reports the area it scheduled, harvested, skipped, and
applied outside its compiled age window. On the TSA23 subset the reported harvested area fell
from 559.1 ha to 414.8 ha for the S1 schedule, which is the area the conventional replay also
reports as treated.

**The fire fuel cache could return stale fuel.** `FireProcess._fuel_values` cached fragment fuel
under `id(state.cohorts)`. A Python object id is reused after garbage collection, so the cache
could return the fuel of a frame that no longer existed; `ignitions()` skips every fragment whose
cached fuel is not positive, so a stale cache silently removed a year of fire. The same run at two
revisions that differ only in an event attribute reported 15,326 and 15,385 fire events, with the
divergent run igniting nothing in its first year. The cache is now keyed by the content of the
columns the aggregate reads, and a test edits a frame in place to show the cache follows its
content. A repeat of the affected run at the fixed revision reproduces its accounts and its event
digest exactly.

### 1.3 Verification script

`experiments/scripts/verify_milestone.py` now checks account semantics on every run rather than on
one run per lane and arm, and it fails when a required conventional replay is missing. Hiding a
replay makes the check report the missing arm and fail, which was verified.

### 1.4 Treatment eligibility and retention under disturbed states

Every harvest event now reports how much area it scheduled, harvested, skipped because the track
does not offer the treatment, and applied outside the compiled age window. The compiled window and
the retention value travel with each treatment definition. Neither the simulator nor the process
path reads retention, and every retention value in the TSA23 subset is 0, so retention semantics do
not affect this experiment. The age windows are honoured by the optimizer and not by either replay
path; that is a shared property of the two paths, and it is recorded in
`docs/reference/ecosystem-management.rst`.

### 1.5 Reproduction

The 60-run milestone was repeated at the pinned revision. Every account matches the previous set
except `harvest.area_ha_total`, which is the intended change, and one run in which the previous set
had lost a year of ignitions to the fuel-cache defect. All six protocol checks pass on the
reproduction.

## 1.6 Reproducibility gate

The runs were made at a pre-merge integration revision. The merged `main` carries the same tree,
so the runs stand and were not repeated.

| Item | Value |
| --- | --- |
| Execution revision | `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`, published as `UBC-FRESH/ws4` branch `e9d-hybrid-tested-20261215` |
| Merged revision | `0274027af77a5af7682bf6a4e516ed330139b18c`, the merge of pull request #1494 |
| Tree of both | `7bc9b3d3e429e4fc50fdad37f7055354d20ffeec` |
| Difference | `git diff --stat` between the two revisions is empty |
| Integrated CI | `CI` run 49658489832 and `Docs` run 49658489968, both `success` on the merged revision |

## 2. The decision experiment

### 2.1 Portfolio

`experiments/scripts/build_portfolio.py` built 16 candidates over four harvest levels (0.6, 0.8,
1.0 and 1.2 times the pilot decadal reference), two spatial regimes (open, and a 40 ha maximum
opening with a ten-year green-up under the repair strategy), and two optimizer starts (seeds 42
and 7). A candidate enters the portfolio only when a fresh conventional replay meets every decadal
target and its clear-cut schedule differs from every schedule already kept. All 16 candidates were
accepted. The manifest is `experiments/portfolio/portfolio.csv`.

### 2.2 Tapes

Training tapes are seeds 301 to 320 and held-out tapes are seeds 401 to 430. The sets are disjoint.
The same seed is used for every schedule inside a set.

### 2.3 H0 and H1 rankings

H0 ranks by the first-decade harvested volume of the conventional replay. H1 ranks by the mean
harvested volume over the 20 training tapes, with the lower-tail CVaR at alpha 0.2 as the
tie-break. Both objectives were frozen in `experiments/configs/e9d_hybrid.yaml` before any tape was
scored. The full table is `paper/results/e9d_ranking.csv`.

| Rank | H0 | H0 harvest (m3) | H1 | H1 mean (m3) | H1 CVaR (m3) |
| --- | --- | --- | --- | --- | --- |
| 1 | L120-open-s42 | 103,524 | L120-open-s42 | 57,848 | 50,425 |
| 2 | L120-spatial-s7 | 102,718 | L120-spatial-s42 | 48,783 | 44,223 |
| 3 | L120-open-s7 | 102,484 | L120-spatial-s7 | 41,105 | 35,426 |
| 4 | L120-spatial-s42 | 102,334 | L100-spatial-s7 | 41,002 | 34,758 |
| 5 | L100-open-s42 | 90,797 | L120-open-s7 | 40,710 | 33,694 |

- **The two rankings select the same schedule**, `L120-open-s42`.
- 14 of the 16 schedules change rank. The rank correlation is 0.91.
- The largest moves under H1 are `L080-open-s7` up three places and `L100-open-s7` down four.
- The process regime realizes about 44 percent of the conventional harvest on average.

### 2.4 Common random numbers

`experiments/scripts/verify_crn.py` compares two schedules at the same seed instead of assuming
that identical seeds imply equivalent scenarios. It was run over ten training tapes (301 to 310),
150 schedule pairs:

- **The draws are common.** Severity is identical on every fragment both schedules burned in the
  same year, in every pair, with a maximum difference of 0.0.
- **The ignition opportunity is not identical.** A schedule that harvests a block leaves its
  fragments fuelless, and the fire process does not ignite a fuelless fragment. Of 23,231
  ignitions, 22,973 were shared and 258 were drawn by only one schedule, about 1.1 percent.

The checked shared-severity draws agree; the schedules may legitimately differ in ignition
opportunity because realized fuel changes. This diagnostic does not prove the cause of every
unmatched ignition or agreement of every random draw. The table is
`paper/results/e9d_crn_check.csv`.

### 2.5 Held-out comparison

Because H0 and H1 selected the same schedule, the frozen rule compares the top two H1 schedules,
`L120-open-s42` and `L120-spatial-s42`, on the 30 held-out tapes. The comparison is paired by
seed. The table is `paper/results/e9d_heldout_comparison.csv`.

| Outcome | Mean difference | Standard error | Tapes favouring the H1 top |
| --- | --- | --- | --- |
| Harvested volume (m3) | +9,412.6 | 850.3 | 29 of 30 |
| Final live biomass (t) | +2,834.1 | 2,243.8 | 20 of 30 |
| Burned footprint (ha) | +20.3 | 24.7 | 16 of 30 |
| Target attainment | 0.0 | 0.0 | 0 of 30 |

The ordering of the two H1 finalists is supported on held-out tapes: the first-ranked schedule harvests about 9,400 m3
more than the second, on 29 of 30 tapes, and the difference is more than ten standard errors. The
biomass mean difference is larger than one but less than two standard errors; the footprint
difference is less than one standard error. Neither schedule
attains the conventional decadal band on any held-out tape, which is what the disturbance regime
implies.

### 2.6 Portfolio spatial compliance and treatment eligibility

The portfolio manifest proves timber-band acceptance and schedule uniqueness. Two further checks
were made on the schedules the process path actually runs.

**Spatial rules after the clear-cut filter.** The optimizer satisfied the opening and green-up
rules on the schedule it produced, which also carries fuel-treatment rows. The rules were
recomputed on both versions of every candidate with an independent implementation that mirrors
`ws4/patch/constraints.py`; it agrees with the library functions on every candidate. Every
spatial-regime candidate has zero opening violations and zero green-up violations, both before and
after the filter, at a 40 ha maximum opening and a ten-year green-up. The open-regime candidates
were never constrained and carry violations as expected. The table is
`paper/results/e9d_portfolio_spatial_audit.csv`.

**Treatment area against the compiled definitions.** Every training run reports the area each
harvest scheduled, harvested, skipped because the track does not offer the treatment, and applied
outside the selected compiled age window. Across 320 training runs, 155,355.3 ha were scheduled,
112,568.38 ha were reported harvested, 42,786.9 ha were skipped (27.54% of scheduled), and
65,763.626 ha were outside the selected window (58.42% of reported harvested area; nonzero in
every run). Totals count run/treatment exposures, not unique forest hectares. Both replay paths
use the last row keyed by track/treatment, without age-aware selection. The diagnostic compares
age with that row only, not the union of all applicable windows. Thus it cannot establish the
fraction of genuinely ineligible harvest. See [WS4 #1439](https://github.com/UBC-FRESH/ws4/issues/1439#issuecomment-7757569898)
and `notes/handoff-e9d-treatment-eligibility.md`. Strict replay verification is a blocking gate
before TSA29 confirmation; current outcomes are permissive replay, not operational feasibility.

## 3. What the experiment shows

- The deterministic and the process-ensemble ranking select the same schedule on this portfolio, so
  the decision is unchanged.
- The process ensemble reorders the runners-up; the held-out comparison supports the ordering of its top two candidates only.
- Under this regime the realized harvest is about 44 percent of the conventional harvest, and the
  conventional band was not attained by the evaluated finalists on held-out tapes. The observed
  losses reflect the tested scenario and permissive treatment semantics; they do not prove infeasibility.
- The expanded severity check on ten tapes (150 schedule pairs) agrees on shared burned fragment-years. Different ignition sets
  are compatible with management-dependent fuel eligibility; this does not independently verify
  every random draw or prove the cause of every unmatched ignition.

## 4. Limitations

- The scenario is a hypothetical stress test. The regime is the engine's default and is not
  calibrated; the public bundle ships no historical fire-size sample.
- The portfolio is 16 schedules on one 1,000-block subset, with five seeds for the milestone and
  20 training tapes for the experiment. The plan allows up to 20 schedules and asks for 20 training
  tapes; this run uses 16 of the permitted 12--20 candidates.
- The held-out comparison covers two schedules, because H0 and H1 selected the same one.
- The runs were made on a pre-merge integration revision. If any of the five pull requests changes,
  the experiment has to be re-run.
- The raster fire-growth sources and the FBP stand curves cannot run on this instance: the
  compiled dataset carries neither a fragment raster nor an analysis-unit identifier.
- Nothing here is a claim about seed sensitivity of the optimizer; `ws4#1480` is still open and no
  greedy seeding was used.

## 5. Archive

| Artefact | Path |
| --- | --- |
| Frozen configuration | `experiments/configs/e9d_hybrid.yaml` |
| Portfolio | `experiments/portfolio/portfolio.csv` and the 16 schedules |
| Plans and records | `experiments/run_matrix_e9d_train.csv`, `experiments/run_matrix_e9d_train_recorded.csv`, `experiments/run_matrix_e9d_heldout.csv`, `experiments/run_matrix_e9d_heldout_recorded.csv`, `experiments/run_matrix_recorded.csv` |
| Per-run training outcomes | `paper/results/e9d_training_outcomes.csv`, 320 rows with the harvested volume, the ecological outcomes, the burned-area measures, the treatment areas, the tape, the schedule hash, and the software revision |
| Portfolio spatial audit | `paper/results/e9d_portfolio_spatial_audit.csv` |
| Ranking | `paper/results/e9d_ranking.csv` |
| Common-random-number check | `paper/results/e9d_crn_check.csv` |
| Held-out comparison | `paper/results/e9d_heldout_comparison.csv` |
| Milestone results and verification | `paper/results/milestone_results.csv`, `paper/results/verification_report.md` |
| Software pin | `experiments/instances.lock.yaml` |

## Handoff items completed

The merged-stack handoff asked for the following; each is now recorded here or in the lock.

| Item | Where |
| --- | --- |
| Reproducibility gate between the execution revision and merged `main` | section 1.6 and `experiments/instances.lock.yaml`; the execution revision is published as the branch `e9d-hybrid-tested-20261215` |
| Per-candidate, per-tape training outcomes | `paper/results/e9d_training_outcomes.csv`, 320 rows |
| Configuration freeze provenance | `experiments/configs/e9d_hybrid.yaml`, section "Freeze provenance" |
| Lane figures regenerated from the current trajectories | the twelve `paper/results/fig_<lane>_*.pdf` files |
| Stale fragment-label sentence and a direct metadata check | `experiments/scripts/verify_milestone.py` and its tests; the check now fails when the metadata fragment count disagrees with the dataset |
| Outside-window, skipped, and post-filter spatial compliance | section 2.6 and the two audit tables |
| Stronger common-random-number diagnostics | section 2.4, ten tapes and 150 pairs |
| Integrated WS4 CI and Docs | runs 49658489832 and 49658489968, both `success` on the merged revision |

## Computational cost

| Stage | Runs | Summed wall clock | Mean per run |
| --- | --- | --- | --- |
| Training | 320 | 7,436 s | 23.2 s |
| Held-out | 60 | 1,380 s | 23.0 s |
| Milestone reproduction | 60 | 2,524 s | 42.1 s |

The training and held-out runs were driven by six parallel workers; the summed wall clock is the
compute, not the elapsed time.

## Agent assistance

The experiment was executed by an AI coding agent in an OpenCode session on 2026-12-15. The agent
wrote the decision scripts in `experiments/scripts/`, ran every command recorded here, opened the
issues and pull requests listed above, and drafted this note. The scripts and results have not yet
been reviewed by a human co-author.


## 2026-12-15 editorial reconciliation and merge status

| WS4 PR | Merge commit |
| --- | --- |
| #1487 | `e6e746b0840562a23c1a1cf5442439df06ba9840` |
| #1489 | `f3325e60643369e7060e6675f703fb80ebf63c24` |
| #1490 | `aba6a3bc18f52ee8fdf040bc5671c210fe8be10d` |
| #1492 | `e153e63f645cdef29f204cd1735c0d5a99abef5a` |
| #1494 | `0274027af77a5af7682bf6a4e516ed330139b18c` |

The final `main` commit is `0274027af77a5af7682bf6a4e516ed330139b18c`; individual PR CI was green at the reviewed head SHAs.
Combined post-merge CI was pending at audit time. The experiment actually ran at the pinned local
integration commit `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`, which is not currently retrievable from GitHub (422).
Publication of the exact commit and tree comparison against `main` remain required. A merge is
not proof that code trees are identical. If the trees differ, rerun the affected experiments.

The editor recomputed the held-out means and standard errors from all 30 paired CSV rows and
checked 320 training and 60 held-out recorded rows. Spearman rank correlation is 0.911765;
the mean of candidate-specific realized/conventional harvest ratios is 0.437143. The held-out
mean harvests are 56,530.736 and 47,118.093 m3; empirical lower-tail means (lowest six of 30)
are 49,416.697 and 40,250.130 m3. The paired harvest difference is 9,412.644 (SE 850.269),
positive in 29 pairs. Biomass difference is 2,834.119 (SE 2,243.791), and footprint difference
20.285 (SE 24.686): a positive footprint difference is not a benefit. Both selections are
identical across H0 and H1, so no method advantage is demonstrated. The alternate held-out
comparison verifies two candidates, not the entire ordering. The portfolio builder checks
all three replayed timber bands and distinct schedules; it does not independently validate
post-filter spatial feasibility, so the manuscript does not claim that. The CRN diagnostic
checks severity on shared fragment-years at one seed, not every stochastic draw. Archive
per-candidate per-tape training outcomes and the pre-scoring configuration provenance before
final publication; ranking summaries and run records alone do not permit full independent
recalculation of H1 from the committed files. No independent model execution was performed.


## 2026-12-15 treatment eligibility gate (supersedes earlier interpretations)

The exact execution pin is public and the recorded tree hashes match (see lockfile and stabilization section); the editor compared all 18 changed source-file blobs. The archived training outcomes, post-filter spatial-rule audit and expanded CRN check supersede the earlier editorial requests above. Do not rerun solely for the merge. The new age-window correctness gate is independent of source reproducibility: the existing rankings are preserved as a permissive-replay demonstration, not operational validation. See `notes/handoff-e9d-treatment-eligibility.md` for the diagnostic, fix and paired re-evaluation protocol. ChatGPT (GPT-6.2) recalculated aggregate exposure totals from the archived CSV and inspected treatment semantics; no new WS4 runs. The author approved posting the issue finding and updating this branch; scientific sign-off remains outstanding.
