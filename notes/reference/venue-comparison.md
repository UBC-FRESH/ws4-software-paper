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
| SoftwareX (Elsevier) | Original Software Publication: a descriptive paper plus the open-source distribution | Indexed in Scopus (SCImago SJR 0.499, Q2 in Software); listed as indexed in Web of Science; impact factor reported between 1.9 and 2.4 | APC USD 1,560, CC BY | 4,000 words, six pages of main text, six figures | The paper, with the Impact section weighted most; practitioners report no code review | Guide for authors and template; DOAJ; SciRev; SCImago |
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

The full requirements are in `notes/reference/softwarex-requirements.md`. In short:

- The article type is an Original Software Publication: a 4,000-word descriptive paper, at most six
  pages of main text and six figures, plus the open-source distribution. Five sections are
  mandatory, and the paper is returned or rejected if they are missing.
- The software must be on GitHub, because the journal forks the repository. The repository must
  carry a well-documented `README.md` and a licence file.
- A mandatory code metadata table records the version, the permanent GitHub link, the licence, the
  versioning system, the languages and services, the dependencies, the documentation link, and a
  support email.
- The Impact section is the one reviewers weight most. It asks for citable publications that use the
  software, and for evidence of use inside and outside the intended user group.
- Elsevier, fully open access since 2015, single-anonymous peer review, CC BY or CC BY-NC, preserved
  in CLOCKSS and Portico, waivers available. DOAJ records an APC of USD 1,560 and a publication time
  of about 16 weeks. SciRev reports a first review round of about 1.8 months and total handling of
  about 2.1 months, from three reviews.
- The journal appears in SCImago, so it is in Scopus, with an SJR of 0.499 in 2025 and a Q2 position
  in Software. Aggregators list it in Web of Science and report an impact factor, but they disagree
  on the value, 1.9 against 2.4, so the figure is `uncertain` until it is read from the Clarivate
  master list and JCR.
- There is no public-development-history gate.
- Precedent: domain-specific environmental and land-use software is published there, including a
  land-use and land-cover tool, a deforestation-mapping package, and a river-wood detection tool.
  No forest estate model was found in this pass.

Sources: <https://www.sciencedirect.com/journal/softwarex/publish/guide-for-authors>,
<https://legacyfileshare.elsevier.com/promis_misc/softwarex-osp-template.tex>,
<https://doaj.org/api/search/journals/issn:2352-7110>, <https://scirev.org/journal/softwarex/>,
<https://www.scimagojr.com/journalsearch.php?q=21100422153&tip=sid&clean=0>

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
- SoftwareX was recorded as a middle option with unverified indexing in the first pass. It is now
  verified: it is in Scopus, it is listed in Web of Science, it has a purpose-built article type for
  a software package, and its hard requirements are already met by the WS4 repository except for a
  real support email and a named code version. On the evidence it is a serious candidate for the
  primary paper, not only a companion.
- The venue decides what the paper has to contain. A SoftwareX paper needs the five templated
  sections, the metadata table, and an Impact section backed by citable publications. A Methods Paper
  needs a comparison against existing protocols and statistical analysis. P1.2 writes the section
  plan for whichever venue P1.1 chooses.
