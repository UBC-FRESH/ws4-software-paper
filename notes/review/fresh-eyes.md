# Fresh-eyes install and usage test

Status: P4.2 record; the human test is outstanding
Date: 2026-12-14
Related: `notes/reference/verification-run.md`, `notes/review/template-check.md`

This note holds three things: the protocol for the human test, the walkthrough the agent ran in its
place, and the findings from both.

## 1. The protocol for the human test

The maintainer hands this to a colleague who is not an author. The colleague needs a Linux machine,
Python 3.11 or newer, and about twenty minutes. They should not read the paper's evidence records,
and they should not be coached.

1. Read the illustrative example section of the manuscript, and nothing else.
2. Create a virtual environment and install the package the paper names.
3. Run the five commands in the paper's listing, exactly as written.
4. Compare the account values with the two tables in the paper.
5. Write down, in their own words, every point where they had to guess, search, or read something
   the paper did not name.

The record to keep is their written list, unedited, plus the terminal output of every command that
failed.

## 2. The walkthrough the agent ran

The agent cannot ask a colleague, so it ran the protocol on itself, in a fresh virtual environment,
following only the paper's listing. This is a documentation walkthrough, not a fresh-eyes test: the
agent wrote the paper, so it cannot be surprised by it. What it can show is where the paper's
instructions stop.

| Step | Command as the paper gives it | Result |
| --- | --- | --- |
| 1 | `pip install ws4==0.2.0` | Works |
| 2 | `ws4 build --xml recipe.xml --fragments fragments.csv --out build/compiled` | Fails: `Invalid value for '--xml': path 'recipe.xml' does not exist.` |
| 3 | `ws4 validate --dataset build/compiled` | Not reached |
| 4 | `ws4 simulate --dataset build/compiled --schedule schedule.csv --years 3 --out out/sim` | Fails after the inputs are fetched: `Invalid value for '--schedule': path 'schedule.csv' does not exist.` |
| 5 | `ws4 report --run out/sim` | Not reached |

After the two failures the agent found the inputs by searching the repository, fetched them from the
`v0.2.0` tag, learned the schedule grammar from `ws4 simulate --help`, and completed the run. The
completed run is the one recorded in `notes/reference/verification-run.md`.

## 3. Findings

| # | Finding | Where it belongs | Disposition |
| --- | --- | --- | --- |
| F1 | The paper does not say where the example inputs are. They are in the repository under `examples/synthetic/`, not in the published package | The paper | Fixed in P4.4: the example section names the path and the tag |
| F2 | The paper does not state the schedule grammar, or that an empty schedule is a header-only file | The paper | Fixed in P4.4: the example section states the header and shows the two schedules |
| F3 | The published package does not ship the example inputs | `UBC-FRESH/ws4` | Tracked as `UBC-FRESH/ws4#1472` |
| F4 | The README quick start cannot be run: placeholder paths, a source install, and no pointer to the examples | `UBC-FRESH/ws4` | Tracked as `UBC-FRESH/ws4#1471` |

## 4. What is outstanding

The human fresh-eyes test has not been run. The agent cannot ask a colleague, and a walkthrough by
the author of the paper is not a substitute for it. This task stays open until the maintainer runs
the protocol with someone who is not an author and records their list.

Until then, the findings above are the only evidence about a first-time reader, and they are
evidence about the instructions rather than about the reader.
