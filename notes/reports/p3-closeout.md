# Phase close-out report: P3 Manuscript

Phase: P3 Manuscript
Parent issue: #4
Pull request: #33, `feature/p3-manuscript` into `main`
Evidence head: `e1dbc53`, the head that the gate runs and the CI run below cover
Report commit: this commit. Its CI run is posted on the pull request.
Date: 2026-12-14
Status: queued for approval. Not merged.

## Recommendation

Approve these actions. The agent carries them out in this order, and reads back each result.

1. Squash-merge pull request #33, and delete the branch `feature/p3-manuscript`.
2. Close parent issue #4 with a closeout comment that cites the merge commit.
3. Launch P4 Internal review: create the branch `feature/p4-internal-review` from `main`, set the P4 status to `active` in `ROADMAP.md`, create the four child issues as sub-issues of #5, and start P4.1.

Settings changes, each with its exact command. Each one runs only after its own approval.

- None.

## 1. Objectives and acceptance

| Criterion | Evidence | Status |
| --- | --- | --- |
| The draft has the five mandatory sections, the metadata table, the abstract, and the keywords | `paper/paper.tex`: Motivation and significance, Software description, Illustrative examples, Impact, Conclusions; the C1 to C8 table; an 86-word abstract; keywords | met |
| Every assertion in the draft traces to a record in `notes/reference/` | The claim table in `paper/README.md` maps every claim to its record, and the records are `verification-run.md`, `impact-evidence.md`, `claim-basis.md`, and `ws4-venue-readiness.md` | met |
| The draft fits 4,000 words, six pages of main text, and six figures | About 2,100 words of main text, two figures, and a nine-page compile in which the main text occupies pages 3 to 8 | met |
| The illustrative example is reproducible from the repository | The reproduction check in `notes/reference/verification-run.md`: a fresh build and simulation produced all nine recorded rows with no mismatches | met |

## 2. Workflow compliance

- Parent issue before the branch: issue #4 existed from Phase 0, and the branch was created from `main` at `b576834`.
- Branch from `main`: the branch starts at the Phase 2 merge commit.
- Commit messages that start with task IDs: 3 of the 3 work commits, plus this report commit.
- Gates for each commit: section 3.
- Roadmap and changelog in step: `ROADMAP.md` and `CHANGE_LOG.md` changed in `96ac824`, `2e46524`, `e1dbc53`, and in this commit.
- Child issues closed with closeout evidence: #26 to #32, each with a closeout comment that names its commits and its verification.
- Approval gates: the maintainer directed the phase. No tag, release, visibility change, settings change, external account, or journal submission was made.

## 3. Gate evidence

`python scripts/dashboard.py` was run before every commit on this branch. Every run reported:

```text
lint GREEN, format GREEN, types GREEN, tests GREEN, validator GREEN, docs GREEN
OVERALL: GREEN. Every gate passed.
```

`python scripts/check_workflow.py` reported 0 errors and 2 warnings on the final head. The warnings
are the recommended files `CODE_OF_CONDUCT.md` and `CITATION.cff`, which do not exist.

The figure script `paper/make_figures.py` passes `ruff check` and `ruff format --check`.

## 4. CI evidence

| Run ID | Head commit | Conclusion | Notes |
| --- | --- | --- | --- |
| 49224840539 | `e1dbc53` | success | `CI` on pull request #33: Quality gates, Green dashboard summary, and Pre-commit parity |

## 5. Deviations

| Deviation | Cause | Remedy |
| --- | --- | --- |
| A claim about established commercial estate-modelling systems was removed | The systematic review does not name them, and the vendor documentation was not read | The sentence is gone, and `paper/README.md` records why. A claim without a record is cut |
| The WS3 quotation was read in a preprint | The published version is behind a paywall | The claim is attributed to the published version, and the limit is recorded in `paper/README.md` and in `notes/reference/impact-evidence.md` |
| The publisher's document class is not installed | The environment has no `elsarticle.cls` | It was generated from the CTAN package with `latex elsarticle.ins` and used through `TEXINPUTS`. The publisher's own template is applied again at submission |
| A LaTeX artifact was committed | The first compile wrote `paper.spl` into the repository | Removed, and LaTeX build artifacts are ignored |
| The manuscript was started during Phase 2 | The maintainer directed it | P3 owns the sections, and this phase finished them against the template |

## 6. Next phase

P4 Internal review has the paper reviewed by people who did not write it. Its tasks are P4.1 to P4.4,
its acceptance criteria are in `ROADMAP.md`, and its parent issue is #5. Four child issues are
created when the phase is activated.

The first task is P4.1, the check of the draft against the hard requirements in
`notes/reference/softwarex-requirements.md`. The two items that are already known to be open are the
funders in the acknowledgements and the author's confirmation of the CRediT roles.

The schedule from P1.5 puts P4 between 2027-03-29 and 2027-04-16.

## 7. Decision

- [x] Approved by the maintainer's direction to implement Phase 3 and to close it out.
- [ ] Approve with the changes stated here: <changes>.
