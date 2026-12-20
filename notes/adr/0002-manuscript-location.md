# ADR 0002: Where the manuscript lives

Status: accepted on 2026-12-14, when the maintainer instructed the agent to finish Phase 1
Date: 2026-12-12
Issues: #2 (P1)

## Context

This repository exists to plan the paper and to hold its evidence.

When this ADR was first written, the proposed venue was the Journal of Open Source Software, which
requires the paper files to be hosted in a Git repository together with the software. The maintainer
has since chosen SoftwareX (`notes/adr/0004-softwarex-venue.md`), which requires something
different: the software must be on GitHub, because the journal forks the repository, and the
manuscript must carry a metadata table with a permanent link to the code version. SoftwareX does
not require the paper itself to live in the software repository.

## Decision

Accepted. The decision was amended for the SoftwareX rules and then accepted on 2026-12-14, when
the maintainer instructed the agent to finish Phase 1. The maintainer can reverse it by changing
this status line and the two bullets below.

- Draft the manuscript in this repository, under `paper/`, in the journal's template, together with
  the evidence records that back every claim.
- Submit it from here. The mandatory code metadata table points at `UBC-FRESH/ws4` and at the named
  code version, so the software and the paper stay linked without a second copy of the manuscript.
- Keep this repository as the plan of record, the evidence base, and the review log.

## Consequences

- One copy of the manuscript exists, so there is no sync step and no risk of two versions drifting.
- The link between the paper and the software is the metadata table, so P2.5 must name the release
  and the commit that the paper describes before the table can be filled in.
- Writing the manuscript here keeps the paper's planning, evidence, and review artifacts out of the
  software repository, which avoids half-finished paper files in a public package repository.
- Any change to the software that the paper describes must be made in `UBC-FRESH/ws4` under its own
  contract, not from this repository.

## Alternatives considered

- **Work inside `UBC-FRESH/ws4` from the start.** Rejected as the default: the paper's evidence,
  review log, and planning would sit in the software repository, and the planning work would be
  mixed with the software's own phase workflow.
- **Keep a second copy of the manuscript inside `UBC-FRESH/ws4`.** This was the original proposal,
  and it was justified only by the JOSS hosting rule. With SoftwareX it adds a sync step and a drift
  risk for no benefit, so it is dropped unless the venue changes again.


## EMS amendment (2026-12-14)

ADR 0006 supersedes the SoftwareX venue rationale. The manuscript stays here; code and data availability statements link the pinned WS4 release, FEMIC instance revisions and research artifacts. No journal-specific fork or metadata-table requirement is assumed for EMS.
