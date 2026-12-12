# WS4 Software Paper Roadmap

This roadmap is the plan of record and the issue tracker map for the WS4 software paper. Keep it in step with the GitHub issues, `CHANGE_LOG.md`, and `notes/`. `scripts/check_workflow.py` parses the phase headers, status lines, and checkboxes below, so keep their format.

Every phase starts as `planned` with `Parent issue: TBD`. Activate a phase only after its parent issue exists and the maintainer approves it.

The plan behind these phases is in `notes/paper-plan.md`. The venue decision is in `notes/adr/0003-target-venue.md`, with its evidence in `notes/reference/venue-comparison.md`, and the decision about where the manuscript lives is in `notes/adr/0002-manuscript-location.md`.

## Issue Tracker Map

| Phase | Parent issue | Branch | Status |
| --- | --- | --- | --- |
| P0 Bootstrap | #1 | `feature/p0-bootstrap` | pr-open |
| P1 Scope and design | #2 | `feature/p1-scope-design` | planned |
| P2 Evidence and readiness | #3 | `feature/p2-evidence-readiness` | planned |
| P3 Manuscript | #4 | `feature/p3-manuscript` | planned |
| P4 Internal review | #5 | `feature/p4-internal-review` | planned |
| P5 Submission and review | #6 | `feature/p5-submission` | planned |
| P6 Publication and maintenance | #7 | `feature/p6-publication` | planned |

## Lifecycle Map

| Stage | Phases | Exit criteria |
| --- | --- | --- |
| Bootstrap | P0 | The plan of record, the notes, and the issue tree exist, and the dashboard is green |
| Scope and design | P1 | Venue, claims, authorship, license, and dates are decided and recorded |
| Evidence | P2 | Every claim the paper will make has a record, and every venue gap is closed or recorded |
| Write | P3 | A complete draft exists with every required section and a traced claim for each assertion |
| Review | P4 | The checklist self-audit, the fresh-eyes install, and the co-author sign-off are recorded |
| Submit | P5 | The paper is submitted, the review is answered, and the archive DOI exists |
| Publish and maintain | P6 | The software cites the paper, the announcement is out, and the review cadence is set |

## Conventions

- A phase is `P<n>`. A task is `P<n>.<m>`. A subtask is a checklist item inside the task's issue body. Three levels at most.
- Status values are `planned`, `active`, `pr-open`, `complete`, and `deferred`.
- A phase becomes `complete` only after its pull request merges to `main` and its parent issue closes.
- Work inside `UBC-FRESH/ws4` follows that repository's own contract. This roadmap plans it; it does not authorise it.

## Phase 0: Bootstrap

Parent issue: #1
Branch: `feature/p0-bootstrap`
Status: pr-open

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
Status: planned

Goal: decide the venue, the claims, the authorship, the license, and the dates, so that the evidence and writing phases have a fixed target.

- [ ] P1.1 Confirm the venue and the submission window
  - [ ] Accept, amend, or reject ADR 0003 and ADR 0002, and amend ADR 0002 for the venue
  - [ ] Confirm the article type, the indexing, and the fees of the chosen venue from its own pages
  - [ ] If a JOSS paper stays in the plan, confirm what the public history of `UBC-FRESH/ws4` was before 2026-10-13
  - [ ] Record the earliest eligible submission date
- [ ] P1.2 Write the paper scope and the claim list
  - [ ] Write the statement of need in `notes/`
  - [ ] Triage the comparator set for the state-of-the-field section
  - [ ] List the claims the paper will not make
- [ ] P1.3 Decide authorship and the acknowledgements
  - [ ] Apply the lab's co-authorship guidelines, which the maintainer supplies
  - [ ] Confirm that every co-author agrees to be listed
  - [ ] Record the contributions and the acknowledgements
- [ ] P1.4 Choose the manuscript license and the repository license
  - [ ] Choose the license for the paper text
  - [ ] Choose the license for the notes and scripts in this repository
  - [ ] Add the license files
- [ ] P1.5 Set the target dates and the review cadence
  - [ ] Set the submission window and the internal review date
  - [ ] Record the dates here and in `notes/paper-plan.md`

Acceptance criteria:

- Both ADRs are accepted, and the earliest eligible submission date is recorded.
- The scope note names what the paper claims, what it omits, and the comparators it will discuss.
- The author list is agreed in writing, and the acknowledgements are recorded.
- License files exist, and the dates in this roadmap match the plan note.

## Phase 2: Evidence and readiness

Parent issue: #3
Branch: `feature/p2-evidence-readiness`
Status: planned

Goal: assemble the evidence the paper will cite, and close or record every gap that would fail the venue's pre-review.

- [ ] P2.1 Audit WS4 against the venue's pre-review gates and review checklist
  - [ ] Record the public-history and commit-distribution evidence
  - [ ] Record the open-source-practice indicators
  - [ ] List every gap with the task that closes it
- [ ] P2.2 Assemble the research-impact evidence set
  - [ ] Inventory the public instances, portals, and manuscripts that use WS4
  - [ ] Give each item a citable form: a DOI, a URL, or a repository reference
  - [ ] Write the evidence table that the impact statement will cite
- [ ] P2.3 Close the documentation and community-guideline gaps in WS4
  - [ ] Reconcile the description of WS4 with the released feature set
  - [ ] Check the installation instructions, the example usage, and the support statement
  - [ ] Open the issues in `UBC-FRESH/ws4` that close the remaining gaps
- [ ] P2.4 Verify the functional and performance claims
  - [ ] Install WS4 from a clean environment and run the documented example
  - [ ] Confirm each functional claim the paper will make
  - [ ] Re-measure or drop each performance number
- [ ] P2.5 Freeze the claim basis for the release the paper describes
  - [ ] Name the release and the commit that the paper describes
  - [ ] Record the feature set and the limits that the paper states
  - [ ] Record what changed since the previous release, and what the paper therefore omits

Acceptance criteria:

- Every venue gate and checklist item has a recorded status with evidence.
- Every item in the research-impact evidence set is citable.
- Every functional and performance claim in the draft has a verification record, or is removed.
- The release the paper describes is named, with its commit.

## Phase 3: Manuscript

Parent issue: #4
Branch: `feature/p3-manuscript`
Status: planned

Goal: write the paper to the sections that P1.2 writes for the venue chosen in P1.1, with every claim traced to a record.

- [ ] P3.1 Draft the summary and the statement of need
  - [ ] Write the summary for a non-specialist reader
  - [ ] Write the statement of need from the WS4 scope and architecture notes
  - [ ] Check both against the word budget
- [ ] P3.2 Draft the state-of-the-field section
  - [ ] Describe each comparator from the P1.2 triage
  - [ ] Write the build-versus-contribute justification
  - [ ] Cite every comparator
- [ ] P3.3 Draft the software design section
  - [ ] Draw the trade-offs from the WS4 architecture decision records
  - [ ] Explain fragment-level compilation and runtime block aggregation
  - [ ] Explain the compiled-dataset contract and the layered search stack
- [ ] P3.4 Draft the research impact statement
  - [ ] Write from the P2.2 evidence table
  - [ ] Separate realised impact from near-term significance
  - [ ] Cite every item
- [ ] P3.5 Write the AI usage disclosure and the acknowledgements
  - [ ] Write the disclosure from the running record of agent assistance
  - [ ] Name the tools and versions, where they were used, and the nature of the assistance
  - [ ] Write the acknowledgements from the P1.3 record
- [ ] P3.6 Assemble the figures, the references, and the bibliography
  - [ ] Produce the figures the paper needs, each from a recorded run
  - [ ] Build the bibliography and check the citation syntax
  - [ ] Check that every reference is cited and every citation resolves

Acceptance criteria:

- The draft has every section the venue requires, in the venue's order.
- Every assertion in the draft traces to a record in `notes/reference/`.
- The reference list is complete, and the citation syntax matches the venue's.
- The draft fits the word budget, with detail left in the WS4 documentation.

## Phase 4: Internal review

Parent issue: #5
Branch: `feature/p4-internal-review`
Status: planned

Goal: have the paper reviewed by people who did not write it, before it is submitted.

- [ ] P4.1 Run the checklist self-audit
  - [ ] Walk the venue's review checklist item by item
  - [ ] Record the evidence for each item in `notes/`
  - [ ] List the items that are not yet satisfied
- [ ] P4.2 Run a fresh-eyes install and usage test
  - [ ] Ask a colleague who is not an author to install WS4 and run the documented example
  - [ ] Record what confused them, in their words
  - [ ] Fix each problem in `UBC-FRESH/ws4`, or record why it stays
- [ ] P4.3 Run the co-author review
  - [ ] Circulate the draft together with the evidence records
  - [ ] Collect the comments in one place
  - [ ] Record the decision for each comment
- [ ] P4.4 Revise the manuscript and record the review log
  - [ ] Apply the accepted changes
  - [ ] Re-run the claim check after the revision
  - [ ] Record the review log in `notes/`

Acceptance criteria:

- Every checklist item has evidence, and the unsatisfied items are listed with a reason.
- The fresh-eyes test is recorded, and its findings are fixed or explicitly accepted.
- Every co-author has signed off on the revised draft.
- The revised draft still traces every claim to a record.

## Phase 5: Submission and review

Parent issue: #6
Branch: `feature/p5-submission`
Status: planned

Goal: submit the paper from the software repository, answer the review, and obtain the archive DOI.

- [ ] P5.1 Sync the manuscript into the WS4 repository
  - [ ] Create the submission branch from the WS4 default branch
  - [ ] Copy `paper.md`, the bibliography, and the figures
  - [ ] Record the commit in each repository
- [ ] P5.2 Submit the paper
  - [ ] Re-read the venue's requirements and record the date
  - [ ] Submit through the venue's submission form
  - [ ] Record the pre-review issue and the handling editor
- [ ] P5.3 Respond to the review
  - [ ] Answer each reviewer question within the venue's response window
  - [ ] Make the requested changes in the submission repository
  - [ ] Record the review thread
- [ ] P5.4 Make the tagged release and deposit the archive
  - [ ] Tag the release in `UBC-FRESH/ws4`
  - [ ] Deposit the tagged release with an archiving service and record the DOI
  - [ ] Post the version and the DOI in the review thread
- [ ] P5.5 Record the acceptance and close the review
  - [ ] Record the acceptance and the paper DOI
  - [ ] Archive the review thread in `notes/`
  - [ ] Close the review issue

Acceptance criteria:

- The submitted paper is hosted with the software, and both commits are recorded.
- Every reviewer question is answered, and every requested change is made or declined with a reason.
- The archive DOI exists for the tagged release, and it is posted in the review thread.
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
  - [ ] Draft the announcement from the paper's own summary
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

1. Create the parent issue for every phase and the child issues for Phase 0, then record their numbers here. This needs maintainer approval.
2. Activate Phase 0 by setting its parent issue number and its status to `active`, here and in the tracker map.
3. Answer the open questions in `notes/paper-plan.md`. The venue, the authorship, and the dates are the ones that block P1.
4. If a JOSS paper stays in the plan, confirm the public history of `UBC-FRESH/ws4` before 2026-10-13. The answer sets the earliest eligible submission date for that paper.
5. Choose the repository license. The repository is public and still has no license file, so P1.4 should not wait for the rest of the phase.
