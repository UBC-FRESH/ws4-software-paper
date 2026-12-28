# WS4 Software Paper

Plan, evaluate, write, and submit the Environmental Modelling & Software research article introducing WS4, the spatially explicit forest estate model from the UBC FRESH Lab. This repository holds the paper plan, the evidence base, and the working manuscript; the software itself lives in the UBC-FRESH/ws4 repository.

## Status

Phase 4 is active; EMS is the accepted target (ADR 0006). `notes/ems-simulation-plan.md` specifies the new FEMIC-based experiments. `ROADMAP.md` and issue #36 track execution.

## What this repository is

- The plan of record for the paper: phases, tasks, and the decisions behind them.
- The evidence base: every fact the paper may rely on, with the command that produced it and the date.
- The working manuscript and the review log.

## What this repository is not

- It is not the software. WS4 lives in [UBC-FRESH/ws4](https://github.com/UBC-FRESH/ws4).
- It is not the WS4 or FEMIC software repository. Submit the manuscript from here with pinned code/data links (ADR 0002 and 0006).
- It is not a place for the lab's other manuscripts. This paper reports its own new computational experiments, not results from separate manuscripts.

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

The choice is recorded in `notes/adr/0005-licenses.md` and was accepted by the maintainer.
The original WS4 software in [UBC-FRESH/ws4](https://github.com/UBC-FRESH/ws4) is MIT-licensed
from the December 2026 licence change; historical revisions retain their original terms.
