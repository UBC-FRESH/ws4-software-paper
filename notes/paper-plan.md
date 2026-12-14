# WS4 software paper plan

Status: draft, for maintainer review
Date: 2026-12-14
Related: `ROADMAP.md`, `notes/adr/0004-softwarex-venue.md`, `notes/adr/0002-manuscript-location.md`,
`notes/reference/softwarex-requirements.md`, `notes/reference/venue-comparison.md`,
`notes/reference/ws4-evidence-inventory.md`

## 1. The paper in one paragraph

An Original Software Publication in SoftwareX that announces WS4, the UBC FRESH Lab's spatially
explicit forest estate model. It says what the software does, who it is for, why it exists, how it
is designed, and what research already depends on it. It is an accompanying note for readers and
potential users, not a research article.

## 2. The claim the paper defends

WS4 makes spatial structure part of a forest estate model instead of a post-processing step:
fragments retain forest state, blocks are management decision units, and configured adjacency,
patch and network accounts can enter schedule evaluation rather than only post-processing.
Finite penalties do not guarantee hard-constraint feasibility.

Everything else supports that sentence: the motivation section explains what breaks when space is
bolted on afterwards, the software description explains the trade-offs that make the sentence true,
and the impact section shows that real analyses already run on it.

## 3. Audience

- Forest planning analysts and researchers who already use aspatial estate models and need spatial
  answers.
- Readers of software papers who are not forest modellers and need the problem stated without
  jargon, which is most of the SoftwareX readership.
- Prospective contributors, who need to see how the software is structured and how to extend it.

## 4. What the paper will not do

- It will not report results from the lab's other WS4 manuscripts. The impact section asks for
  citable publications that use the software; cite them, and do not restate their results.
- It will not quote unpublished text or figures from those manuscripts.
- It will not claim performance, adoption, or comparison results that are not backed by a record in
  `notes/reference/`.
- It will not restate the documentation. The template asks for supporting detail in the repository
  `README.md`.

## 5. Section plan

The venue fixes the structure. The template requires the five sections below, and states that a
paper is returned or rejected if they are missing.

| Section | Content | Source | Task |
| --- | --- | --- | --- |
| Motivation and significance | The scientific background, the exact problems the software solves, how it contributes to discovery with a cited paper that uses it, the experimental setting, and the related work | WS4 scope and architecture notes; the domain literature, including the lab's 2026 review of forest harvesting operational planning tools | P3.1 |
| Software description | The architecture with a pictorial overview, the major functionalities, and sample code snippets | WS4 architecture decision records and documentation | P3.2 |
| Illustrative examples | At least one example that demonstrates the major functions, with its recorded output and the figures it needs | The clean-environment run in P2.4 | P3.3 |
| Impact | The new research questions the software enables, how it improves existing ones with citations, how it changes daily practice, and how widespread its use is inside and outside the intended user group | The evidence set assembled in P2.2 | P3.4 |
| Conclusions | The mandatory summary | The sections above | P3.5 |

Around those sections the template requires:

- an abstract of about 100 words and keywords;
- the mandatory code metadata table: current code version, permanent GitHub link, legal licence,
  versioning system, languages and services, compilation requirements and dependencies, link to
  developer documentation, and a support email;
- acknowledgements, which are optional;
- the reference list;
- CRediT author contribution roles.

Limits: 4,000 words, at most six pages of main text, at most six figures. The template says the word
limit matters more than the page count, and that flexibility on either must be agreed with the
publisher before submission.

## 6. Claim and evidence discipline

Every sentence in the manuscript that asserts behaviour, performance, or adoption traces to a record
in `notes/reference/`, with the command that produced it, the date, and the output. A claim without
a record is cut, not softened. The reason is that the impact section is the one reviewers weight
most, and an unverified adoption or performance claim there is the most expensive kind of error.

Three claim classes need special care:

- **Functional claims** about the command-line surface. Each one must be reproduced from a clean
  environment in P2.4.
- **Performance claims.** WS4's own notes record speedups such as the route-event cache. The paper
  may only cite a number that P2.4 re-measures, with hardware, versions, and the exact command.
- **Adoption claims.** "Used by" means a citable artifact: a public instance, a published paper, a
  preprint, or a public portal, with a DOI, a URL, or a repository reference.

## 7. Evidence still needed

The evidence inventory records what exists today. These gaps are the work of P2:

- An impact evidence set in citable form, with the spread of use inside and outside the intended
  user group (P2.2).
- A check of WS4 against the venue's hard requirements, including the licence file name the fork
  expects (P2.1).
- A real support email in the WS4 package metadata, which the metadata table needs (P2.3).
- A clean-environment install and one end-to-end example whose output is recorded (P2.4).
- The named release, commit, and permanent link that the metadata table needs (P2.5).

## 8. Schedule

Set in P1.5 on 2026-12-14. The venue has no public-development-history gate, so the dates are set by
evidence readiness and the review cycle.

| Window | Phase | Outcome |
| --- | --- | --- |
| to 2026-12-19 | Phase 1 Scope and design | The remaining items are the maintainer's: authorship, the license choice, the confirmation of ADR 0002, and the discount percentage |
| 2026-12-22 to 2027-02-12 | Phase 2 Evidence and readiness | Impact evidence, the worked example, the support contact, and the named release |
| 2027-02-15 to 2027-03-26 | Phase 3 Manuscript | A complete draft in the template |
| 2027-03-29 to 2027-04-16 | Phase 4 Internal review | Template check, fresh-eyes install, and co-author sign-off; the internal review date is 2027-04-16 |
| submission window 2027-04-19 to 2027-04-30, target 2027-04-23 | Phase 5 Submission and review | Submitted, reviewed, and answered; the publisher states about 98 days from submission to acceptance |
| after acceptance, to 2027-09-30 | Phase 6 Publication and maintenance | Citation metadata updated, announcement, cadence |

The plan is reviewed every two weeks, and the first review is 2026-12-28. The dates are a proposal.

One dependency is open: the institutional discount agreement listed by UBC covers 2024 to 2026, so a
2027 submission depends on a renewal. If the renewal is not confirmed, the full article processing
charge of USD 1,920 is budgeted instead.

## 9. Risks

| Risk | Evidence | Mitigation |
| --- | --- | --- |
| The journal prefers domain-independent software, and WS4 is domain-specific | The aims and scope welcome cross-cutting and domain-independent tools, and ask authors to write with reuse in mind | The impact section argues reuse beyond forestry: the compiled-dataset contract, the fragment and block model, and the pluggable search stack. Precedent exists for domain-specific environmental software |
| A wide deviation from the template is desk-rejected | The template says so, and says the paper is returned if the five sections or the metadata are missing | P3.7 assembles the paper in the template, and P4.1 checks every hard requirement |
| The impact evidence is thin | The instances, portals, and manuscripts exist but are not yet in citable form | P2.2 produces one row per artifact with a DOI, a URL, or a repository reference |
| The paper describes software that has moved on | WS4's own scope note predates the 0.2.0 feature set | P2.5 freezes the release the paper describes, and P3 drafts against that release |
| The paper drifts into reporting research results | Several WS4 research manuscripts are in progress | Section 4 of this plan, and the P4.1 check |
| The article processing charge is not funded | USD 1,560, with an institutional agreement not yet checked | P1.1 confirms the funding route before the submission date is fixed |
| The metrics are read from aggregators that disagree | The impact factor is reported as both 1.9 and 2.4 | P1.1 reads the Web of Science entry, the impact factor, and the CiteScore from the primary sources |

## 10. Open questions for the maintainer

1. Is a companion domain paper wanted later, for the forestry audience and for a comparison with
   existing protocols? It would strengthen this paper's impact section rather than compete with it.
2. Who is acknowledged? The author list is settled: the maintainer is the sole author, and no other
   contributor is listed or acknowledged, as decided on 2026-12-14 and recorded in
   `notes/authorship.md`. Only the funders and the grants remain open.
3. Which funders and grants are acknowledged?
4. How is the article processing charge funded?
5. Which release does the paper describe: `v0.2.0`, or a later release made during P2?
6. Should a preprint be posted before submission?
