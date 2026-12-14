# Change Log

Newest entries last. Each milestone gets a dated entry that matches the roadmap status and the GitHub issue comments.

## 2026-12-12

- Created WS4 Software Paper from the UBC-FRESH dev workflow seed. The agent contract, roadmap, docs skeleton, and validator came from the seed. Every phase is planned, and no parent issues exist yet.

## 2026-12-12

- P0.1 Recorded the paper plan in `notes/paper-plan.md`, the WS4 evidence inventory and the venue requirements in `notes/reference/`, and adapted `AGENTS.md`, `README.md`, and the docs page to this project. Commit `7b16ad6`. The task's scope grew to include the contract adaptation, and that change is recorded in a comment on issue #8.
- P0.2 Proposed `notes/adr/0001-venue-and-submission-window.md` and `notes/adr/0002-manuscript-location.md`. Both stay `proposed` until the maintainer decides in P1.1. Commit `ca7df9d`.
- P0.3 Created the issue tree: parent issues #1 to #7 for phases P0 to P6, and child issues #8 to #11 for the Phase 0 tasks, each linked as a sub-issue of #1. Recorded the numbers in `ROADMAP.md` and set Phase 0 to `active`. Commit `cf49864`.
- P0.4 Dashboard on the head commit of `feature/p0-bootstrap`: lint, format, types, tests, validator, and docs are green, and the overall verdict is GREEN. The validator reports three warnings, for the recommended files `LICENSE`, `CODE_OF_CONDUCT.md`, and `CITATION.cff`, which do not exist yet. The license is a P1.4 decision.
- P0.4 Made the repository public and enabled GitHub Pages, on the maintainer's approval. Before the flip, the names of private manuscript repositories were removed from `notes/reference/ws4-evidence-inventory.md`. The `Docs` run 49017203765 was re-run and concluded success, and `https://ubc-fresh.github.io/ws4-software-paper/` returns HTTP 200. The repository still has no license file, which is the P1.4 decision.
- P0.4 Recorded the venue evidence in `notes/reference/venue-comparison.md` after the maintainer questioned the first venue proposal, and superseded ADR 0001 with `notes/adr/0003-target-venue.md`. The recommendation is now a domain paper as the primary, with an optional short software paper as a companion. The plan note, the docs page, the roadmap, and the agent contract follow the venue rather than assume one.
- P0.4 Opened pull request #12 from `feature/p0-bootstrap` into `main`, and wrote the close-out report in `notes/reports/p0-closeout.md`. The report records one red CI job on `main`: the `Docs` workflow's deploy job fails because GitHub Pages is not enabled for this private repository. The report names the command that fixes it, and that command waits for the maintainer's approval. The pull request is queued and has not merged.

## 2026-12-14

- P1.1 The maintainer chose SoftwareX as the venue. `notes/adr/0004-softwarex-venue.md` records the decision and supersedes ADR 0003. ADR 0002 is amended for the SoftwareX rules and stays `proposed` until the maintainer confirms it.
- P1.1 Aligned the plan with the decision: `notes/paper-plan.md` carries the five mandatory sections, the code metadata table, the 4,000-word limit, and the impact evidence needs; `ROADMAP.md` rewrites P1 to P6 against the template; `docs/plan.rst` and `AGENTS.md` follow.
- The decision was made during Phase 0's queued state, so it is recorded now and P1.1's checkbox stays open until its remaining subtasks are done: the metrics from the primary sources, the generative AI declaration, the article processing charge funding, and the confirmation of ADR 0002.
