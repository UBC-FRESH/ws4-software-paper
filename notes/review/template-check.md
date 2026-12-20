# Template and guide check

Status: P4.1 record
Date: 2026-12-14
Draft checked: `paper/paper.tex` at the Phase 3 merge, commit `7696946`
Requirements: `notes/reference/softwarex-requirements.md`

One row per requirement the venue states. The status is what the draft does today, not what the plan
intends.

## Template requirements

| # | Requirement | Status | Evidence |
| --- | --- | --- | --- |
| 1 | The paper uses the publisher's template | Met with a stated limit | The draft compiles with `elsarticle`, generated from the CTAN package. The publisher's own template file is applied at submission, in P5.1 |
| 2 | The code is public and on GitHub | Met | `notes/reference/ws4-venue-readiness.md` |
| 3 | The repository has a documented `README.md` and a licence file | Met | The same record |
| 4 | The five main sections are present | Met | Motivation and significance, Software description, Illustrative examples, Impact, Conclusions |
| 5 | The mandatory code metadata table is present and filled | Met | C1 to C8, including the support email that P2.3 set |
| 6 | 4,000 words and six pages of main text | Met | About 2,100 words of main text; the main text occupies pages 3 to 8 of a nine-page compile, and the template excludes metadata, tables, figures, and references from the page count |
| 7 | At most six figures | Met | Two: `fig_architecture.pdf` and `fig_example.pdf` |
| 8 | An abstract of about 100 words | Met | 86 words |
| 9 | Keywords | Met | Five keywords |
| 10 | CRediT author contributions | **Not met** | The draft has no contribution statement. The roles are proposed in `notes/authorship.md` |
| 11 | Declaration of generative AI use | Met | The statement sits before the references, as the publisher requires |
| 12 | Acknowledgements | Partly met | The section exists, and the funders are the author's to supply. No funding statement exists in the software repository |
| 13 | References, cited with the venue's syntax | Met | Two references, both cited, and no bibitem is uncited. Both DOIs were confirmed through the Crossref API |

## Guide requirements beyond the template

| # | Requirement | Status | Evidence |
| --- | --- | --- | --- |
| 14 | Declaration of competing interest | **Not met** | The draft has no such statement. Elsevier collects declarations at submission, and the statement belongs in the manuscript as well |
| 15 | Data availability | **Not met** | The draft has no such statement, although the example inputs and the recorded outputs are public |
| 16 | Funding statement | Open | Covered by the acknowledgements, and the funders are the author's to supply |

## Section content requirements

| # | Requirement | Status | Evidence |
| --- | --- | --- | --- |
| 17 | Motivation: the background, the exact problems, the contribution to discovery with a cited paper, the experimental setting, and the related work | Met | The section carries all five. It cites the WS3 paper, which names the WS4 prototype, and states that no published study uses WS4 |
| 18 | Software description: the architecture with a pictorial overview, the functionalities, and optional sample code | Met | The architecture figure, the fourteen commands, and a five-command listing |
| 19 | Illustrative examples: at least one example that demonstrates the major functions | Met with a gap | The example, its two tables, and its figure are present. A reader cannot run it from the listing alone: the inputs are not in the published package, and the draft does not say where they are or what the schedule file looks like |
| 20 | Impact: new questions, improved questions with citations, changed daily practice, spread of use, and commercial use or spin-offs | **Partly met** | The first four are present. Commercial use and spin-offs are not addressed at all |
| 21 | Conclusions | Met | A mandatory summary of the software |

## House rules of this project

| # | Rule | Status | Evidence |
| --- | --- | --- | --- |
| 22 | Every claim traces to a record | Met | The claim table in `paper/README.md`; re-run after the revision in P4.4 |
| 23 | No results from the group's other manuscripts | Met | The draft cites the WS3 paper and the review, and reports no research result of its own |
| 24 | The voice matches the author list | **Not met** | The abstract says "We describe the design". The paper has one author |

## Items that are not yet satisfied

| Item | Why it is open | Who closes it |
| --- | --- | --- |
| CRediT contribution statement | The roles are proposed in `notes/authorship.md` and need the author's confirmation | P4.4 adds the statement, with the roles marked for confirmation |
| Commercial use and spin-offs | Nothing is known about either | P4.4 adds a sentence that states the position honestly |
| Competing interest and data availability | The draft has neither statement | P4.4 adds both, with the competing-interest statement marked for the author's confirmation |
| Where the example inputs come from, and the schedule format | The inputs are in the repository, not in the package | P4.4 states both in the example section. The package gap is tracked as `UBC-FRESH/ws4#1472` |
| The single-author voice | The abstract uses "we" | P4.4 corrects it |
| The funders | No funding statement exists in the software repository | The author |

## Items that were found in the software, not in the paper

| Finding | Issue |
| --- | --- |
| The README quick start cannot be run: placeholder paths, a source install, and no pointer to the examples | `UBC-FRESH/ws4#1471` |
| The published package does not ship the example inputs | `UBC-FRESH/ws4#1472` |

## Re-check after the rebuild, P4.9

The rebuild changed the draft, so the check was re-run on 2026-12-14 against the rebuilt manuscript.

| # | Requirement | Status after the rebuild |
| --- | --- | --- |
| 1 | The publisher's template | Met, with the same limit: the class is used, and the submission template is applied in P5.1 |
| 2 | Public code on GitHub | Met |
| 3 | `README.md` and a licence file | Met |
| 4 | The five main sections | Met. The illustrative example is now a results section on real instances |
| 5 | The code metadata table | Met |
| 6 | 4,000 words and six pages of main text | Met. About 3,300 words; the main text and figures occupy the middle of a fifteen-page compile |
| 7 | At most six figures | Met. Five |
| 8 | An abstract of about 100 words | Met. Exactly 100 |
| 9 | Keywords | Met |
| 10 | CRediT author contributions | Met, pending the author's confirmation of the roles |
| 11 | Declaration of generative AI use | Met |
| 12 | Acknowledgements | Partly met. The funders remain the author's |
| 13 | References and citation syntax | Met. 25 references, every one cited, and every DOI confirmed through Crossref |
| 14 | Declaration of competing interest | Met, pending the author's confirmation |
| 15 | Data availability | Met. The statement names the instance repositories, the software, and the result tables |
| 17 | Motivation content | Met, and now cites the WS3 paper and the review for the field context |
| 18 | Software description content | Met, with the architecture figure and the command listing |
| 19 | Illustrative examples | Met, and replaced by results on eight real instances |
| 20 | Impact content | Met, including commercial use and spin-offs |
| 21 | Conclusions | Met |
| 22 | Every claim traces to a record | Met. The claim table in `paper/README.md` covers the rebuilt draft |
| 23 | No results from the group's other manuscripts | Met |
| 24 | The voice matches the author list | Met |

Two items moved from the software to the paper: the example inputs and the schedule grammar are now
stated in the manuscript, and the two documentation defects remain tracked as `UBC-FRESH/ws4#1471`
and `UBC-FRESH/ws4#1472`.
