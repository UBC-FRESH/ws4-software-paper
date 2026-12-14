# Phase close-out report: P1 Scope and design

Phase: P1 Scope and design
Parent issue: #2
Pull request: #18, `feature/p1-scope-design` into `main`
Evidence head: `9e05fec`, the head that the gate runs and the CI runs below cover
Report commit: this commit. Its CI run is posted on the pull request.
Date: 2026-12-14
Status: queued for approval. Not merged.

## Recommendation

Approve these actions. The agent carries them out in this order, and reads back each result.

1. Squash-merge pull request #18, and delete the branch `feature/p1-scope-design`.
2. Close parent issue #2 with a closeout comment that cites the merge commit.
3. Launch P2 Evidence and readiness: create the branch `feature/p2-evidence-readiness` from `main`, set the P2 status to `active` in `ROADMAP.md`, create the five child issues as sub-issues of #3, and start P2.1.

Settings changes, each with its exact command. Each one runs only after its own approval.

- None.

## 1. Objectives and acceptance

| Criterion | Evidence | Status |
| --- | --- | --- |
| The venue details are confirmed from primary sources, and the submission window is recorded | `notes/reference/softwarex-requirements.md`: impact factor 1.9 and CiteScore 3.9 from the publisher's journal page; article processing charge USD 1,920 and handling times of 7, 43, and 98 days from the same page; the generative AI declaration requirement from the publisher's policy; the funding route from the UBC Library page and the CRKN eligible-titles file; the submission window recorded in its own section | met, with one limit: the Clarivate master-list record could not be read from this environment, and the publisher's stated impact factor implies Journal Citation Reports coverage |
| The section plan names what each of the five mandatory sections contains, and the claim list is written | `notes/section-plan.md`: the section map with source, evidence, task, and word budget; the statement of need; the related-work triage with a decision per comparator; the claims the paper will not make | met |
| The author list is agreed in writing, with CRediT roles, and the acknowledgements are recorded | `notes/authorship.md`: the guidelines cited and applied; the author list as stated by the maintainer; the four criteria applied with evidence; the CRediT proposal; the other-contributor check; the acknowledgements draft | met, with a stated limit: the funders, the permission to name two contributors, and the author's confirmation of the CRediT roles are carried to P3 and P5 |
| License files exist, and the dates in this roadmap match the plan note | `LICENSE`, `LICENSE-paper.md`, `notes/adr/0005-licenses.md`; the `Schedule` section here and the schedule table in `notes/paper-plan.md` carry the same dates | met |

## 2. Workflow compliance

- Parent issue before the branch: issue #2 existed from Phase 0, and the branch was created from `main` at `009c173`.
- Branch from `main`: the branch starts at the Phase 0 merge commit.
- Commit messages that start with task IDs: 9 of the 9 work commits.
- Gates for each commit: section 3.
- Roadmap and changelog in step: `ROADMAP.md` changed in `5b27f58`, `8fb5fcc`, `5f46d96`, `9e05fec`, and in this commit; `CHANGE_LOG.md` changed in `8fb5fcc`.
- Child issues closed with closeout evidence: #13, #14, #15, #16, and #17, each with a closeout comment that names its commit and its verification.
- Approval gates: the maintainer instructed the agent to finish Phase 1 on 2026-12-14. Two decisions were recorded as accepted on that instruction: ADR 0002 and ADR 0005. Both are reversible by a one-line change. No tag, release, visibility change, settings change, external account, or journal submission was made.

## 3. Gate evidence

`python scripts/dashboard.py` was run before every commit on this branch. Every run reported:

```text
lint GREEN, format GREEN, types GREEN, tests GREEN, validator GREEN, docs GREEN
OVERALL: GREEN. Every gate passed.
```

`python scripts/check_workflow.py` reported 0 errors and 2 warnings on the final head. The warnings are the recommended files `CODE_OF_CONDUCT.md` and `CITATION.cff`, which do not exist. The earlier `LICENSE` warning is gone, because P1.4 added the file.

Every issue body was validated with `python scripts/check_workflow.py --files` before it was posted.

## 4. CI evidence

| Run ID | Head commit | Conclusion | Notes |
| --- | --- | --- | --- |
| 49212418648 | `8fb5fcc` | success | `CI` on pull request #18: Quality gates, Green dashboard summary, and Pre-commit parity |
| 49212637793 | `4eb896b` | success | The same three jobs, after the submission window was recorded |
| 49214531772 | `5f46d96` | success | The same three jobs, after the guidelines were applied |
| 49215661364 | `9e05fec` | success | The same three jobs, after the decisions were recorded |

## 5. Deviations

| Deviation | Cause | Remedy |
| --- | --- | --- |
| The phase was worked while the pull request was a draft | The pull request was opened early so that CI would verify the branch while tasks were open | The pull request is marked ready before the merge |
| Two ADRs were accepted on the maintainer's instruction to finish the phase | ADR 0002 and ADR 0005 were `proposed`, and the phase could not close while they were open | Both record the basis and the date, and both are reversible by a one-line change |
| The agent reported that it could not read the co-authorship guidelines | The `read` tool rejects PDF input for this model, and the agent did not try a text extraction | The PDF was extracted with `pdftotext` on 2026-12-14, the guidelines were read in full, and the stale statements in `notes/paper-plan.md` and in the Phase 0 close-out report were corrected |
| The agent guessed two contributors' names from their account handles | The acknowledgements draft was written from handles | Corrected in the same change set: the names are placeholders, and the author supplies them |
| Issue-body checkboxes were not ticked by an earlier script | The script stopped at the blank line after `Subtasks:` | The script was fixed, and every body from #8 to #17 was re-posted and read back |
| The acknowledgements carry open inputs | No funding statement exists anywhere in `UBC-FRESH/ws4` | Recorded in `notes/authorship.md` and carried to P3; it does not block P2 |
| The other-contributor analysis was withdrawn | The maintainer decided on 2026-12-14 that the paper is his alone, with no other contributor listed or acknowledged | `notes/authorship.md` records the decision, and the earlier candidate analysis is removed |

## 6. Next phase

P2 Evidence and readiness assembles the evidence the impact section needs, and closes every gap that would get the paper returned. Its tasks are P2.1 to P2.5, its acceptance criteria are in `ROADMAP.md`, and its parent issue is #3. Five child issues are created when the phase is activated.

The first task to start is P2.1, the check of WS4 against the hard requirements in `notes/reference/softwarex-requirements.md`, because its result decides how much of P2.3 and P2.5 is real work. The known gap is the support email in the package metadata, which the mandatory metadata table needs.

The schedule from P1.5 puts P2 between 2026-12-22 and 2027-02-12.

## 7. Decision

- [x] Approved by the maintainer's instruction of 2026-12-14 to finish Phase 1.
- [ ] Approve with the changes stated here: <changes>.
