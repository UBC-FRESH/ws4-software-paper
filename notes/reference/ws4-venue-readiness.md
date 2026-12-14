# WS4 against the SoftwareX hard requirements

Status: living record
Date: 2026-12-14
Related: `notes/reference/softwarex-requirements.md`, `ROADMAP.md` (P2.1, P2.3)

Every row was read from a command on the date above. The release checked is `v0.2.0`, which is the
release the paper describes.

## Hard requirements

| Requirement | Status | Evidence | Date |
| --- | --- | --- | --- |
| Public repository on GitHub | Met | `gh api repos/UBC-FRESH/ws4` returns `visibility: public`, `html_url: https://github.com/UBC-FRESH/ws4` | 2026-12-14 |
| Well-documented `README.md` | Met | The file exists at `v0.2.0`, with the problem statement, the key invariants, and a quick start | 2026-12-14 |
| A licence file | Met | `LICENSE` at `v0.2.0`; `gh api repos/UBC-FRESH/ws4` returns `license.spdx_id: Apache-2.0` | 2026-12-14 |
| The licence file name the fork expects | Met | Four repositories in the publisher's `ElsevierSoftwareX` organisation were sampled: their licence files are `LICENCE.txt`, `LICENSE.txt`, `LICENSE-APACHE`, and `LICENSE`. The name `LICENSE` is therefore accepted in published forks | 2026-12-14 |
| Approved open-source licence | Met | Apache-2.0 | 2026-12-14 |
| Versioning system | Met | git, with tags `v0.1.0` and `v0.2.0` | 2026-12-14 |
| Permanent link to the code version | Met | `https://github.com/UBC-FRESH/ws4/tree/v0.2.0`, which resolves to commit `7ec919ee` | 2026-12-14 |
| Developer documentation link | Met | `https://ubc-fresh.github.io/ws4/` returns HTTP 200 | 2026-12-14 |
| Support email | **Gap** | `pyproject.toml` at `v0.2.0` carries `email = "noreply@example.org"` | 2026-12-14 |
| Open-source distribution with support material | Met | Published on PyPI as `ws4` 0.2.0, with a documentation site and an `examples/` directory | 2026-12-14 |
| At least one illustrative example | Met | The synthetic landscape runs end to end and reproduces its documented expected values; see `notes/reference/verification-run.md` | 2026-12-14 |
| Impact evidence | Met, with a stated limit | See `notes/reference/impact-evidence.md` | 2026-12-14 |

## The gaps, and the task that closes each one

| Gap | Task | State |
| --- | --- | --- |
| The support email in the package metadata is a placeholder | P2.3 | The maintainer supplied `gregory.paradis@ubc.ca` on 2026-12-14. The change belongs to `UBC-FRESH/ws4` under that repository's own contract, so it is tracked as [UBC-FRESH/ws4#1457](https://github.com/UBC-FRESH/ws4/issues/1457) rather than edited from this project |

## What was checked and found adequate

- **Installation instructions.** The release notes document `pip install .` for the core and name the
  optional extras `geo`, `lidar`, `carbon`, `opt`, and `web`. A clean install from PyPI works; see
  `notes/reference/verification-run.md`.
- **Example usage.** The repository ships `examples/` with notebooks, a synthetic landscape, and an
  estate fixture. The synthetic landscape is the example the paper uses.
- **Documentation link.** The documentation site is live.
- **Dependencies.** Declared in `pyproject.toml` at `v0.2.0`, with Python 3.11 or newer on Linux.

## Not checked

- The journal's fork behaviour itself. The paper is not submitted yet, so the fork has not happened.
- Whether the journal requires anything further at submission that the guide does not state in the
  pages read.
