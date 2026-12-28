# WS4 Software Paper Roadmap

This roadmap is the plan of record and the issue tracker map for the WS4 software paper. Keep it in step with the GitHub issues, `CHANGE_LOG.md`, and `notes/`. `scripts/check_workflow.py` parses the phase headers, status lines, and checkboxes below, so keep their format.

Every phase starts as `planned`. Activate a phase only after its parent issue exists and the maintainer approves it.

The current venue is Environmental Modelling & Software (ADR 0006). The detailed experimental protocol is `notes/ems-simulation-plan.md`, and the section plan is `notes/section-plan.md`. Completed P0–P3 work below is historical; the new EMS evidence gates in active P4 supersede its SoftwareX-specific acceptance criteria.

The December 2026 WS4 software licence amendment is tracked in ADR 0005 and
`notes/reference/ws4-license-change-2026-12-28.md`; it does not alter the P4 evidence gates.

## Issue Tracker Map

| Phase | Parent issue | Branch | Status |
| --- | --- | --- | --- |
| P0 Bootstrap | #1 | `feature/p0-bootstrap` | complete |
| P1 Scope and design | #2 | `feature/p1-scope-design` | complete |
| P2 Evidence and readiness | #3 | `feature/p2-evidence-readiness` | complete |
| P3 Manuscript | #4 | `feature/p3-manuscript` | complete |
| P4 Internal review | #5 | `feature/p4-scientific-rebuild` | active |
| P5 Submission and review | #6 | `feature/p5-submission` | planned |
| P6 Publication and maintenance | #7 | `feature/p6-publication` | planned |

## Lifecycle Map

| Stage | Phases | Exit criteria |
| --- | --- | --- |
| Bootstrap | P0 | The plan of record, the notes, and the issue tree exist, and the dashboard is green |
| Scope and design | P1 | Venue, claims, authorship, license, and dates are decided and recorded |
| Evidence | P2 | Every claim the paper will make has a record, and every venue gap is closed or recorded |
| Write | P3 | A complete draft exists in the journal's template, with a traced claim for each assertion |
| Review | P4 | The template check, the fresh-eyes install, and the co-author sign-off are recorded |
| Submit | P5 | The paper is submitted, the review is answered, and the tagged release matches the metadata table |
| Publish and maintain | P6 | The software cites the paper, the announcement is out, and the review cadence is set |

## Schedule

EMS submission is gated by E0–E6 and author sign-off, not the previous SoftwareX dates. E0 public data freeze and E1 verification precede pilot runs; confirmatory E2–E5 precede E6 archival, manuscript completion and review. The prior April 2027 target and fee assumptions are superseded. Reassess dates and publication funding after pilot evidence and current EMS guide review.

## Conventions

- A phase is `P<n>`. A task is `P<n>.<m>`. A subtask is a checklist item inside the task's issue body. Three levels at most.
- Status values are `planned`, `active`, `pr-open`, `complete`, and `deferred`.
- A phase becomes `complete` only after its pull request merges to `main` and its parent issue closes.
- Work inside `UBC-FRESH/ws4` follows that repository's own contract. This roadmap plans it; it does not authorise it.

## Phase 0: Bootstrap

Parent issue: #1
Branch: `feature/p0-bootstrap`
Status: complete

Goal: turn the seed into the plan of record for the WS4 software paper, and make the first pull request reviewable.

- [x] P0.1 Record the paper plan and the evidence base in `notes/` (#8)
  - [x] Write `notes/paper-plan.md` with the claim, the section plan, the schedule, and the risks
  - [x] Record the WS4 evidence inventory, with the command and the date for each fact
  - [x] Record the venue requirements that shape the plan
  - [x] Adapt `AGENTS.md`, `README.md`, and the docs page to this project
- [x] P0.2 Record the venue and manuscript-location decisions as ADRs (#9)
  - [x] Propose the venue and the submission window in `notes/adr/0001-venue-and-submission-window.md`
  - [x] Propose where the manuscript lives in `notes/adr/0002-manuscript-location.md`
  - [x] List the questions the maintainer must answer before either ADR is accepted
- [x] P0.3 Create the issue tree and activate Phase 0 (#10)
  - [x] Create a parent issue for every phase, with the full body the issue standard requires
  - [x] Create a child issue for each Phase 0 task and link it as a sub-issue of the parent
  - [x] Record the issue numbers here and set Phase 0 to `active`
- [x] P0.4 Confirm the green dashboard and queue the phase pull request (#11)
  - [x] Run `python scripts/dashboard.py` and record the result in `CHANGE_LOG.md`
  - [x] Validate every issue body with `python scripts/check_workflow.py --files`
  - [x] Open the pull request and write the close-out report in `notes/reports/`

Acceptance criteria:

- `ROADMAP.md` carries the whole plan, and every phase has a parent issue or an explicit `TBD`.
- The paper plan, the two ADRs, and the two reference notes exist and are linked from the roadmap.
- The dashboard is green on the head commit of the phase branch, and the result is in the changelog.
- The Phase 0 pull request is open with a close-out report, and it has not merged.

## Phase 1: Scope and design

Parent issue: #2
Branch: `feature/p1-scope-design`
Status: complete

Goal: confirm the details of the SoftwareX decision, and fix the scope, the authorship, the license, and the dates, so that the evidence and writing phases have a fixed target.

- [x] P1.1 Confirm the venue details and the submission window (#13)
  - [x] Confirm the Web of Science entry, the impact factor, and the CiteScore from the primary sources
  - [x] Confirm whether the publisher requires a declaration of generative AI use
  - [x] Confirm how the article processing charge is funded, including any institutional agreement
  - [x] Accept or amend ADR 0002 for the SoftwareX rules
  - [x] Record the submission window
- [x] P1.2 Write the section plan and the claim list against the SoftwareX template (#14)
  - [x] Map the five mandatory sections to the content each one needs
  - [x] Write the statement of need, which becomes the motivation and significance section
  - [x] Triage the related work, including the lab's 2026 review of forest harvesting operational planning tools
  - [x] List the claims the paper will not make
- [x] P1.3 Decide authorship and the acknowledgements (#15)
  - [x] Apply the lab's co-authorship guidelines, which the maintainer supplies
  - [x] Confirm that every co-author agrees to be listed
  - [x] Record the contributions in CRediT terms, and the acknowledgements
- [x] P1.4 Choose the manuscript license and the repository license (#16)
  - [x] Choose the license for the paper text, which the venue publishes under CC BY or CC BY-NC
  - [x] Choose the license for the notes and scripts in this repository
  - [x] Add the license files
- [x] P1.5 Set the target dates and the review cadence (#17)
  - [x] Set the submission window and the internal review date
  - [x] Record the dates here and in `notes/paper-plan.md`

Acceptance criteria:

- The venue details are confirmed from primary sources, and the submission window is recorded.
- The section plan names what each of the five mandatory sections contains, and the claim list is written.
- The author list is agreed in writing, with CRediT roles, and the acknowledgements are recorded.
- License files exist, and the dates in this roadmap match the plan note.

## Phase 2: Evidence and readiness

Parent issue: #3
Branch: `feature/p2-evidence-readiness`
Status: complete

Goal: assemble the evidence the impact section needs, and close every gap that would get the paper returned.

- [x] P2.1 Check WS4 against the SoftwareX hard requirements (#20)
  - [x] Confirm the repository is public, on GitHub, with a documented `README.md` and a licence file
  - [x] Confirm the licence file name the journal's fork expects
  - [x] Record every gap with the task that closes it
- [x] P2.2 Assemble the impact evidence set (#21)
  - [x] Inventory the public instances, portals, and manuscripts that use WS4
  - [x] Give each item a citable form: a DOI, a URL, or a repository reference
  - [x] Record how widespread the use is, inside and outside the intended user group
- [x] P2.3 Close the support and documentation gaps in WS4 (#22)
  - [x] Set a real support email in the package metadata, which the metadata table needs
  - [x] Check the installation instructions, the example usage, and the documentation link
  - [x] Open the issues in `UBC-FRESH/ws4` that close the remaining gaps
- [x] P2.4 Verify the functional and performance claims (#23)
  - [x] Install WS4 from a clean environment and run the documented example end to end
  - [x] Record the output of that run, which becomes the illustrative example
  - [x] Confirm each functional claim the paper will make, and re-measure or drop each performance number
- [x] P2.5 Freeze the claim basis for the release the paper describes (#24)
  - [x] Name the release and the commit that the paper describes
  - [x] Record the permanent GitHub link the metadata table needs
  - [x] Record the feature set and the limits that the paper states

Acceptance criteria:

- Every hard requirement of the venue has a recorded status with evidence.
- Every item in the impact evidence set is citable.
- The illustrative example runs end to end from a clean environment, and its output is recorded.
- The release the paper describes is named, with its commit and its permanent link.

## Phase 3: Manuscript

Parent issue: #4
Branch: `feature/p3-manuscript`
Status: complete

Goal: write the Original Software Publication in the journal's template, with every claim traced to a record.

- [x] P3.1 Draft the motivation and significance section (#26)
  - [x] Write the scientific background and the exact problems the software solves
  - [x] Describe the experimental setting, meaning how a user works with WS4
  - [x] Introduce the related work, citing the domain literature
- [x] P3.2 Draft the software description section (#27)
  - [x] Describe the architecture, with a pictorial overview
  - [x] Present the major functionalities
  - [x] Add the sample code snippets that help a reader
- [x] P3.3 Build the illustrative example (#28)
  - [x] Write up the example that P2.4 ran, with its recorded output
  - [x] Produce the figures the example needs
  - [x] Check that a reader can reproduce it from the repository
- [x] P3.4 Draft the impact section (#29)
  - [x] List the new research questions the software enables
  - [x] Show how it improves existing questions, citing publications that use it
  - [x] Record how widespread the use is, inside and outside the intended user group
- [x] P3.5 Draft the conclusions, the abstract, and the keywords (#30)
  - [x] Write the mandatory conclusions section
  - [x] Write the abstract of about 100 words, and the keywords
  - [x] Check the word count against the 4,000-word limit
- [x] P3.6 Complete the code metadata table and the reference list (#31)
  - [x] Fill the mandatory metadata table, including the support email and the documentation link
  - [x] Build the reference list and check the citation style
  - [x] Check that every reference is cited and every citation resolves
- [x] P3.7 Assemble the paper in the template (#32)
  - [x] Keep to six figures and six pages of main text
  - [x] Assemble the manuscript in the journal's template
  - [x] Check that the five sections and the metadata table are present

Acceptance criteria:

- The draft has the five mandatory sections, the metadata table, the abstract, and the keywords.
- Every assertion in the draft traces to a record in `notes/reference/`.
- The draft fits 4,000 words, six pages of main text, and six figures.
- The illustrative example is reproducible from the repository.

## Phase 4: Internal review

Parent issue: #5
Branch: `feature/p4-scientific-rebuild`
Status: active

Goal: complete the EMS research article evaluation and independent review. Prior SoftwareX rebuild tasks P4.5–P4.9 remain historical completed work, not sufficient for EMS.

- [x] P4.1 Check the draft against the journal's template and guide (#34)
  - [x] Walk the hard requirements in `notes/reference/softwarex-requirements.md` item by item
  - [x] Record the evidence for each item in `notes/`
  - [x] List the items that are not yet satisfied
- [ ] P4.2 Run a fresh-eyes install and usage test (#35)
  - [ ] Ask a colleague who is not an author to install WS4 and run the documented example
  - [ ] Record what confused them, in their words
  - [ ] Fix each problem in `UBC-FRESH/ws4`, or record why it stays
- [ ] P4.3 Run the co-author review (#36)
  - [x] Circulate the draft together with the evidence records
  - The remaining work is bounded by `notes/convergence-plan.md`: six tasks, three decisions, and a stop rule. The named change to treatment eligibility reopens the affected checks and experiments only.
  - [x] E0 Materialize and freeze public instances and WS4 version
    - [x] TSA23 transfer instance materialised and verified, and WS4 frozen at `88487697` (2026-12-15)
    - [x] TSA29 instance retrieved through the local FEMIC DataLad hierarchy, verified against its annex keys, and qualified on a nested subset (2026-12-17)
    - Deferred: reference, pilot, flagship and scale instances, and the public TSR crosswalk
  - [x] E1 Verify fragment/block accounting, incremental evaluation and reference models
    - [x] Managed-part intersection of eligibility and operability on the tested execution paths (UBC-FRESH/ws4#1498/#1499, merged; independent conventional and fire-off replay verification recorded in `notes/reference/block-eligibility-corrected-evidence.md`)
    - [x] Age-aware treatment semantics in the simulator, the chain helpers, the native kernel, the optimizer paths and the process path, with the optimizer prediction verified against an independent strict full replay (ws4 pull request #1495; 2026-12-17)
  - [x] E9 Verify unified stochastic ecosystem execution and process-conditioned decisions within the bounded two-landscape experiment
    - [x] First stage of the hybrid workflow on the TSA23 pilot subset: three conventional schedules transferred and evaluated on five seeds, with the six protocol checks (2026-12-15)
    - [x] Process-path accounting and fire inputs: named burned-area measures, harvested volume from the compiled treatment and product definitions, documented FWI inputs for the fire-behaviour path, and a restart export from a realized state (ws4 pull requests #1487, #1489, #1490, #1492; 2026-12-15)
    - [x] TSA23 pilot portfolio under the permissive policy: 16 schedules, 20 training tapes, H0/H1 ranking and 30 paired held-out tapes (2026-12-15; H0 and H1 select the same schedule)
    - [x] Historical partial-block TSA23 portfolio: 16 candidates, all admissible under an independent strict replay, with predicted and realized spatial rules agreeing (2026-12-17)
    - [x] T1 Rank the corrected TSA23 portfolio and evaluate the selection on fresh tapes 501-530 (#44)
    - [x] T2 TSA29 confirmation on the nested subset, tapes 601-620 and 701-730 (#45)
    - [x] Replaced both partial-block portfolios and dependent results using managed-part eligibility and unchanged inputs; 31 admissible schedules, 841 process simulations, independent replay and secondary fixed-policy holdout comparison recorded.
  - [ ] E6 Archive reproducible results and rebuild the EMS manuscript
    - [x] T3 Consolidate the corrected evidence in `notes/reference/e9d-corrected-evidence.md` (#46)
    - [x] T4 Manuscript update sheet from the historical evidence (#47)
    - [ ] Rebuilt scientific manuscript and figures; final compiled-PDF editorial pass, journal highlights and graphical abstract prepared on `feature/p4-ems-final-editorial`. Funding confirmed; author approval, final declarations, external access and independent usage test remain. See `notes/reports/p4-ems-final-editorial-2026-12-24.md`.
  - [x] T5 Merge decision on ws4 pull request #1495 (#48)
  - [ ] T6 Author sign-off and submission package (#49)
  - Deferred by the convergence plan, with the consequence recorded there: E2 alternative partitions, E3 paired spatial trade-offs, E4/E5 search-quality and scaling benchmarks, E7 raster fire growth, E8 portal audit, lanes L1 and L2, and the additional instances
  - [ ] Collect the comments in one place
  - [ ] Record the decision for each comment
- [x] P4.4 Revise the manuscript and record the review log (#37)
  - [x] Apply the accepted changes
  - [x] Re-run the claim check after the revision
  - [x] Record the review log in `notes/`
- [x] P4.5 Replace the illustrative example with real instances (#39)
  - [x] Script a sweep over instances that span the size range, and record fragments, area, standing volume, target and achieved harvest, scheduled blocks, horizon, and wall clock
  - [x] Produce a results table across the instances
  - [x] Produce two results figures, and reduce or remove the synthetic example
- [x] P4.6 Show the optimiser on a real instance (#40)
  - [x] Build target and weight files for at least one instance
  - [x] Run `ws4 optimize` and record the objective, the constraints, the spatial accounts, and the schedule it produced
  - [x] If a search cannot be run here, narrow the claim in the paper to what the evidence supports
- [x] P4.7 Rebuild the reference list (#41)
  - [x] Collect 25 to 30 references across estate modelling, spatial harvest scheduling, optimisation methods, comparable tools, dependencies, and data sources
  - [x] Verify every reference through Crossref
  - [x] Cite every reference in the text, and measure the self-citation share
- [x] P4.8 Rewrite the prose to the benchmark standard (#42)
  - [x] Lead with what the software does and achieves, and cut sentences that describe the paper
  - [x] Put the number and its source in every claim
  - [x] Add a comparison against the alternatives a reader would weigh, and make the impact section evidence-led
- [x] P4.9 Re-run the checks after the rebuild (#43)
  - [x] Re-run the template and guide check
  - [x] Re-run the claim check against the records
  - [x] Re-run the figure script and the compile with the publisher's class

Acceptance criteria:

- Every template requirement has evidence, and the unsatisfied items are listed with a reason.
- The fresh-eyes test is recorded, and its findings are fixed or explicitly accepted.
- Every co-author has signed off on the revised draft.
- The revised EMS draft traces every claim to a record and meets current venue requirements; all E0–E6 gates in the protocol are passed or limitations explicitly accepted.

## Phase 5: Submission and review

Parent issue: #6
Branch: `feature/p5-submission`
Status: planned

Goal: submit the paper, answer the review, and record the acceptance.

- [ ] P5.1 Prepare the submission package
  - [ ] Re-read the guide for authors and record the date
  - [ ] Assemble the manuscript, the figures, and any supplementary video
  - [ ] Write the cover letter and the declarations the guide requires
- [ ] P5.2 Submit the paper
  - [ ] Submit through the journal's submission system
  - [ ] Record the submission number and the handling editor
  - [ ] Post a progress comment on the parent issue
- [ ] P5.3 Respond to the review
  - [ ] Answer each reviewer question within the journal's response window
  - [ ] Make the requested changes in this repository
  - [ ] Record the review thread
- [ ] P5.4 Confirm and archive the release the paper describes
  - [ ] Tag the release in `UBC-FRESH/ws4`
  - [ ] Record the permanent link in the code availability statement
  - [ ] Deposit an archive copy and record the DOI, if the maintainer approves it
- [ ] P5.5 Record the acceptance and close the review
  - [ ] Record the acceptance and the paper DOI
  - [ ] Archive the review thread in `notes/`
  - [ ] Close the review

Acceptance criteria:

- The submission package matches the guide, and the submission is recorded.
- Every reviewer question is answered, and every requested change is made or declined with a reason.
- The archived release and its permanent link match the code availability statement.
- The acceptance and the paper DOI are recorded in `notes/`.

## Phase 6: Publication and maintenance

Parent issue: #7
Branch: `feature/p6-publication`
Status: planned

Goal: make the published paper discoverable from the software, announce it, and keep the record current.

- [ ] P6.1 Update the WS4 citation metadata and documentation
  - [ ] Add the paper DOI to the citation metadata in `UBC-FRESH/ws4`
  - [ ] Add the paper to the documentation's citation page
  - [ ] Check that the released metadata matches the published paper
- [ ] P6.2 Announce the paper through the lab's channels
  - [ ] Draft the announcement from the paper's own abstract
  - [ ] Post it through the channels the maintainer approves
  - [ ] Record where it was posted
- [ ] P6.3 Set the post-publication review cadence
  - [ ] Record the review cadence in `notes/`
  - [ ] Record the first review
  - [ ] Triage the ideas that arrived with the announcement

Acceptance criteria:

- The software repository cites the published paper, and the metadata matches.
- The announcement is posted, and the channels are recorded.
- The review cadence is set, and the first review is recorded.

## Detailed Next Steps Notes

1. P4.3 E9d: merged-stack archive handoff completed on TSA23 subset; execution pin published and training outcomes archived. **Blocking next step:** `notes/handoff-e9d-treatment-eligibility.md` (WS4 #1439/#1442). Resolve age-aware treatment selection, verify strict replay, and repeat affected TSA23 runs before TSA29 confirmation. E0 and E9 remain open. Materialize remaining TSR-grounded instances and complete TSR crosswalk; freeze confirmatory revision after verification.
2. P4.3 E1/E9: address process burned-area, metadata, FBP/FWI and schedule-interface issues (#1481–#1484), confirm common outcome semantics and existing reference regressions; greedy-seeding issue #1480 remains open. Cohort-area fix #1485 merged, current corrected pilot results are pinned.
3. P4.3 E2–E5: pilot, freeze confirmatory settings, run paired comparisons (TSA29 primary, TSA23 transfer), controlled scaling, E7 native fire, E9 central ecosystem/process decision evaluation and E8 deployment audit; archive failures and independent replays.
4. P4.3 E6: build maps, trade-offs, results and discussion from archived data; re-read EMS guide, obtain fresh-eyes test and author approval.
5. Close P4 only after evidence gates; do not merge or submit without approval.
