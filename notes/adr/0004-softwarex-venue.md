# ADR 0004: SoftwareX as the venue for the WS4 software paper

Status: superseded by ADR 0006 on 2026-12-14
Date: 2026-12-14
Issues: #2 (P1)
Supersedes: `notes/adr/0003-target-venue.md`

## Context

ADR 0003 recommended a domain paper as the primary venue, with a short software paper as an optional
companion, because the Journal of Open Source Software is not indexed in Web of Science or Scopus.
The maintainer then asked about a SoftwareX software package paper. The venue's requirements were
verified from its guide for authors and its own template, and are recorded in
`notes/reference/softwarex-requirements.md`. The maintainer chose SoftwareX on 2026-12-14.

The verified facts that made the choice reasonable:

- The article type is an Original Software Publication: a descriptive paper plus the open-source
  distribution, which is what "a software paper announcing the package" means.
- The journal is in Scopus, with a SCImago Journal Rank of 0.499 in 2025 and a Q2 position in
  Software. Aggregators list it in Web of Science and report an impact factor, although they
  disagree on the value.
- There is no public-development-history gate, so the April 2027 constraint that shaped the first
  plan does not apply.
- WS4 already meets most of the hard requirements: a public GitHub repository, a documented
  `README.md`, an Apache-2.0 licence, git tags, and a documentation site that returns HTTP 200.
- The journal publishes domain-specific environmental software, including a land-use and land-cover
  tool and a deforestation-mapping package.

## Decision

The WS4 software paper is submitted to SoftwareX as an Original Software Publication.

No companion domain paper is decided. A domain methods paper remains possible later, and would
strengthen the SoftwareX Impact section rather than compete with it.

The paper follows the journal's template:

- the five mandatory sections: Motivation and significance, Software description, Illustrative
  examples, Impact, and Conclusions;
- the mandatory code metadata table, including the current code version, the permanent GitHub link,
  the licence, the versioning system, the languages and services, the dependencies, the documentation
  link, and a support email;
- 4,000 words, at most six pages of main text, at most six figures, and an abstract of about 100
  words with keywords;
- CRediT author contribution roles.

Supporting detail goes into the WS4 repository `README.md`, as the template asks.

## Consequences

- The section plan, the length, and the evidence bar in `notes/paper-plan.md` and in the P3 tasks
  follow this template. P1.2 writes the section plan against it.
- The Impact section is the one reviewers weight most. P2.2 must produce citable evidence of use
  inside and outside the intended user group, and P2.3 must set a real support email in the WS4
  package metadata.
- The submission date is set by evidence readiness and the review cycle, not by a venue gate. P1.5
  sets it.
- The software must be on GitHub, because the journal forks the repository. The paper itself does not
  have to be hosted with the software, so ADR 0002 is amended.
- The article processing charge is USD 1,560. How it is funded, including any institutional
  agreement, is confirmed in P1.1.
- The Web of Science entry, the impact factor, and the CiteScore are confirmed from the primary
  sources in P1.1, because the aggregator figures disagree.
- The risks that remain: the journal states a preference for domain-independent software, a wide
  deviation from the template is likely to be desk-rejected, and the review is of the paper rather
  than a deep code review, so our own test and continuous-integration evidence has to carry that.

## Alternatives considered

- **Journal of Open Source Software**: rejected as the venue because it is not indexed in Web of
  Science or Scopus, and because its thousand-word ceiling cannot carry an architecture, a worked
  example, and impact evidence.
- **A Canadian Journal of Forest Research Methods Paper**: the better route to the forestry audience
  and to a comparison with existing protocols, and it stays available as a later companion paper. Not
  chosen as the venue for the software announcement, because the maintainer chose a software-paper
  venue and the evidence supports it.
- **An Environmental Modelling & Software research article**: rejected because the journal has no
  software-paper type, and a research article would collide with the lab's other WS4 manuscripts.
- **Journal of Open Research Software**: rejected because its domain reach is smaller and its fee is
  reported inconsistently by the sources read.
