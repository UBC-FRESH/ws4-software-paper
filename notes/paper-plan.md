# WS4 paper plan — EMS research article

Status: accepted venue and experimental direction; results pending
Date: 2026-12-14
Related: ROADMAP.md, notes/adr/0006-ems-venue.md, notes/ems-simulation-plan.md, notes/section-plan.md

## Contribution

Introduce WS4 as an open-source framework linking fragment-level forest development, block-level management decisions and landscape-level evaluation. Establish computational correctness, compare sequential allocation with direct and joint spatial planning, quantify management-unit resolution effects, and assess search and scaling. Distinguish finite spatial penalties from hard constraints, independent verification from reproducibility, and deterministic replay from optimisation. Do not claim a new spatial planning paradigm or superiority without evidence.

## Scope and audience

Environmental Modelling & Software research article for environmental modelling, forest planning and decision-support scientists. Reuse public FEMIC model instances and publish new experiment outputs; do not import other manuscripts. Fire, carbon and hydrology remain separate; road accounts conditional on verified public inputs. Prior SoftwareX draft and phase records are historical. No inherited 4,000-word/six-figure limits.

## Evidence and schedule

The protocol in notes/ems-simulation-plan.md is the plan of record for research questions, public instance pins, experiments E0–E6, comparators, controls, metrics, runs, archival and acceptance gates. Work is tracked under P4.3 (#36) on the active review branch. Complete E0 and E1 first, then pilot/freeze and execute E2–E5, E6 and independent review. Submission date and funding decisions follow readiness and current journal guidance. Do not merge or submit without explicit approval.

## Manuscript

Use notes/section-plan.md. Every factual claim must trace to an evidence record; retain existing results as labelled pilot evidence until reproduced on frozen inputs. The model release, exact dataset versions, licenses, commands, configuration, seeds, schedules, replay outputs and failure records are required. The manuscript stays under paper/; no code changes in WS4 or FEMIC under this task. Authorship, funding and declarations still require maintainer review.

## Revised instance and architecture direction

Exclude GBR TSA46/47. TSA29 primary, TSA23 transfer, TSA27 pilot, Gavin Lake parity, northeast cohort and qualified TSA portal release scaling. Native fire integration (E7) and public portal deployment (E8) are central. CLEWs motivates optional national-scale computational fixtures, not a national resource estimate. Separate application studies remain separate; see `notes/reference/application-ecosystem.md`.

## Primary methodological contribution (supersedes the narrower framing)

Unifying conventional deterministic spatial forest estate modelling with native stochastic landscape ecosystem process simulation is the paper's main research contribution. The compiled representation and schedule/target interfaces connect distinct execution paths; do not conflate process search with conventional optimizer or its account-multiplier overlay. E9 is essential, with E7 fire integration as a concrete process case. See `notes/reference/unified-architecture-evidence.md` and `notes/ems-simulation-plan.md`. The audited current WS4 source pin differs from historical v0.2.0; freeze the release before new experiments.

## Hybrid workflow contribution

Coexistence is the enabling design; composability is the scientific value. The primary workflow generates spatial schedules with the conventional optimizer and evaluates/ranks them using native stochastic process ensembles from the same compiled dataset. E9 adds a controlled handoff audit to distinguish translation discrepancies from structural model differences. Process search refinement, process-informed surrogate/target iteration, and rolling-horizon adaptation are conditional on supported state and objective bridges, not assumed implemented. The paper should quantify decision value and interoperability costs rather than assert zero translation noise.

## Conventional model reference evidence

C5 is the primary restricted Patchworks differential verification benchmark, with a substantial pre-existing campaign; E1c calls for targeted current-release regression, not rebuilding the campaign. Public fixtures/Gavin Lake and FEMIC experiments preserve public reproducibility. See `notes/reference/c5-patchworks-verification.md`. No redistribution of proprietary vendor materials.
