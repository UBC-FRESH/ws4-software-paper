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
| Support email | Met on `main`; `v0.2.0` still carries the placeholder | `pyproject.toml` on `main` carries `email = "gregory.paradis@ubc.ca"` after [UBC-FRESH/ws4#1459](https://github.com/UBC-FRESH/ws4/pull/1459) | 2026-12-14 |
| Open-source distribution with support material | Met | Published on PyPI as `ws4` 0.2.0, with a documentation site and an `examples/` directory | 2026-12-14 |
| At least one illustrative example | Met | The synthetic landscape runs end to end and reproduces its documented expected values; see `notes/reference/verification-run.md` | 2026-12-14 |
| Impact evidence | Met, with a stated limit | See `notes/reference/impact-evidence.md` | 2026-12-14 |

## The gaps, and the task that closes each one

| Gap | Task | State |
| --- | --- | --- |
| None open | P2.3 closed | The support email change landed in `UBC-FRESH/ws4` on 2026-12-14 |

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

## The support email change

The maintainer supplied `gregory.paradis@ubc.ca` on 2026-12-14. The change was made in
`UBC-FRESH/ws4` under that repository's own workflow:

| Item | Value |
| --- | --- |
| Issue | [UBC-FRESH/ws4#1457](https://github.com/UBC-FRESH/ws4/issues/1457), closed by the pull request |
| Branch | `issue-1457-support-email`, the short-lived convention in that repository |
| Pull request | [UBC-FRESH/ws4#1459](https://github.com/UBC-FRESH/ws4/pull/1459), squash-merged as `80bb035` |
| Diff | `pyproject.toml` one line changed, `CHANGE_LOG.md` two lines added |
| Verification | The repository's own CI on the pull request head `b90c502`: Notebook outputs, Quality gates, Green dashboard summary, Clean-checkout contract, and Pre-commit parity, all successful |
| Result | `authors = [{name = "FRESH Lab", email = "gregory.paradis@ubc.ca"}]` on `main` |

One consequence is recorded here rather than hidden: the paper describes `v0.2.0`, and that tag still
carries the placeholder address. The fix is on `main` and will ship in the next release. The metadata
table in the paper names the support contact, which is a current contact rather than a property of
the tag, so the paper is not blocked. If the maintainer wants the tag itself to carry the address,
that is a new release, which needs its own approval.
