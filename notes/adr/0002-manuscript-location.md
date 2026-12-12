# ADR 0002: Where the manuscript lives

Status: proposed
Date: 2026-12-12
Issues: TBD (P1.1)

## Context

This repository exists to plan the paper and to hold its evidence. The venue requires the paper
files (`paper.md`, the bibliography, and any figures) to be hosted in a Git repository together with
the software, and allows a short-lived branch that is never merged, provided that the branch is
created from the default branch so that it carries the submitted source code.

So the submitted manuscript cannot live only here. Two shapes are possible: draft here and copy the
finished files into `UBC-FRESH/ws4` at submission, or work directly inside the WS4 repository from
the start.

## Decision

Proposed, pending the maintainer's confirmation in P1.1:

- Draft the manuscript in this repository, under `paper/`, together with the evidence records that
  back every claim.
- At submission, sync `paper.md`, the bibliography, and the figures into `UBC-FRESH/ws4` on a
  branch created from `main`, and submit that branch. Whether the branch is merged into `main` after
  acceptance is the maintainer's call.
- Keep this repository as the plan of record, the evidence base, and the review log. It does not
  become the submission repository.

## Consequences

- The manuscript and the software stay in step at submission, which is what the venue requires.
- Two copies of the paper exist during P5. The sync task (P5.1) must record the commit in each
  repository so that the submitted text is traceable.
- Writing the manuscript here keeps the paper's planning, evidence, and review artifacts out of the
  software repository until the paper is ready, which avoids half-finished paper files in a public
  package repository.
- Any change to the software that the paper describes must be made in `UBC-FRESH/ws4` under its own
  contract, not from this repository.

## Alternatives considered

- **Work inside `UBC-FRESH/ws4` from the start.** Rejected as the default: the paper's evidence,
  review log, and planning would sit in the software repository, and the planning work would be
  mixed with the software's own phase workflow.
- **Submit from this repository alone.** Rejected: it fails the venue's requirement that the paper be
  hosted together with the software.
