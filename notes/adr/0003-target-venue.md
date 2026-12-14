# ADR 0003: Target venue for the WS4 software paper

Status: superseded by `notes/adr/0004-softwarex-venue.md`
Date: 2026-12-12
Issues: #2 (P1)
Supersedes: `notes/adr/0001-venue-and-submission-window.md`

Superseded on 2026-12-14, after the maintainer asked about a SoftwareX software package paper and
then chose it. The venue evidence in `notes/reference/venue-comparison.md` and
`notes/reference/softwarex-requirements.md` is unchanged; the recommendation below is not. The text
is kept as the record of what was proposed.

## Context

ADR 0001 proposed the Journal of Open Source Software as the default venue and named two
alternatives without checking either. The maintainer questioned that choice, and the evidence in
`notes/reference/venue-comparison.md` now shows what the candidates actually require.

The decisive facts:

- JOSS is not in the Web of Science Core Collection and not in Scopus. Its Web of Science
  application was desk-rejected in February 2024 and resubmitted on 2026-02-27, with no outcome as
  of September 2026. A Helmholtz research-software note dated 2026-07-06 reports that JOSS
  publications do not count toward that association's funding indicators, and authors in the JOSS
  indexing issue report moving software papers elsewhere for institutional reasons.
- JOSS also imposes the constraint that shaped the whole first plan: more than six months of public
  development history before submission, which for WS4 means mid-April 2027 at the earliest.
- SoftwareX is an Elsevier open-access software journal with an APC of USD 1,560 and a handling
  time of about two months, but its indexing was not confirmed in this pass.
- Environmental Modelling & Software has no software-paper article type. A WS4 paper there is a
  research article that must document the algorithmic foundations, report performance against data,
  and compare with alternative approaches. It is the strongest venue by metrics, with an impact
  factor of 5.2 and a CiteScore of 8.4, and it is free on the subscription route.
- The Canadian Journal of Forest Research has a Methods Paper type that fits this work: it requires
  comparison with existing protocols to show a technological advance or an advantage, clearly
  outlined protocols, and statistical analysis of the data, within 5000 words. The lab already
  publishes in that journal.

## Decision

Proposed, pending the maintainer's confirmation in P1.1. Two tracks, and the maintainer chooses
whether to run both.

1. **Primary: a domain paper that announces WS4 to forest planners.** Recommended default: a
   Methods Paper in the Canadian Journal of Forest Research, because its criteria match a software
   paper that compares WS4 with the aspatial-then-allocate workflow, and because it reaches the
   audience that would cite and use the model. Alternative: a research article in Environmental
   Modelling & Software, if the maintainer prefers the stronger venue and accepts a longer paper
   with evaluation and comparison, and the overlap risk with the lab's other WS4 manuscripts.
2. **Companion (optional): a short software paper for a citable, code-reviewed software record.**
   JOSS if the indexing gap and the April 2027 gate are acceptable; SoftwareX if an indexed
   software paper with an APC is preferred. JOSS explicitly allows a software paper to sit beside a
   science or methods paper, and asks authors to declare related publications.

If the maintainer wants exactly one paper, the choice is between the primary track and SoftwareX.

## Consequences

- The section plan, the length, and the evidence bar in `notes/paper-plan.md` and in the P3 tasks
  follow the venue. A Methods Paper needs a comparison against existing protocols and statistical
  analysis, not a thousand-word summary. P1.2 rewrites the section plan once the venue is fixed.
- The submission date no longer depends on the JOSS public-history gate, unless the companion track
  keeps JOSS. The date is then set by evidence readiness in P2 and by the venue's review cycle.
- The requirement in ADR 0002 that the manuscript be hosted together with the software is a JOSS
  rule. A domain journal does not require it, although archiving the described release with a DOI
  is still needed for citation. ADR 0002 is amended in P1.1 to match the venue.
- Running both tracks means writing two papers from one evidence base: a long domain paper and a
  short software paper derived from it. That is real extra work, and P1.5 must schedule it.
- Funder and institutional requirements may constrain the choice. Some funders require open access;
  some evaluations require an indexed venue. The maintainer knows those constraints; the agent does
  not.

## Alternatives considered

- **JOSS as the primary and only venue** (the superseded proposal): rejected as the default because
  the paper would not appear in Web of Science or Scopus, which is the cost the maintainer named,
  and because a thousand words cannot carry the comparison and validation that a domain audience
  expects.
- **SoftwareX as the only venue**: a reasonable middle, with a software-native audience, an APC of
  USD 1,560, and about two months of handling. Not chosen as the default because its indexing was
  not confirmed in this pass and because it reaches a software audience rather than the forestry
  audience that uses estate models.
- **Journal of Open Research Software**: a software metapaper venue, indexed in Scopus with a
  CiteScore of 1.4, with an APC that two sources report differently. Not chosen as the default
  because its domain reach is smaller than the two domain candidates.
- **A preprint only**: rejected, because a preprint is not a peer-reviewed announcement, although a
  preprint remains available as an interim step and as a companion to either track.
