# ADR 0005: Licenses for the repository and the manuscript

Status: accepted on 2026-12-14, when the maintainer instructed the agent to finish Phase 1
Date: 2026-12-14
Issues: #16 (P1.4)

## Context

The repository became public on 2026-12-12 with no license file, so its contents were in the default
state of all rights reserved. The venue publishes under CC BY or CC BY-NC, so the manuscript needs a
license that matches what the journal will publish. The lab's other repositories are not consistent:
`UBC-FRESH/ws4` is Apache-2.0, and `UBC-FRESH/ubc-fresh-dev-workflow` is MIT.

## Decision

Accepted on 2026-12-14, when the maintainer instructed the agent to finish Phase 1. The maintainer
can reverse it by changing this status line and the files it names.

- The notes, scripts, and tests in this repository are licensed MIT, recorded in `LICENSE`. The
  copyright holder is the UBC FRESH Lab, which matches the lab's workflow repository.
- The manuscript under `paper/` is licensed CC BY 4.0, recorded in `LICENSE-paper.md`, which points
  at the canonical license text rather than copying the legal code into the repository.
- The software itself stays Apache-2.0 in `UBC-FRESH/ws4`. This decision does not touch it.

## Consequences

- The repository is no longer in the default all-rights-reserved state.
- The manuscript license matches the venue's CC BY option. If a funder requires CC BY-NC, the file
  changes and this ADR is amended.
- The README says which license covers what, so a reader does not have to guess.

## Alternatives considered

- **CC BY-NC for the manuscript**: the venue offers it, and some funders require it. Not chosen as
  the default because CC BY is the more reusable choice and the more commonly required one.
- **Apache-2.0 for this repository**: consistent with the software. Not chosen because this
  repository holds planning notes and small scripts rather than a library, and the lab's workflow
  repository already uses MIT for the same kind of content.
- **No license file**: rejected. A public repository without a license is all rights reserved, which
  is the least useful state for collaborators.

## Amendment (2026-12-28)

The maintainer directed the change of the original WS4 software licence to MIT, consistent
with WS3. This supersedes only the decision that WS4 stays Apache-2.0. The repository's
MIT licence and manuscript's CC BY 4.0 licence are unchanged. WS4's third-party material
and previously granted Apache-2.0 permissions retain their original terms. The evaluated
WS4 revision `0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9` retains its original Apache-2.0 licence.
The software change is recorded in [WS4 PR #1500](https://github.com/UBC-FRESH/ws4/pull/1500)
(commit `372f58add77981daec849f519e12db45f896bd04`). Merge the manuscript amendment only after the software change lands.
