# Claim basis: the release the paper describes

Status: frozen for the draft
Date: 2026-12-14
Related: `notes/reference/verification-run.md`, `notes/reference/ws4-venue-readiness.md`

The paper describes one release. This note names it, so that every statement in the draft can be
checked against a frozen state of the software.

## The release

| Item | Value | Evidence |
| --- | --- | --- |
| Release | `v0.2.0` | `gh api repos/UBC-FRESH/ws4/git/ref/tags/v0.2.0` |
| Tag object | `0c34ae4727a8e1509dbbe0af8167439fb18fb17d` | The same |
| Commit behind the tag | `7ec919eedc2756241e60032963bdb48ff03af037` | `gh api repos/UBC-FRESH/ws4/git/tags/0c34ae47...` |
| Permanent link | `https://github.com/UBC-FRESH/ws4/tree/v0.2.0` | Resolves to the commit above |
| Release page | `https://github.com/UBC-FRESH/ws4/releases/tag/v0.2.0` | `gh release list --repo UBC-FRESH/ws4` |
| Package index | `ws4` 0.2.0 | `https://pypi.org/pypi/ws4/json` |
| Release date | 2026-10-26 | The release notes at the tag |

A later pre-release exists, `ws4-v0.2.0-p14rc1`, and the default branch has moved on since the tag.
The paper describes `v0.2.0`, which is the published release, and the illustrative example was run
against it.

## The feature set the paper may describe

Read from `RELEASE_NOTES.md` at the `v0.2.0` tag:

- A compiled dataset built from a ForestModelXML recipe and a fragment inventory, with a manifest and
  schema validation.
- An annual simulation engine with growth, succession, treatments, and block-level operability.
- A spatial subsystem: adjacency and topology, patch metrics, and core-area handling.
- A road and route subsystem: network access, haul cost, destination eligibility, and exclusive
  routing.
- An optimisation engine: weighted goal programming over a layered search stack, with a mixed-integer
  bound lane, constraint repair, and portfolio search.
- Accounts and reporting over fragments, blocks, groups, patches, and routes.
- A command-line interface, verified in `notes/reference/verification-run.md`.
- Optional extras for geospatial input, LiDAR products, carbon accounting, optimisation, and a web
  surface.

## The limits the paper must state

Read from the same release notes, and from the repository's own scope:

- No optimality guarantee and no allowable-annual-cut guarantee. The release notes state this
  explicitly.
- Hydrology response is screening-only, with no hydrologist review and no operational flood claim.
- The optional extras are optional: the core installs and runs without them.
- The paper reviews the command-line interface and the library, and mentions the web surface as
  optional.

## What happens if the release changes

The paper is written against `v0.2.0`. If the maintainer decides to describe a later release, this
note changes, the verification run is repeated against that release, and the illustrative example is
re-checked. Nothing else in the draft may move ahead of that decision.
