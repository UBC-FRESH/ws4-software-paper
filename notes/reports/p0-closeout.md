# Phase close-out report: P0 Bootstrap

Phase: P0 Bootstrap
Parent issue: #1
Pull request: #12, `feature/p0-bootstrap` into `main`
Evidence head: `3996f40`, the head that the gate runs and the CI runs below cover
Report commit: this commit. Its CI run is posted on pull request #12.
Date: 2026-12-12
Status: queued for approval. Not merged.

## Recommendation

Approve these actions. The agent carries them out in this order, and reads back each result.

1. Squash-merge pull request #12, and delete the branch `feature/p0-bootstrap`.
2. Close parent issue #1 with a closeout comment that cites the merge commit.
3. Launch P1 Scope and design: create the branch `feature/p1-scope-design` from `main`, set the P1 status to `active` in `ROADMAP.md`, create the five child issues as sub-issues of #2, and start P1.1.

Settings changes. Both were approved by the maintainer on 2026-12-12, and both have been carried out.

- Repository visibility is `public`:

  ```bash
  gh repo edit UBC-FRESH/ws4-software-paper --visibility public
  ```

- GitHub Pages is enabled, with the workflow build type, at
  `https://ubc-fresh.github.io/ws4-software-paper/`:

  ```bash
  gh api -X POST repos/UBC-FRESH/ws4-software-paper/pages -f build_type=workflow
  ```

  Evidence: the `Docs` run 49017203765 was re-run and concluded success, with the build and deploy
  jobs both green, and the site returns HTTP 200.

## 1. Objectives and acceptance

| Criterion | Evidence | Status |
| --- | --- | --- |
| `ROADMAP.md` carries the whole plan, and every phase has a parent issue or an explicit `TBD` | Parent issues #1 to #7; tracker map and phase sections in `ROADMAP.md`; `python scripts/check_workflow.py` reports 0 errors | met |
| The paper plan, the two ADRs, and the two reference notes exist and are linked from the roadmap | `notes/paper-plan.md`, `notes/adr/0001-venue-and-submission-window.md`, `notes/adr/0002-manuscript-location.md`, `notes/reference/ws4-evidence-inventory.md`, `notes/reference/joss-requirements.md`; links in the roadmap preamble and in `README.md` | met |
| The dashboard is green on the head commit of the phase branch, and the result is in `CHANGE_LOG.md` | `python scripts/dashboard.py` before each commit: six gates green, overall GREEN; `CHANGE_LOG.md` entry for 2026-12-12 | met |
| The Phase 0 pull request is open with a close-out report, and it has not merged | Pull request #12, state OPEN; this report | met |

## 2. Workflow compliance

- Parent issue before the branch: parent issues #1 to #7 were created before `feature/p0-bootstrap` was created.
- Branch from `main`: the branch starts at `7ad5401`, the initial seed commit on `main`.
- Commit messages that start with task IDs: 6 of the 6 work commits, plus this report commit.
- Gates for each commit: section 3.
- Roadmap and changelog in step: `ROADMAP.md` changed in `7b16ad6`, `ca7df9d`, and `cf49864`; `CHANGE_LOG.md` changed in `6f826ea` and in this commit.
- Child issues closed with closeout evidence: #8, #9, and #10 are closed with closeout comments; #11 closes with its closeout comment after this report is committed.
- Approval gates: creating the repository was requested explicitly by the maintainer. Issues, branch, commits, push, and the pull request are inside the active phase. No tag, release, visibility change, settings change, branch protection change, external account, or journal submission was made.

## 3. Gate evidence

`python scripts/dashboard.py` was run before each commit on `feature/p0-bootstrap`. Every run reported:

```text
lint GREEN, format GREEN, types GREEN, tests GREEN, validator GREEN, docs GREEN
OVERALL: GREEN. Every gate passed.
```

The validator also reports three warnings, for the recommended files `LICENSE`, `CODE_OF_CONDUCT.md`, and `CITATION.cff`. Warnings do not fail the gate.

Every issue body was validated with `python scripts/check_workflow.py --files tmp/issues/*.md` before it was posted, and every run reported 0 errors and 0 warnings.

## 4. CI evidence

| Run ID | Head commit | Conclusion | Notes |
| --- | --- | --- | --- |
| 49017203625 | `7ad5401` | success | `CI` on the push to `main`: Quality gates, Green dashboard summary, and Pre-commit parity |
| 49017203765 | `7ad5401` | failure, then success | `Docs` on the push to `main`: the first run failed in the deploy job with HTTP 404, "Ensure GitHub Pages has been enabled". After Pages was enabled, the re-run concluded success |
| 49017786185 | `6f826ea` | success | `CI` on pull request #12: Quality gates, Green dashboard summary, and Pre-commit parity |
| 49018059968 | `68a13c6` | success | `CI` on pull request #12, after the close-out report was added |
| 49018182641 | `d0c3cd6` | success | `CI` on pull request #12, after the phase status moved to `pr-open` |
| 49018309940 | `885bb7f` | success | `CI` on pull request #12, after the report revision |
| 49019706240 | `6f523a3` | success | `CI` on pull request #12, after the private repository names were removed |
| 49020339190 | `30d701b` | success | `CI` on pull request #12, after the venue evidence and ADR 0003 |
| 49020361662 | `36fa312` | success | `CI` on pull request #12, after the editor checkpoints were untracked |
| 49020481701 | `1fb8af9` | success | `CI` on pull request #12, after the report revision |
| 49021163278 | `6f35ff6` | success | `CI` on pull request #12, after the verified SoftwareX requirements |
| 49211123062 | `3996f40` | success | `CI` on pull request #12, after the SoftwareX venue decision and the plan alignment |

## 5. Deviations

| Deviation | Cause | Remedy |
| --- | --- | --- |
| P0.1 grew to cover the seed adaptation | No Phase 0 task owned `AGENTS.md`, `README.md`, and the docs page, and the issue tree was already created | The scope change is recorded as a comment on #8, and as a fourth subtask in `ROADMAP.md` |
| The `Docs` workflow was red on `main` | GitHub Pages was not enabled, so the deploy job could not create a deployment | Fixed after the maintainer approved the settings change: run 49017203765 was re-run and concluded success |
| The repository was made public before a license was chosen | The maintainer approved making it public so that GitHub Pages could be enabled | Recorded here. The repository has no license file, so the default is all rights reserved. The next-step note in `ROADMAP.md` asks P1.4 to add the license now rather than at the end of the phase |
| ADR 0001 was superseded on the day it was written | The maintainer questioned the venue, and the alternatives named in ADR 0001 had not been checked against any source | `notes/reference/venue-comparison.md` records the evidence, and `notes/adr/0003-target-venue.md` replaces the proposal. ADR 0001 is kept as the record |
| Private repository names were removed from the evidence inventory | The repository became public | The names are no longer listed in `notes/reference/ws4-evidence-inventory.md`; P2.2 reads them from the organisation's repository listing |
| The validator reports three recommended-file warnings | `LICENSE`, `CODE_OF_CONDUCT.md`, and `CITATION.cff` do not exist yet | The license decision is task P1.4. The other two files remain open, and this report records them rather than creating them |

## 6. Next phase

P1 Scope and design confirms the venue details and fixes the scope, the authorship, the license, and the dates. Its tasks are P1.1 to P1.5, its acceptance criteria are in `ROADMAP.md`, and its parent issue is #2. Five child issues are created when the phase is activated.

The venue is decided. On 2026-12-14 the maintainer chose SoftwareX, recorded in `notes/adr/0004-softwarex-venue.md`, which supersedes ADR 0003. The plan note, the roadmap, the docs page, and the agent contract were aligned with that decision on the same day, during Phase 0's queued state, so P1 starts with the venue fixed.

What P1 still has to settle, each with the reason it is open:

- **Venue details**: the Web of Science entry, the impact factor, and the CiteScore from the primary sources, because the aggregator figures disagree.
- **Generative AI declaration**: whether the publisher requires one, because the requirement was not found in the pages read.
- **Article processing charge**: how the USD 1,560 is funded, including any institutional agreement, because it was not read.
- **Manuscript location**: ADR 0002 is amended for the SoftwareX rules and stays `proposed` until the maintainer confirms it.
- **Authorship**: the maintainer supplies the lab's co-authorship guidelines, and every co-author confirms in writing. The guidelines were read later, on 2026-12-14, and the author list was decided then; see `notes/authorship.md`.
- **License**: the venue publishes under CC BY or CC BY-NC, and this repository has no license file yet.
- **Companion paper**: whether a domain methods paper follows later for the forestry audience.

## 7. Decision

- [ ] Approve as written.
- [ ] Approve with the changes stated here: <changes>.
