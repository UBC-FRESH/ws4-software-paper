# SoftwareX: submission requirements for an Original Software Publication

Status: reference, re-verify before submission
Retrieved: 2026-12-12
Updated: 2026-12-14, with the P1.1 checks
Sources: <https://www.sciencedirect.com/journal/softwarex/publish/guide-for-authors>,
<https://www.sciencedirect.com/journal/softwarex>,
<https://legacyfileshare.elsevier.com/promis_misc/softwarex-osp-template.tex>,
<https://doaj.org/api/search/journals/issn:2352-7110>

This note paraphrases the venue's rules in our own words. It is a working summary, not a copy of the
venue's template or guide. Re-read the guide at the start of P5.1 and record the new date.

## What the venue is for

The journal exists to give research software a peer-reviewed, citable publication, to credit the
developers, and to tell researchers about software with a proven or potential impact on scientific
discovery. It is multidisciplinary, and it accepts work from the mathematical and physical sciences,
the environmental sciences, the medical and biological sciences, and the humanities, arts, and
social sciences. It also welcomes cross-cutting and domain-independent tools that would otherwise
have no publication home, and it asks authors to write with reuse in mind, both inside and outside
the software's original domain.

A submission has two parts: a short descriptive paper, and an open-source software distribution with
support material. The paper is an accompanying note for readers and potential users of the software,
not a research article.

## Hard requirements

These are the conditions that get a paper returned or desk-rejected. Each one is checked against
WS4 in the last section of this note.

- **Template.** The paper must use the journal's own template. The template states that a submission
  which deviates widely is likely to be desk-rejected.
- **Public code on GitHub.** The software must be publicly shared, and the metadata table must point
  at a GitHub repository. The template states that other repository hosts are not accepted, because
  the journal forks the repository when the paper is published.
- **README and licence file in the repository.** The repository must have a well-documented
  `README.md` and a licence file. The template states that the paper is returned if either is
  missing.
- **The five main sections.** Motivation and significance; Software description; Illustrative
  examples; Impact; Conclusions. The template states that the paper is returned or rejected if these
  are missing.
- **Mandatory code metadata table.** Current code version; permanent GitHub link to the code version;
  legal code licence; versioning system; languages, tools, and services; compilation requirements,
  operating environments, and dependencies; link to developer documentation; support email.
- **Length.** 4,000 words, with a maximum of six pages of main text excluding metadata, tables,
  figures, and references. The template says the word limit matters more than the page count, and
  that flexibility on either must be discussed with the publisher before submission.
- **Figures.** At most six.
- **Abstract.** About 100 words, plus keywords.
- **Author contributions.** CRediT roles are required.
- **Supporting detail goes in the repository.** The template asks authors to focus the paper on the
  software and to put supporting information in the repository `README.md`.

## What each section must contain

- **Motivation and significance.** The scientific background and why the software was built; the
  exact problems it solves; how it has contributed or will contribute to scientific discovery, with a
  cited research paper that uses it where one exists; the experimental setting, meaning how a user
  works with it; and related work, including algorithms and other software.
- **Software description.** The architecture, with a pictorial overview where possible; the major
  functionalities; optional sample code snippets.
- **Illustrative examples.** At least one example that demonstrates the major functions. One
  optional video is allowed, as a single MP4 of at most 150 MB.
- **Impact.** The template calls this the main section and says reviewers weight it accordingly.
  It asks for the new research questions the software enables; how far it improves the pursuit of
  existing questions; how it changes its users' daily practice; how widespread its use is inside and
  outside the intended user group, with evidence such as downloads, user numbers, or citable
  publications; and any commercial use or spin-offs. It says the first two points are best
  demonstrated by references to citable publications.
- **Conclusions.** A mandatory summary.

## Process and cost

- Single-anonymous peer review, CC BY or CC BY-NC licensing, waivers, and preservation in CLOCKSS and
  Portico.
- The publisher's journal page states an article processing charge of **USD 1,920**. DOAJ records USD
  1,560, last updated in September 2026. The publisher's figure is the current one; the DOAJ figure
  is kept as the older record.
- The publisher's journal page states the handling times: **7 days** from submission to first
  decision, **43 days** from submission to decision after review, and **98 days** from submission to
  acceptance.
- DOAJ records a publication time of about 16 weeks.
- SciRev reports a first review round of about 1.8 months and total handling of about 2.1 months,
  from a small sample of three reviews.
- There is no public-development-history gate of the kind JOSS imposes, so the journal accepts a
  submission at any time.

## Indexing and metrics

| Measure | Value | Source | Confidence |
| --- | --- | --- | --- |
| Impact factor | 1.9 | The publisher's journal page and guide-for-authors header | High; the publisher states it |
| CiteScore | 3.9 | The publisher's journal page and guide-for-authors header | High; the publisher states it |
| Web of Science | An impact factor is stated by the publisher, which requires coverage in the Journal Citation Reports | The publisher's page; the Clarivate master list could not be read from this environment | Medium; the Clarivate record was not read |
| Scopus | Indexed; SCImago records the journal | SCImago record | High |
| SCImago Journal Rank | 0.499 in 2025, best quartile Q2 | SCImago record | High |
| h-index | 59 | SCImago record | Medium |

Aggregator figures that disagree with the above, kept so that the disagreement is visible rather than
hidden: one aggregator reported an impact factor of 2.4 and a CiteScore of 4.1, and another reported
an impact factor of 1.9. The publisher's own figures are the ones this plan uses.

## Precedent in the journal

Domain-specific environmental and land-use software does appear in the journal. Examples found on
2026-12-12: a land-use and land-cover enrichment tool in volume 31 (2025), a deforestation-mapping R
package in volume 27 (2024), a river-wood detection tool (2025), and a water-resources uncertainty
tool (2025). No forest estate model or harvest-scheduling package was found in this pass, so the
related-work section must be built from the domain literature rather than from journal precedent.

## How WS4 measures up today

| Requirement | WS4 today | Gap |
| --- | --- | --- |
| Public GitHub repository | `UBC-FRESH/ws4`, public | None |
| Well-documented `README.md` | Present | None |
| Licence file | Apache-2.0, in `LICENSE` | The template names a licence file; confirm at submission that the file name the fork expects is satisfied |
| Approved open-source licence | Apache-2.0 | None |
| Versioning system | git, with tags `v0.1.0` and `v0.2.0` | None |
| Permanent link to the code version | A tag on the default branch | P2.5 names the release and the commit |
| Developer documentation link | `https://ubc-fresh.github.io/ws4/` returns HTTP 200 | None |
| Support email | The package metadata carries a placeholder address | P2.3 must set a real support contact |
| At least one illustrative example | `examples/` exists in the repository | P2.4 runs one end to end and records the output |
| Impact evidence | Public instances, portals, and manuscripts exist | P2.2 turns them into citable evidence |
| Open-source distribution with support material | Present, and published on PyPI as 0.2.0 | None |

## How this differs from the JOSS rules

- SoftwareX wants the software on GitHub and forks it; it does not require the paper itself to be
  hosted with the software, which is a JOSS rule. The manuscript can stay in this repository, and the
  metadata table points at the WS4 repository and the named code version.
- SoftwareX has no public-development-history gate, so the submission date is set by evidence
  readiness and the review cycle.
- SoftwareX has no thousand-word ceiling. Four thousand words leave room for the architecture, one
  worked example, and the impact evidence, while the template pushes supporting detail into the
  repository `README.md`.
- The Impact section asks for citable publications that use the software. Cite them, and do not
  restate their results: this paper announces the software.

## Generative AI declaration

The publisher requires a declaration. Its policy for journals asks authors who used generative AI or
AI-assisted technologies in the writing process to add a statement at the end of the manuscript,
immediately before the references, under the heading "Declaration of generative AI and AI-assisted
technologies in the writing process". The statement names the tool and the reason it was used, and
the authors remain responsible for the content, including reviewing and editing the output.

The same policy says that an AI tool cannot be listed or cited as an author, because authorship
carries accountability that only a human can carry. The journal's guide for authors carries an
ethics and policies section that includes this rule.

Consequence for this project: the running record of agent assistance in `notes/` is the source for
that declaration, and the maintainer must review and edit the drafted text. The declaration is a
manuscript section, so P3 writes it and P4.1 checks that it is present.

Sources: <https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals>,
<https://www.elsevier.com/about/policies-and-standards/publishing-ethics-books/generative-ai-policies>

## Institutional funding route at UBC

- UBC Library lists an Elsevier ScienceDirect discount of 15 to 100 percent, with eligible titles
  published in a Canadian Research Knowledge Network file. The corresponding author must use a
  `ubc.ca` email address and select UBC as the institution.
- The eligible-titles file for 2024 to 2026, dated 2023-12-14, lists **SoftwareX** (ISSN 2352-7110)
  in the sheet "Core Gold APC Discount Eligible", with the bucket "Gold". So the journal is covered
  by the agreement for submissions inside that period.
- The file does not state the discount percentage for the Gold bucket, so the net charge is between
  nothing and USD 1,632, which is the publisher's USD 1,920 less 15 percent.
- The agreement period shown is 2024 to 2026. A submission in 2027 depends on a renewal, which the
  maintainer or the library must confirm.

Sources: <https://scholcomm.ubc.ca/open-access-publisher-discounts/>,
<https://www.crkn-rcdr.ca/sites/default/files/2024-04/CRKN-Elsevier_2024-2026_Eligible%20Hybrid%20%26%20Gold%20Titles_2023-12-14.xlsx>

## Submission window

The venue imposes no window. There is no public-development-history gate and no submission deadline
read from the guide, so a submission can be made as soon as the manuscript and the evidence are
ready. The publisher states 7 days to a first decision, 43 days to a decision after review, and 98
days to acceptance.

One external constraint touches the date: the institutional discount agreement listed by UBC covers
2024 to 2026. A submission in 2027 depends on a renewal. P1.5 sets the calendar dates, and records
this dependency.

## Verified in P1.1, and still open

Verified on 2026-12-14:

- The impact factor and the CiteScore, from the publisher's own journal page.
- The article processing charge and the handling times, from the publisher's own journal page.
- The generative AI declaration requirement, from the publisher's policy.
- The institutional funding route, from the UBC Library page and the CRKN eligible-titles file.

Still open:

- The Clarivate master-list record, which could not be read from this environment. The publisher's
  stated impact factor implies coverage in the Journal Citation Reports.
- The exact discount percentage for the Gold bucket, and whether the agreement covers a 2027
  submission. Both need the library or the maintainer.
- The maintainer's confirmation of `notes/adr/0002-manuscript-location.md`, which stays `proposed`.
