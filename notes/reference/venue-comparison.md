# Venue comparison for the WS4 software paper

Status: reference, re-verify before submission
Retrieved: 2026-12-12
Purpose: the evidence behind `notes/adr/0003-target-venue.md`. The first venue proposal
(`notes/adr/0001-venue-and-submission-window.md`) named alternatives without checking any of them.
This note records what each candidate venue actually requires, so the choice rests on evidence.

Every row was read from the source shown on 2026-12-12. Rows marked `uncertain` were not confirmed
and must be checked in P1.1 before they are relied on.

## Summary table

| Venue | Article type for this paper | Indexing | Fee | Length | Review focus | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Journal of Open Source Software (JOSS) | Software paper | Not in Web of Science Core Collection; not in Scopus; in DOAJ | None | About 1000 words | The software itself, against a checklist | JOSS submission and about pages; `openjournals/joss#1283`; Jülich RSE note |
| SoftwareX (Elsevier) | Software paper | Elsevier journal, in DOAJ; Scopus and Web of Science status `uncertain` | APC USD 1,560, CC BY | `uncertain` | The paper; practitioners report no code review | DOAJ record; SciRev |
| Journal of Open Research Software (Ubiquity Press) | Software Metapaper | Scopus (CiteScore 1.4) and DOAJ | APC about GBP 824 to 891; one source says about GBP 350, so `uncertain` | `uncertain` | Paper and repository, including code, install scripts, docs, and licence | casrai guide; JORS about page |
| Environmental Modelling & Software (Elsevier) | No software-paper type. A research article | Web of Science and Scopus; impact factor 5.2, CiteScore 8.4 | None on the subscription route; about USD 3,570 for open access | `uncertain` | The research contribution, with evaluation and comparison | ScienceDirect guide for authors and journal page |
| Canadian Journal of Forest Research (NRC) | Methods Paper | `uncertain`; the journal is a long-standing forestry title | `uncertain` | 5000 words including references, tables, and figures | Validation of methodology against existing protocols, with statistical analysis | Author guidelines page |

## JOSS

- **Indexing is the problem.** The journal is not in the Web of Science Core Collection. Its
  application was desk-rejected in February 2024 for missing editor titles and affiliations and a
  publisher postal address; the editors resubmitted on 2026-02-27, and the issue was still open with
  no news when it was last updated in September 2026 (`openjournals/joss#1283`, label `indexing`).
  A Helmholtz research-software-engineering note dated 2026-07-06 states that JOSS is also not in
  Scopus, and that the Helmholtz Association therefore does not count JOSS publications toward its
  programme-oriented funding indicators.
- **Practitioners say the same thing.** In the same issue, authors report moving software papers
  elsewhere because of institutional indexing requirements.
- **What JOSS does well.** No fee, a Crossref DOI, a review of the software itself rather than only
  the paper, and a short submission effort. A practitioner summary in the issue above puts it as:
  choose JOSS for a real code review and an easy-to-cite paper, and choose elsewhere when indexed
  metrics matter.
- **Constraints that bind this project.** More than six months of public development history before
  submission, which for WS4 means no earlier than mid-April 2027; a paper of roughly a thousand words;
  and a rule that the paper must not focus on new research results. The venue also tightened its
  scope requirements in January 2026.
- **Co-publication is allowed.** The submission page asks authors to say whether related
  publications exist, so a JOSS paper can sit beside a domain paper.

Sources: <https://joss.readthedocs.io/en/latest/submitting.html>, <https://joss.theoj.org/about>,
<https://github.com/openjournals/joss/issues/1283>,
<https://www.fz-juelich.de/en/rse/the_latest/should-i-publish-in-the-journal-of-open-source-software>

## SoftwareX

- Elsevier, fully open access since 2015, single-anonymous peer review, CC BY or CC BY-NC, preserved
  in CLOCKSS and Portico, waivers available. DOAJ records an APC of USD 1,560 and a publication time
  of about 16 weeks.
- SciRev reports a first review round of about 1.8 months and total handling of about 2.1 months,
  and places the journal in the top quartile of its Computer Science Applications and Software
  popularity rankings.
- Practitioners in the JOSS indexing issue describe SoftwareX review as smooth and fast, and as
  focused on the paper rather than on a code review.
- `uncertain`: the DOAJ record does not state Scopus or Web of Science coverage, and the
  ScienceDirect journal page could not be fetched from this environment. Confirm indexing and the
  current APC in P1.1.

Sources: <https://doaj.org/api/search/journals/issn:2352-7110>, <https://scirev.org/journal/softwarex/>

## Journal of Open Research Software

- Ubiquity Press, open access, and the venue's own description is "peer reviewed Software Metapapers
  describing research software with high reuse potential".
- A secondary guide reports Scopus indexing with a CiteScore of 1.4, DOAJ indexing, and an APC of
  GBP 824 for Software Metapapers and GBP 891 for Issues in Research Software papers, with a waiver
  fund. Another source states about GBP 350, so the fee is `uncertain`.
- The same guide reports that reviewers inspect the repository code, installation scripts,
  documentation, and open licences.

Sources: <https://openresearchsoftware.metajnl.com/about>, <https://casrai.org/guides/journal-of-open-research-software>

## Environmental Modelling & Software

- The guide for authors lists these contribution types: research articles, review papers, position
  papers, introductory overviews, commentaries, and book reviews. There is no software-paper type.
  The guide also asks authors to discuss any submission other than a standard research article with
  the Editor-in-Chief before submitting.
- A research article must document the mathematical or algorithmic foundations of the model or
  software, report performance against data and other considerations, and show relevance to user
  needs. Comparisons with alternative approaches are encouraged, and authors are expected to review
  the historical progress on their problem and show how the work adds value.
- The journal page reports an impact factor of 5.2 and a CiteScore of 8.4. The subscription route
  carries no publication fee; the open-access option is about USD 3,570.
- Consequence for this project: a WS4 paper here is a full research article about the software, with
  evaluation and comparison. That is a much larger paper than a software announcement, and it risks
  colliding with the lab's separate WS4 research manuscripts.

Sources: <https://www.sciencedirect.com/journal/environmental-modelling-and-software/publish/guide-for-authors>,
<https://www.sciencedirect.com/journal/environmental-modelling-and-software>

## Canadian Journal of Forest Research

- The author guidelines list a **Methods Paper** type: it "focuses on the validation of new
  methodology" and must meet two criteria. First, the new or modified method must be compared with
  existing protocols, to show a technological advance or an advantage over existing methods. Second,
  experimental protocols and timelines must be clearly outlined, and the data analyzed
  statistically. The limit is 5000 words including references, tables, and figures.
- Other types are a research article at 6000 words, a note at 3500 words, a perspective at 5000
  words, and a data paper.
- `uncertain`: the guidelines page returned HTTP 403 to this environment, so the text above comes
  from the search index snapshot of that page. Re-read the page directly in P1.1. Indexing and fees
  were not read at all.
- Fit for this project: the Methods Paper criteria match a software paper that compares WS4 with the
  aspatial-then-allocate workflow, provided the comparison is backed by data and statistical
  analysis. The lab already publishes in this journal.

Source: <https://cdnsciencepub.com/journal/cjfr/authors>

## Lab precedent

| Repository | What it suggests |
| --- | --- |
| `UBC-FRESH/ws3-joss-paper` | A JOSS paper was intended for WS3. The repository holds only a README, so nothing was published from it. |
| `UBC-FRESH/wbi-harvesting-birds-ems` | The lab submits modelling manuscripts to Environmental Modelling & Software. |
| `UBC-FRESH/fhops-cjfr-rolling-horizon` | The lab submits to the Canadian Journal of Forest Research. |

## What this changes

- The first proposal treated JOSS as the default and named the alternatives without checking them.
  The evidence says the opposite of a default: JOSS is the venue whose main cost is the one the
  maintainer has already named, indexing.
- A domain venue needs a different paper. The section list, the length, and the evidence bar all
  change, so P1.2 and P3 must follow the venue, not the other way round.
- The six-month public-history gate is a JOSS rule. It does not bind a domain journal, so the
  submission date is set by evidence readiness and the review cycle if the venue changes.
