# WS4 software paper plan

Status: draft, for maintainer review
Date: 2026-12-12
Related: `ROADMAP.md` (P0.2), `notes/adr/0003-target-venue.md`,
`notes/adr/0002-manuscript-location.md`, `notes/reference/venue-comparison.md`,
`notes/reference/ws4-evidence-inventory.md`,
`notes/reference/joss-requirements.md`

## 1. The paper in one paragraph

A short software paper that announces WS4, the UBC FRESH Lab's spatially explicit forest estate
model. It says what the software does, who it is for, why it exists, how it is designed, and what
research already depends on it. It is written for a reader who has never heard of WS4 and who will
decide, in a few minutes, whether to install it and cite it.

## 2. The claim the paper defends

WS4 makes spatial structure part of a forest estate model instead of a post-processing step:
fragments are the decision units, blocks aggregate them at runtime, and adjacency, patch structure,
and road access are enforced inside simulation and optimization rather than allocated afterwards.

Everything else in the paper supports that sentence: the statement of need explains what breaks when
space is bolted on afterwards, the software design section explains the trade-offs that make the
sentence true, and the research impact statement shows that real analyses already run on it.

## 3. Audience

- Forest planning analysts and researchers who already use aspatial estate models and need spatial
  answers.
- Reviewers and readers of software papers who are not forest modellers and need the problem stated
  without jargon.
- Prospective contributors, who need to see how the software is structured and how to extend it.

## 4. What the paper will not do

- It will not report results from the lab's other WS4 manuscripts. A domain venue may require this
  paper's own validation and comparison, which P2.4 and P2.5 produce; that evidence belongs here.
- It will not quote unpublished text or figures from the lab's other manuscripts.
- It will not claim performance, adoption, or comparison results that are not backed by a record in
  `notes/reference/`.
- It will not restate the documentation. The paper is short; the documentation carries the detail.

## 5. Section plan

The list below is the one the first venue proposal used. P1.2 rewrites it for the venue chosen in
P1.1, because the section list, the length, and the evidence bar all follow the venue. The
comparison in `notes/reference/venue-comparison.md` says what changes.

| Section | Content | Source | Task |
| --- | --- | --- | --- |
| Summary | What WS4 does, for a non-specialist reader | `UBC-FRESH/ws4` `README.md` and documentation | P3.1 |
| Statement of need | The problem with aspatial-then-allocate estate modelling, the audience, and the relation to existing work | WS4 scope and architecture notes in the software repository | P3.1 |
| State of the field | How WS4 compares with the tools a reader would otherwise reach for, with a build-versus-contribute justification | Comparator triage, started in P1.2 and written in P3.2 | P3.2 |
| Software design | The trade-offs behind fragment-level compilation, runtime block aggregation, the compiled-dataset contract, and the layered search stack | WS4 architecture decision records | P3.3 |
| Research impact statement | Evidence that the software is used for research: instances, portals, and manuscripts, each in a citable form | Evidence set assembled in P2.2 | P3.4 |
| AI usage disclosure | Tools and versions, where they were used, the nature of the assistance, and the human review assertion | A running record kept as the work happens | P3.5 |
| Acknowledgements | Funders, the lab, and contributors who are not authors | Maintainer input | P3.5 |
| References | The software, the comparators, the datasets, and the methods WS4 builds on | Bibliography built in P3.6 | P3.6 |

Word budget: it follows the venue. A JOSS paper is about a thousand words. A Canadian Journal of
Forest Research Methods Paper is limited to 5000 words including references, tables, and figures.
An Environmental Modelling & Software research article is longer. P1.2 fixes the budget.

## 6. Claim and evidence discipline

Every sentence in the manuscript that asserts behaviour, performance, or adoption traces to a record
in `notes/reference/`, with the command that produced it, the date, and the output. A claim without
a record is cut, not softened. The reason is that the venue's reviewers are asked to confirm
functional claims and performance claims, so an unverified claim costs a review round.

Three claim classes need special care:

- **Functional claims** about the command-line surface. Each one must be reproduced from a clean
  environment in P2.4.
- **Performance claims.** WS4's own notes record speedups such as the route-event cache. The paper
  may only cite a number that P2.4 re-measures, with hardware, versions, and the exact command.
- **Adoption claims.** "Used by" means a citable artifact: a public instance, a published paper, a
  preprint, or a public portal. A private workflow does not count unless the editorial team is told
  about it directly.

## 7. Evidence still needed

The evidence inventory records what exists today. These gaps are the work of P2:

- A research-impact evidence set in citable form, with a DOI, URL, or repository reference for each
  item (P2.2).
- A gap audit of WS4 against the chosen venue's gates and review checklist (P2.1).
- A clean-environment install and usage run that confirms the functional claims (P2.4).
- A documented example that solves a real analysis problem, not a toy one (P2.3).
- An archive DOI for the release that the paper describes (P5.4, after acceptance).

## 8. Proposed schedule

The schedule is a proposal. P1.5 sets the dates. The April 2027 gate applies only if a JOSS paper
stays in the plan; a domain venue has no public-history gate.

| Window | Phase | Outcome |
| --- | --- | --- |
| December 2026 | P0 Bootstrap | This repository, the issue tree, and the plan of record |
| January 2027 | P1 Scope and design | Venue, claims, authorship, license, and dates decided |
| February to March 2027 | P2 Evidence and readiness | Evidence set assembled, gaps closed or recorded |
| March to April 2027 | P3 Manuscript | A complete draft with every claim traced to evidence |
| April 2027 | P4 Internal review | Checklist self-audit, fresh-eyes install, co-author sign-off |
| May 2027 | P5 Submission and review | Submitted to the venue chosen in P1.1, then reviewer response |
| After acceptance | P6 Publication and maintenance | Citation metadata updated, announcement, cadence |

## 9. Risks

| Risk | Evidence | Mitigation |
| --- | --- | --- |
| The public-history gate delays or blocks a JOSS companion paper | Oldest public commit on `main` is 2026-10-13; pre-rewrite branches are not on the remote | Applies only if JOSS stays in the plan; submit no earlier than 2027-04-14; keep developing in public; confirm the history question in P1.1 |
| The venue is chosen late and the plan has to be rewritten | The first plan was built on the JOSS section list, length, and evidence bar | P1.1 fixes the venue and P1.2 rewrites the section plan before P3 starts |
| A companion software paper doubles the writing work | Two venues mean two papers from one evidence base | P1.5 decides whether the companion track runs at all, and schedules it if it does |
| Weak external engagement | One contributor on `main`; 97 of the 100 most recent issues are from the maintainer | P2.1 audit, P2.3 community guidelines and support statement, and a colleague install test in P4.2 |
| The research-impact evidence is not citable | The instances and manuscripts exist but have not been inventoried in citable form | P2.2 produces one row per artifact with a URL or DOI |
| The paper drifts into reporting research results | Several WS4 research manuscripts are in progress in the organisation | Section 4 of this plan; the P4.1 checklist self-audit checks it |
| The paper describes software that has moved on | WS4's own scope note predates the 0.2.0 feature set, which added a web surface, carbon, hydrology screening, and disturbance reporting | P2.3 reconciles the description with the released software; P3 drafts against the release the paper names |
| The AI usage disclosure is incomplete | Agent-assisted development is used across the lab's projects | Keep a running record from P0 onward; P3.5 writes the section from it; the maintainer approves the wording |
| Two copies of the manuscript drift apart | The submission copy must live with the software | P5.1 records the commit in each repository |

## 10. Open questions for the maintainer

1. Which venue, and one paper or two? The recommended default is a Canadian Journal of Forest
   Research Methods Paper as the primary, with an optional short software paper as a companion
   (ADR 0003, evidence in `notes/reference/venue-comparison.md`).
2. Should the manuscript be merged into the WS4 default branch after acceptance, or left on a
   short-lived branch? (ADR 0002)
3. Who are the authors, and who is acknowledged? The lab's co-authorship guidelines govern this, and
   the agent could not read the guidelines document in the workspace. P1.3 needs the maintainer to
   supply the applicable version.
4. Which funders and grants are acknowledged?
5. Should a preprint be posted before submission?
6. Which release does the paper describe: `v0.2.0`, or a later release made during P2?
