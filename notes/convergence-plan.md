# Convergence plan: finishing the EMS article

Date: 2026-12-17
Task: P4.3 (#36), parent #5, branch `feature/p4-scientific-rebuild`
Status: published; execution started

## Why this plan exists

The program has been re-opening its own gates. Each handoff produced a new correctness gate, each
gate a new re-run, and the roadmap's E-list kept growing, so no task ever reached a terminal
state. This plan fixes the scope, gives every remaining task an exit criterion, names the only
decisions that can block, and states the stop rule.

## Scope freeze: what the paper claims

1. **Treatment semantics.** WS4 resolves a compiled treatment against the age a fragment or cohort
   has before the event, and optimization and simulation use identical treatment, product,
   state-transition and spatial-accounting semantics (WS4 pull request #1495).
2. **Primary evidence, TSA23.** A conventional portfolio of 16 schedules, regenerated with the
   corrected optimizer and verified by an independent strict replay, ranked by a deterministic
   replay (H0) and by a process ensemble (H1), with an evaluation on fresh tapes.
3. **Confirmation, TSA29.** The same protocol on a topology-covered nested subset of the qualified
   public instance.
4. **Disturbance regime.** The engine's default fire regime, labelled a hypothetical stress test,
   never a calibrated projection.

## Deferred, with the consequence for the claims

| Deferred | Consequence |
| --- | --- |
| E2 alternative management partitions | the paper claims no partition comparison |
| E3 paired spatial trade-off experiments | the paper reports the constrained and unconstrained arms of the portfolio only |
| E4/E5 search-quality and scaling benchmarks | the paper claims no benchmark or scaling result |
| E7 raster fire growth | the paper claims no raster fire-growth result; the public instance ships no fragment raster |
| E8 public deployment and portal audit | the paper claims no portal reproducibility |
| Lanes L1 and L2 | not reported |
| Reference, pilot, flagship and scale instances, and the public TSR crosswalk | the paper reports TSA23 and TSA29 only |

These are limitations of the article, not open work. They are not reopened by any task below.

## Tasks

Each task closes when its exit criterion is met. A closed task creates no further task.

| Task | Work | Exit criterion |
| --- | --- | --- |
| T1 | Rank the corrected TSA23 portfolio over the original tapes, select by the frozen rule, and evaluate the selection on fresh tapes 501 to 530 | `paper/results/e9d_v3_ranking.csv`, `paper/results/e9d_v3_heldout_comparison.csv`, and a note committed |
| T2 | Verify the TSA29 portfolio's admissibility by independent strict replay, rank it over tapes 601 to 620, and confirm on tapes 701 to 730 | `paper/results/tsa29_admissibility.csv`, `tsa29_ranking.csv`, `tsa29_confirmation.csv`, and a note committed |
| T3 | Consolidate the evidence: final numbers, verification residuals, feasibility, rankings, cost, limitations | `notes/reference/e9d-corrected-evidence.md` committed |
| T4 | Prepare the manuscript update sheet: every number and claim to replace, with its verified source | `notes/reference/manuscript-update-sheet.md` is committed; the manuscript itself is edited by the author, because the standing instruction is not to rewrite it |
| T5 | Merge decision on WS4 pull request #1495 | the maintainer merges it, or records a decision; the paper cites the revision the evidence was made at |
| T6 | Author sign-off and submission package | Phase 4 closes and Phase 5 starts |

## Decisions that can block

| Decision | Owner | Consequence of no answer |
| --- | --- | --- |
| D1 Merge WS4 #1495 | maintainer | the paper cites the pre-merge commit and says so; nothing else changes |
| D2 Confirm this scope freeze | maintainer and author | the plan stands as written and the deferred items stay deferred |
| D3 Author sign-off | author | Phase 5 cannot start |

Nothing else blocks. No task waits on a new diagnostic, a new gate, or a new handoff.

Amendment 2026-12-17: T4 no longer edits the manuscript. The standing instruction is not to rewrite it, so T4 produces the update sheet and the edit belongs to the author, inside T6.

## Stop rule

When T1 to T6 are closed, the program stops. No gate, handoff, or re-run is created from a closed
task. A re-run happens only when a named input changes, and the change is recorded in
`experiments/instances.lock.yaml` before the run: the WS4 revision, a schedule, a tape set, or a
target. A question that does not change one of those does not start a run.

## Topology decision

The TSA29 topology covers 9,720 of the instance's 421,945 blocks. The confirmation runs on a
deterministic nested subset inside that coverage, which is enough for the claim in scope: the same
protocol on a second instance. Expanding the topology to the whole instance is not required for
any claim above and is not planned. If an estate-level claim is wanted later, that is a new task
with its own exit criterion and its own decision.

## What is already closed

- WS4 treatment semantics: age-aware resolution in the simulator, the chain helpers, the native
  kernel, the optimizer's factorized and Model II paths, and the process path; a whole-block
  policy available and unused; 2,741 tests; green CI on the draft pull request.
- Optimizer prediction agrees with an independent strict full replay: TSA23 residuals 0.0 for
  product and feature accounts and for the final state, areas 5.05e-06 ha; TSA29 subset residuals
  0.0 and 3.6e-06 ha under the strict, legacy and whole-block policies.
- The corrected TSA23 portfolio: 16 candidates, all admissible under an independent strict replay,
  with predicted and realized spatial rules agreeing.
- TSA29 inputs retrieved and verified, the instance qualified, and the confirmation protocol
  frozen.


## Correction to treatment eligibility and author-directed manuscript rebuild (2026-12-20)

The author's review comment on WS4 PR #1495 requires the XML-defined intersection of **all** constituent fragments' eligibility and operability at the time of treatment. The merged implementation and the completed T1/T2 simulations allowed partial-block treatment instead. This is a named change to the model formulation, not a new experiment; it triggers the stop-rule exception for a changed WS4 revision. The historical simulations are retained as preliminary partial-block evidence. WS4 #1498 and `notes/handoff-block-eligibility.md` specify correction, independent tests, both unchanged portfolio designs and the needed replacement runs. T1–T4 are complete only for the historical partial-block formulation; their scientific conclusions must be replaced with corrected results for the intended formulation. T5 remains a historical merge decision. T6 remains open. The author explicitly authorized the assistant to rebuild the complete manuscript on December 20, superseding the restriction on manuscript edits in T4. No deferred experiment is reopened. The only remaining computational work is the named eligibility correction and the affected comparisons, including the study landscape maps and inventory provenance needed to interpret them.

### Amendment 2026-12-24: managed part of the block

The interim #1499 revision (`4f712804`/`8a361218`) applied the intersection to every compiled
fragment row, including the unmanaged portion (retained area on a track with no treatments), and
reported an empty feasible set. The author corrected that reading: eligibility and operability
are based on the block's managed part; the unmanaged part has no eligible treatments by
definition and is outside the test. WS4 revision `6429f6df` (functional change `8295ebb9`)
implements the managed-part rule. The re-executed base-year audit and archived-schedule replay
in `notes/reference/block-eligibility-corrected-evidence.md` show nonempty feasibility (507
TSA23 and 251 TSA29 blocks operable for clear-cut at the base year); the interim empty-set
report is preserved in Git history as superseded. Replacement portfolio regeneration and
stochastic comparisons remain unexecuted.

The maintainer directly reaffirmed the managed-part semantics on 2026-12-24. Do not restore the all-fragment interpretation. The three open PR #1499 review findings must be addressed before regenerated portfolios and the prespecified stochastic evaluation proceed. They concern batch transition alignment, independent spatial checks and partial-period harvest totals. The empty-set audit and old partial-block stochastic comparisons are historical only. No deferred scope is reopened.
