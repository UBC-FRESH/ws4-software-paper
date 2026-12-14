# Phase close-out report: P2 Evidence and readiness

Phase: P2 Evidence and readiness
Parent issue: #3
Pull request: #25, `feature/p2-evidence-readiness` into `main`
Evidence head: `89e2ce6`, the head that the gate runs and the CI run below cover
Report commit: this commit. Its CI run is posted on the pull request.
Date: 2026-12-14
Status: queued for approval. Not merged.

## Recommendation

Approve these actions. The agent carries them out in this order, and reads back each result.

1. Squash-merge pull request #25, and delete the branch `feature/p2-evidence-readiness`.
2. Close parent issue #3 with a closeout comment that cites the merge commit.
3. Launch P3 Manuscript: create the branch `feature/p3-manuscript` from `main`, set the P3 status to `active` in `ROADMAP.md`, create the seven child issues as sub-issues of #4, and start P3.1.

Settings changes, each with its exact command. Each one runs only after its own approval.

- None in this repository. One change was made in `UBC-FRESH/ws4`, recorded in section 5.

## 1. Objectives and acceptance

| Criterion | Evidence | Status |
| --- | --- | --- |
| Every hard requirement of the venue has a recorded status with evidence | `notes/reference/ws4-venue-readiness.md`: eleven requirements, each with the command and the date; the licence file name checked against four repositories in the publisher's own organisation | met |
| Every item in the impact evidence set is citable | `notes/reference/impact-evidence.md`: seven public dependent repositories, each with its URL, and the spread of use with its source and date | met |
| The illustrative example runs end to end from a clean environment, and its output is recorded | `notes/reference/verification-run.md`: a fresh virtual environment, `pip install ws4==0.2.0`, then build, validate, simulate, and report; the run reproduced every documented value | met |
| The release the paper describes is named, with its commit and its permanent link | `notes/reference/claim-basis.md`: `v0.2.0`, tag `0c34ae47`, commit `7ec919ee`, permanent link, feature set, and stated limits | met |

## 2. Workflow compliance

- Parent issue before the branch: issue #3 existed from Phase 0, and the branch was created from `main` at `cb1bb76`.
- Branch from `main`: the branch starts at the Phase 1 merge commit and the authorship correction.
- Commit messages that start with task IDs: 3 of the 3 work commits, plus this report commit.
- Gates for each commit: section 3.
- Roadmap and changelog in step: `ROADMAP.md` and `CHANGE_LOG.md` changed in `d84a7a1`, `294810c`, `89e2ce6`, and in this commit.
- Child issues closed with closeout evidence: #20, #21, #22, #23, and #24, each with a closeout comment that names its commit and its verification.
- Approval gates: the maintainer directed the phase and then directed that the support email be set. No tag, release, visibility change, settings change, external account, or journal submission was made in this repository.

## 3. Gate evidence

`python scripts/dashboard.py` was run before every commit on this branch. Every run reported:

```text
lint GREEN, format GREEN, types GREEN, tests GREEN, validator GREEN, docs GREEN
OVERALL: GREEN. Every gate passed.
```

`python scripts/check_workflow.py` reported 0 errors and 2 warnings on the final head. The warnings
are the recommended files `CODE_OF_CONDUCT.md` and `CITATION.cff`, which do not exist.

Every issue body was validated with `python scripts/check_workflow.py --files` before it was posted.

## 4. CI evidence

| Run ID | Head commit | Conclusion | Notes |
| --- | --- | --- | --- |
| 49217579194 | `89e2ce6` | success | `CI` on pull request #25: Quality gates, Green dashboard summary, and Pre-commit parity |
| 49218065805 | `b90c502` | success | `CI` in `UBC-FRESH/ws4` on the support-email pull request: Notebook outputs, Quality gates, Green dashboard summary, Clean-checkout contract, and Pre-commit parity |

## 5. Deviations

| Deviation | Cause | Remedy |
| --- | --- | --- |
| The support email was changed in another repository | The change belongs to `UBC-FRESH/ws4` under its own contract | It was made there under that contract: issue #1457, branch `issue-1457-support-email`, pull request #1459, squash-merged as `80bb035`, with that repository's CI green on all five jobs. This project did not edit the software repository |
| The `v0.2.0` tag still carries the placeholder address | The fix landed on `main` after the tag | Recorded in `notes/reference/ws4-venue-readiness.md`. The paper names a current support contact, so it is not blocked. A tag that carries the address needs a new release, which needs its own approval |
| The manuscript draft was written during Phase 2 | The maintainer directed it | The draft is in `paper/`, and the roadmap records it as an early P3 deliverable. P3 still owns the seven section tasks |
| The repository's dashboard was not run locally for the software change | Its working tree is in the middle of the maintainer's own work on another branch | Its CI ran the same gates on the pull request and passed |
| A LaTeX log file was committed | The first compile attempt wrote into `paper/` | Removed in the same phase, and LaTeX build artifacts are now ignored |
| An empty commit was created and then dropped | A staging mistake | The branch history was rewritten with `--force-with-lease` before any review, so no review was disrupted |

## 6. Next phase

P3 Manuscript writes the Original Software Publication in the journal's template. Its tasks are P3.1
to P3.7, its acceptance criteria are in `ROADMAP.md`, and its parent issue is #4. Seven child issues
are created when the phase is activated.

A first draft already exists in `paper/paper.tex`, written during this phase at the maintainer's
direction. It carries the five mandatory sections, the code metadata table, the abstract, the
keywords, the generative AI declaration, and the references, at about 1,900 words against the
4,000-word limit. Four items are marked in the source: a sentence on the established commercial
estate-modelling systems, the architecture figure, the funders, and a citation to a published WS4
research manuscript once one exists.

The first task to start is P3.1, the motivation and significance section, because the statement of
need in `notes/section-plan.md` is its raw material.

The schedule from P1.5 puts P3 between 2027-02-15 and 2027-03-26.

## 7. Decision

- [x] Approved by the maintainer's direction to implement Phase 2 and to close it out.
- [ ] Approve with the changes stated here: <changes>.
