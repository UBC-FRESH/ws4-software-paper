# ADR 0001: Target venue and submission window for the WS4 software paper

Status: superseded by `notes/adr/0003-target-venue.md`
Date: 2026-12-12
Issues: TBD (P1.1)

Superseded on 2026-12-12, the day it was written. The maintainer questioned the venue, and the
alternatives named below had not been checked against any source. The evidence is now in
`notes/reference/venue-comparison.md`, and the replacement proposal is ADR 0003. The text below is
kept as the record of what was first proposed.

## Context

The paper announces WS4 as a software package. Two venue families fit: a short software paper in
the Journal of Open Source Software (JOSS), or a longer software paper in a domain journal such as
Environmental Modelling and Software. A third option is to post a preprint now and submit the
software paper later.

The binding constraint is the JOSS pre-review gate on public development history: the repository
must have been public for more than six months before submission, with active development across
that period, and the venue checks the distribution of commits. The evidence in
`notes/reference/ws4-evidence-inventory.md` shows that the oldest commit on `UBC-FRESH/ws4` `main`
is dated 2026-10-13, that the pre-rewrite branches are not on the remote, and that the repository
was created on 2025-09-03 with no archived snapshot for 2026-01-01. We therefore cannot show public
development before 2026-10-13. Six months after that date is 2027-04-13, so the earliest defensible
JOSS submission is the second half of April 2027, with a margin for the automated history checks.

The same evidence shows weak external engagement: one contributor on `main`, and almost every recent
issue opened by the maintainer. That is a risk under the open-source-practice gate and the
community-engagement signal, whichever venue is chosen.

## Decision

Proposed, pending the maintainer's confirmation in P1.1:

- Target JOSS as the primary venue, with a submission window that starts no earlier than
  2027-04-14 and a target of May 2027.
- Use the time before that window for the work the venue rewards anyway: continued public
  development in `UBC-FRESH/ws4`, a research-impact evidence set, a fresh-eyes install test, and a
  complete manuscript.
- Keep the domain-journal option open until P1.1 closes. If the maintainer wants an earlier
  announcement, post a preprint rather than rushing a JOSS submission that fails the history gate.

## Consequences

- The paper cannot be submitted in 2026. The plan in `ROADMAP.md` schedules P1 through P4 across
  the first four months of 2027, and P5 in the submission window.
- The evidence work in P2 becomes more valuable, not less: six more months of public development
  also means six more months of releases, issues, and pull requests to point at.
- If the maintainer confirms that the repository was public with visible history before 2026-10-13,
  this decision must be revisited with that evidence, because the window would move earlier.

## Alternatives considered

- **Submit to JOSS immediately.** Rejected: the six-month gate would very likely produce a desk
  rejection, and a rejection on those grounds is a "not yet" that costs a resubmission cycle.
- **Environmental Modelling and Software, or another domain journal, as the primary venue.** Kept as
  an option, not chosen as the default: it has no public-history gate and allows a longer paper, but
  it expects a research contribution beyond the software, and the WS4 research results are being
  written up in separate manuscripts.
- **Preprint now, JOSS later.** Compatible with the proposed decision. The venue treats a preprint as
  not a prior publication. P1.1 decides whether to add it.
