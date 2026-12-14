# WS4 evidence inventory

Status: living record
Date: 2026-12-12
Purpose: the facts about the WS4 software that the paper may rely on. Every fact below was read
from a command on the date above. Re-run the command before the fact is used in the manuscript,
and record the new date. Facts that are not here are not yet evidence.

## How to read this file

- `Verified` means a command produced the value on the date shown.
- `Uncertain` means the value could not be established, and the paper must not assume it.

## Repository facts

| Fact | Value | Verified by | Date |
| --- | --- | --- | --- |
| Repository | `UBC-FRESH/ws4`, visibility `public` | `gh api repos/UBC-FRESH/ws4` | 2026-12-12 |
| License | Apache-2.0 (`license.spdx_id`) | `gh api repos/UBC-FRESH/ws4` | 2026-12-12 |
| Default branch | `main` | `gh api repos/UBC-FRESH/ws4` | 2026-12-12 |
| Repository created | 2025-09-03 | `gh api repos/UBC-FRESH/ws4` | 2026-12-12 |
| Last push | 2026-11-28 | `gh api repos/UBC-FRESH/ws4` | 2026-12-12 |
| Oldest commit on `main` | 2026-10-13, `Initial commit: WS4 project skeleton` | `gh api "repos/UBC-FRESH/ws4/commits?sha=main&per_page=100&page=6"` | 2026-12-12 |
| Commits on `main` | more than 500 (six pages of 100) | `curl -sI https://api.github.com/repos/UBC-FRESH/ws4/commits?sha=main&per_page=100` | 2026-12-12 |
| Pre-rewrite branches on the remote | none | `gh api repos/UBC-FRESH/ws4/branches/backup-pre-rewrite-main` returns HTTP 404 | 2026-12-12 |

The local working clone of WS4 carries `backup-pre-rewrite-main` and `backup-pre-rewrite-feature`
branches. Neither exists on the remote, so the history before 2026-10-13 is not public. This matters
for the venue decision in `notes/adr/0001-venue-and-submission-window.md`.

## Releases and distribution

| Fact | Value | Verified by | Date |
| --- | --- | --- | --- |
| GitHub releases | `v0.1.0` (2026-10-15), `v0.2.0` (2026-10-26, latest), `ws4-v0.2.0-p14rc1` (2026-11-11, pre-release) | `gh release list --repo UBC-FRESH/ws4` | 2026-12-12 |
| Package index | `ws4` 0.2.0 is the only published release | `curl -s https://pypi.org/pypi/ws4/json` | 2026-12-12 |
| Documentation site | `https://ubc-fresh.github.io/ws4/` returns HTTP 200 | `curl -s -o /dev/null -w "%{http_code}" https://ubc-fresh.github.io/ws4/` | 2026-12-12 |
| Archive DOI | none found: no `.zenodo.json` in the repository root, and `CITATION.cff` carries no DOI | `gh api "repos/UBC-FRESH/ws4/contents/?ref=main"` | 2026-12-12 |

## Open-source practice signals

| Fact | Value | Verified by | Date |
| --- | --- | --- | --- |
| Community files on `main` | `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CITATION.cff` | `gh api "repos/UBC-FRESH/ws4/contents/?ref=main"` | 2026-12-12 |
| Continuous integration | `CI` and `Docs` workflows, both `active` | `gh api repos/UBC-FRESH/ws4/actions/workflows` | 2026-12-12 |
| Test suite | 250 entries under `tests/` | `gh api "repos/UBC-FRESH/ws4/contents/tests?ref=main"` | 2026-12-12 |
| Issues | 926 | `gh api "search/issues?q=repo:UBC-FRESH/ws4+type:issue&per_page=1"` | 2026-12-12 |
| Pull requests | 517 | `gh api "search/issues?q=repo:UBC-FRESH/ws4+type:pr&per_page=1"` | 2026-12-12 |
| Authors of the 100 most recent issues | 97 `gparadis`, 3 `cooperthom` | `gh api "search/issues?q=repo:UBC-FRESH/ws4+type:issue&per_page=100"` | 2026-12-12 |
| Contributors on `main` | 1 (`gparadis`) | `gh api "repos/UBC-FRESH/ws4/contributors?per_page=100"` | 2026-12-12 |

The issue and pull-request counts are high, but the authorship is almost entirely one account. A
reviewer will read that as strong process evidence and weak external-engagement evidence. P2.1
audits this, and P2.3 closes what can be closed.

## Research-use signals to inventory in P2.2

These are known to exist in the `UBC-FRESH` organisation and are candidates for the research impact
statement. None has been verified for the paper yet, and each needs a citable form before it is used.

- Public model instances that run WS4: `femic-tsa46-instance`, `femic-tsa47-instance`,
  `femic-tsa27-instance`, `femic-tsa48-instance`, `femic-northisland-instance`,
  `femic-afrf-gavinlake-instance`, `femic-afrf-knifecreek-instance`.
- Public portals and demos built on WS4: `fresh-woodlots`, `fresh-fire-studio`.
- Manuscripts in the organisation that use WS4, held in private repositories, together with a
  private reproducibility archive that accompanies one of them. These are separate research papers.
  The software paper must not report their results, and must not quote unpublished text from them.
  Their repository names are deliberately not listed here, because this repository is public; P2.2
  reads them from the organisation's repository listing and records what may be cited.

## Uncertain

- **When the repository became public.** The repository was created on 2025-09-03, but the visible
  history starts on 2026-10-13, and the Internet Archive holds no snapshot of the repository page for
  2026-01-01. The paper must not claim a public development history that begins before 2026-10-13
  unless new evidence appears.
- **Whether the 2026-10-13 start is a rewrite or a first publication.** Local branch names suggest a
  history rewrite. Only the maintainer can confirm what happened. This is an input to P1.1.
- **Coverage and test-suite health.** The counts above show that tests exist. They do not show that
  the suite passes or what it covers. P2.4 runs the suite and records the result.
