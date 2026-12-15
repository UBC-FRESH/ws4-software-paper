# Review log

Status: P4.4 record
Date: 2026-12-14
Draft reviewed: `paper/paper.tex` at the Phase 3 merge, commit `7696946`
Draft after revision: this branch
Related: `notes/review/template-check.md`, `notes/review/internal-review.md`,
`notes/review/fresh-eyes.md`, `notes/review/review-package.md`

Every finding from the three reviews, its decision, and where it was applied.

## Template and guide check

| # | Finding | Decision | Applied |
| --- | --- | --- | --- |
| T10 | No CRediT contribution statement | Accept | A statement was added after the conclusions, with the roles proposed in `notes/authorship.md` |
| T14 | No declaration of competing interest | Accept | A declaration was added. The author confirms it |
| T15 | No data availability statement | Accept | A statement was added, naming the repository and the tag that hold the example inputs |
| T19 | A reader cannot run the example from the listing alone | Accept | The example section now names `examples/synthetic/`, the `v0.2.0` tag, and the schedule header, and says the inputs are not in the published package |
| T20 | Commercial use and spin-offs are not addressed | Accept | A sentence was added: none is known to the author |
| T24 | The abstract uses "we" in a single-author paper | Accept | Changed to "The paper describes" |
| T12 | The funders are missing | Open | The author supplies them. No funding statement exists in the software repository |

## Internal review

| # | Finding | Decision | Applied |
| --- | --- | --- | --- |
| R1 | The download figures were dated to submission rather than to the record | Accept | The sentence now says the figures were read on 2026-12-14 and describes the preceding month, week, and day |
| R2 | "the paper states it plainly" is self-referential | Accept | The clause was removed |
| R3 | Three capability descriptions are sourced from the software's documentation, not from a run | Accept | They are now in the claim table in `paper/README.md`, with their source |
| R4 | The route sentence ended in an inference | Accept | The clause was removed, leaving what the subsystem does |
| R5 | The optimisation sentence ended in an inference from seed recording | Accept | The clause was removed |
| R6 | The paper describes a search engine that was never run | Accept | A sentence now says no search was run and that the paper makes no claim about search behaviour or performance |
| R7 | The example section does not say where the inputs are or what a schedule file looks like | Accept | Covered by T19 |

## Fresh-eyes walkthrough

| # | Finding | Decision | Applied |
| --- | --- | --- | --- |
| F1 | The paper does not say where the example inputs are | Accept | Covered by T19 |
| F2 | The paper does not state the schedule grammar | Accept | Covered by T19 |
| F3 | The published package does not ship the example inputs | Accept, in the software repository | Tracked as `UBC-FRESH/ws4#1472` |
| F4 | The README quick start cannot be run | Accept, in the software repository | Tracked as `UBC-FRESH/ws4#1471` |

## Claim check after the revision

Every number and every factual statement in the revised draft was checked against its record.

| Claim | Record | Result |
| --- | --- | --- |
| 700.0, 700.0, 712.5, 725.0, 340.0, 360.0, 380.0 | `notes/reference/verification-run.md` | Matches |
| Fourteen commands, nine Parquet tables, a manifest, and a valid dataset | The same record | Matches |
| The fresh run reproduces the recorded values | The reproduction check in the same record | Matches |
| 25 downloads in the preceding month, one in the week, none in the day, read on 2026-12-14 | `notes/reference/impact-evidence.md` | Matches |
| One star, no forks, 933 issues, four of them from accounts other than the maintainer | The same record | Matches |
| Seven public dependent repositories, five of them model instances for named estates | The same record | Matches |
| 23 studies from 2005 to 2024, mostly mixed-integer programming or GIS models, no independent validation | The review, read in its preprint | Matches |
| The WS3 paper names the WS4 prototype and describes post-hoc allocation | The WS3 paper, read in its preprint | Matches |
| The spatial, route, and optimisation subsystems exist as described | The WS4 scope note and release notes | Matches, as documentation rather than as a run |
| `v0.2.0`, commit `7ec919ee`, Apache-2.0, and the documentation site | `notes/reference/claim-basis.md` and `ws4-venue-readiness.md` | Matches |

Two statements in the revised draft are the author's to confirm rather than the agent's to verify:
the CRediT roles, and the declaration that there are no competing interests. Both are marked in
`paper/README.md`.

## Limits after the revision

- Abstract: 87 words, against "about 100".
- Main text: about 2,240 words, against 4,000.
- Figures: 2, against 6.
- Tables: 3, which the template excludes from the page count.
- Compile: ten pages in the `elsarticle` class, with the metadata table on page 2, the five sections
  across pages 3 to 9, and the references on page 10. The template asks that the word limit take
  priority over the page count, and the submission template may paginate differently.

## The rebuild, P4.5 to P4.9

The review found the draft below the standard of published SoftwareX papers, and the maintainer
directed a rebuild. The comparison is `notes/review/benchmark-comparison.md`, the plan is
`notes/manuscript-rebuild-plan.md`, and the outcome is recorded here.

| Task | Outcome |
| --- | --- |
| P4.5 | The two-fragment example is gone. Eight real instances were swept and recorded in `paper/instance_results.csv` and `paper/flow_series.csv`, with two results figures |
| P4.6 | Three search runs on TSA27 are recorded in `notes/reference/instance-inventory.md`, with a before-and-after figure. The paper states the two limits: a from-scratch search is slow, and the topology-aware operators were not exercised |
| P4.7 | The reference list holds 25 verified works, every one cited, with two self-citations, against two self-citations out of two before |
| P4.8 | The prose leads with results. The abstract states the scale and the search result, the impact section cites the field's own review, and the sentences that described the paper are gone |
| P4.9 | The template check, the claim check, the figure script, and the compile were re-run on the rebuilt draft |

Measured before and after:

| Measure | Before | After |
| --- | --- | --- |
| Main text words | 2,240 | about 3,300 |
| References | 2 | 25 |
| Self-citations | 100 percent | 8 percent |
| Figures | 2 | 5 |
| Example | two fragments, 5 ha | eight real estates, 2.6 million fragments, 4.9 million hectares |
| Optimiser evidence | none | three runs, with the limits stated |

## Correction after the rebuild

The maintainer challenged the reported fragment count for TSA27. The challenge was correct, and the
check exposed two errors in the results table.

| Error | What the table said | What the data says |
| --- | --- | --- |
| The area column was the managed area, presented as the instance area | "51,454 ha" for TSA27 | The compiled dataset covers 216,217 ha, of which 51,454 ha are managed |
| The fragment count was the compiled dataset's count, presented as the instance's | "11,880 fragments" for TSA27 | The instance's own fragment inventory holds 8,144 polygons, and the compiled dataset holds 11,880 model fragments |

The sweep script now records compiled fragments, source polygons, dataset area, and managed area as
separate columns, the runs were repeated, and the table, the abstract, the results section, the
conclusions, and the inventory note were corrected. The paper now states that a compiled dataset can
hold more fragments than the inventory it was compiled from, and that dataset area and managed area
are different measures.

## Positioning against the 2024 review of spatial forest planning

The maintainer asked for a deep dive into Başkent, Borges, and Kašpar (2024), *Current Forestry
Reports* 10:299–321, and for WS4 to be positioned against it. The analysis is
`notes/reference/baskent2024-positioning.md`.

The review covers 2005 to 2023, finds exact techniques in 39 percent of the literature and heuristics
in 30 percent, and concludes that heuristics remain the practical choice for large real-world
problems. It names three drawbacks of exact techniques that WS4's design answers: resolution loss
when a problem is scaled down, a priori re-stratification that limits exploring alternative spatial
configurations, and the burden of pre-processing compilation. It names hybridising metaheuristics
with exact algorithms as a future direction, which is the shape of WS4's search stack, and road
networks among the operational constraints a model should carry, which WS4's route subsystem does.
Its text contains no occurrence of "software", "open source", or "platform", which is the space a
software paper occupies.

The manuscript now carries a paragraph in the motivation section, a citation in the software
description, three limits in the results section measured against the review's agenda, a sentence in
the impact section, and the reference. The paper claims the alignment and states the gaps: no
optimality gap, default parameters, a single-service objective, and no topology-aware moves.

## The spatial-rules correction

The maintainer challenged three limits in the results section and the fourth, which said the paper
had no topology-aware moves. The challenge was correct on all four.

| What the draft said | What is true |
| --- | --- |
| "We report no optimality gap" | Accurate, but stated as a limit rather than as what the run reports. The runs report penalties and violations; a bound would need the exact lane, which the paper does not use |
| "The runs used default parameters" | The parameters are recorded in the run manifest, so the run repeats. Not tuning them is not a defect |
| "A single-service objective" | The runs optimise a harvest band; the objective carries many accounts and targets, and the spatial run adds opening and green-up rules |
| "No topology-aware moves" | Wrong framing. Spatial structure enters the objective through accounts, targets, and state penalties; the topology-aware operators are an optional accelerator that ships disabled |

The topology-aware operators exist because a move that changes a patch-shaped set can reach
configurations that single-block moves reach slowly. They ship at weight zero because the simplest
design that works is the objective carrying the structure. The paper now says that, and the claim is
demonstrated: a topology was built from the instance's own geometry, and the search removed every
green-up violation and cut the violating area by 26 percent with plain moves.

## The exact lane and the seeding correction

Two more limits were removed, both by using the software rather than by describing it.

| What the draft said | What is true, and what was done |
| --- | --- |
| "We report penalties and violations, not a bound" | The exact lane exists and was run. On a 1,012-block subproblem of TSA27 it returns a proven optimum of 21,374,583 with 1,108 variables, and simulated annealing on the same dataset reaches 21,374,450. The paper now reports the comparison and the lane's own stated boundary |
| "A search from an empty schedule does not get far in a short run" | Not a limitation. The workflow is seed, then search: a starting schedule comes from the greedy seeder or from a schedule the user already has. The paper now says that |

Two seeded runs were made and are not reported, because they do not add up: with band targets the
seeded schedule holds 87 blocks over 416 hectares and the accounts report exactly the band maximum in
every decade. That is recorded in `notes/reference/instance-inventory.md` and raised as an issue in
the software repository.

## What is still open

- The human fresh-eyes test, which the agent cannot run.
- The author's own review and sign-off.
- The funders.
- The author's confirmation of the CRediT roles and the competing-interest declaration.


## P4.3 scientific positioning and evidence review (2026-12-14)

Revised the manuscript around fragment state, block decisions and landscape evaluation; added FSOS, Patchworks and spatial approximation predecessors; corrected penalty/feasibility, option-model and replay interpretations. Restored the documented small verification example and removed redundant even-flow figure. The proposed alternative venue and new experiments are recorded in `notes/review/scientific-redevelopment.md`. No new results or author sign-off. The SoftwareX ADR stays in force pending a decision.


## EMS retargeting (P4.3, 2026-12-14)

Maintainer approved EMS. ADR 0006 and the E0–E6 protocol supersede the short-note plan. Reviewed pinned public FEMIC external gitlinks and selected Gavin Lake, TSA27, TSA47 and TSA46 as core candidates; no artifact materialization or simulations executed. Manuscript is transitional; exact journal guide not accessible. Author review remains open.


## Instance and architecture correction (P4.3, 2026-12-14)

GBR excluded; TSA29/TSA23 primary/transfer, TSA27 pilot, Gavin Lake parity, northeast cohort and qualified portal instances scaling. E7 native fire and E8 deployment are essential; national stress optional. No simulations or direct portal availability confirmation.


## Unified landscape-process architecture (P4.3, 2026-12-14)

Inspected WS4 main at 884876971c3d5cf5116d8dab937063ea615500f7, ecosystem source and docs, and merged P144/P179/P185/P186/P199/P210 and dataset/fire bridge commits. The main narrative is convergence of forest estate scheduling and ecological process simulation. Added evidence audit and E9 protocol; revised LaTeX title, abstract, introduction and formulation. The annual executor and process search have narrower semantics than full estate optimization; risk overlay is separate. Historical numerical examples are not verification of current source. No new execution or human sign-off.


## E0/E9 milestone editorial reconciliation

Incorporated the corrected TSA23 pilot into abstract, methods/results, discussion, conclusion and data/AI statements. Used current CSVs and the verification report, checked source commit tree equality, and documented the discrepancy in the handoff's burned-area mean in the evidence note. Four passes, one pass with defect and one recorded account-semantics check; partial E0 and pilot E9 only. No scientific ranking, fire calibration, completed portfolio study or process-path harvest target claim. Existing historical conventional benchmarks retained as such. No simulations or local compilation. Author review outstanding.


## E9d-hybrid editorial review, 2026-12-15

- Recalculated 60 milestone rows, 16 ranking summaries, and 30 held-out pairs from committed CSVs at `4c26ccd7f7fb5735f13328812911542e6aa6b5e3`. Verified all five PR mergers and individual CI. The exact integration commit is not publicly retrievable yet; final tree equivalence and combined CI remain outstanding.
- Accept the identical H0/H1 choice as a null decision result. Report the fallback paired comparison, not an H1-versus-H0 improvement. Correct the S3 default-fire biomass row and actual harvested areas. Do not reuse stale trajectory figures. Correct the biomass-SE characterization, distinguish positive footprint differences from preference, and bound the CRN check to seed 301 and shared fragment-years.
- Timber band feasibility is demonstrated by portfolio acceptance; independent post-filter spatial feasibility is not. Treatment age windows and uncalibrated regimes remain limitations. The raw training outcome matrix and integration revision must be archived for final reproduction. No new simulations; author review outstanding.
