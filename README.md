# WS4 Software Paper

Plan, write, and submit the software paper that announces WS4, the spatially explicit forest estate model from the UBC FRESH Lab. This repository holds the paper plan, the evidence base, and the working manuscript; the software itself lives in the UBC-FRESH/ws4 repository.

## Status

Phase 0 (bootstrap) is planned. `ROADMAP.md` lists the phases, and the GitHub issues carry the live status. `notes/paper-plan.md` is the plan behind the roadmap.

## What this repository is

- The plan of record for the paper: phases, tasks, and the decisions behind them.
- The evidence base: every fact the paper may rely on, with the command that produced it and the date.
- The working manuscript and the review log.

## What this repository is not

- It is not the software. WS4 lives in [UBC-FRESH/ws4](https://github.com/UBC-FRESH/ws4).
- It is not the submission repository. The venue requires the paper to be hosted together with the software, so the manuscript is synced into the WS4 repository at submission. See `notes/adr/0002-manuscript-location.md`.
- It is not a place for the lab's other manuscripts. This paper announces the software; it does not report research results.

## How this project works

This project follows the UBC-FRESH dev workflow. Work is planned as phases, tasks, and subtasks in `ROADMAP.md`, mirrored in GitHub issues, and recorded in `CHANGE_LOG.md`. The agent operating contract is in `AGENTS.md`. Read `AGENTS.md`, then `ROADMAP.md`, before you change anything.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m ruff check .
python -m pytest
sphinx-build -b html docs _build/html -W
python scripts/check_workflow.py
python scripts/dashboard.py
```

## Repository map

| Path | Purpose |
| --- | --- |
| `AGENTS.md` | Operating contract for coding agents |
| `ROADMAP.md` | Plan of record and issue tracker map |
| `CHANGE_LOG.md` | Dated narrative of changes |
| `notes/paper-plan.md` | The paper plan: claim, sections, schedule, risks, and open questions |
| `notes/adr/` | Decisions: the venue and submission window, and where the manuscript lives |
| `notes/reference/` | Facts with provenance: the WS4 evidence inventory and the venue requirements |
| `notes/reports/` | The close-out report for each phase |
| `docs/` | Documentation site |
| `scripts/check_workflow.py` | Workflow validator |
| `scripts/dashboard.py` | The green dashboard |
| `tests/` | pytest suite, including a check that the planning surfaces pass the validator |

## Related repositories

- [UBC-FRESH/ws4](https://github.com/UBC-FRESH/ws4): the software this paper announces.
- [UBC-FRESH/ubc-fresh-dev-workflow](https://github.com/UBC-FRESH/ubc-fresh-dev-workflow): the workflow this project was seeded from.

## License

- `LICENSE`: MIT, for the notes, the scripts, and the tests in this repository.
- `LICENSE-paper.md`: CC BY 4.0, for the manuscript under `paper/`.

The choice is recorded in `notes/adr/0005-licenses.md`, and it is `proposed` until the maintainer
confirms it. The software itself is not in this repository; `UBC-FRESH/ws4` is Apache-2.0.
