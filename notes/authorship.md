# Authorship and acknowledgements

Status: open, blocked on the maintainer
Date: 2026-12-14
Related: `ROADMAP.md` (P1.3), `notes/section-plan.md`

This note is the P1.3 deliverable. It records what is known, what the journal requires, and what only
the maintainer can decide. It does not propose an author list.

## Why this task is open

- The lab's co-authorship guidelines govern the decision. The document in the workspace is a PDF,
  and this agent cannot read PDF input, so the criteria have not been read.
- The author list is the maintainer's decision, and every co-author must agree to be listed.
- The acknowledgements, including the funders, are the maintainer's to state.

## What the journal requires

- Author contribution roles in CRediT terms: conceptualization, data curation, formal analysis,
  funding acquisition, investigation, methodology, project administration, resources, software,
  supervision, validation, visualization, writing of the original draft, and writing of the review
  and editing.
- A generative AI tool cannot be listed or cited as an author, because authorship carries
  accountability that only a human can carry.
- The declaration of generative AI use sits before the references, and names the tool and the reason
  it was used.

## What the evidence shows, and what it does not

| Fact | Value | Source | Date |
| --- | --- | --- | --- |
| Contributors with commits on the WS4 default branch | 1 (`gparadis`) | `gh api "repos/UBC-FRESH/ws4/contributors?per_page=100"` | 2026-12-12 |
| Authors of the 100 most recent WS4 issues | 97 `gparadis`, 3 `cooperthom` | `gh api "search/issues?q=repo:UBC-FRESH/ws4+type:issue&per_page=100"` | 2026-12-12 |

These are facts about repository activity. They are not evidence of who qualifies for authorship,
and the paper's authors are not necessarily the people who appear in them. The lab's other
manuscripts have other authors, and those records were not read.

## CRediT table to fill

| Author | Conceptualization | Data curation | Formal analysis | Funding acquisition | Investigation | Methodology | Project administration | Resources | Software | Supervision | Validation | Visualization | Writing, original draft | Writing, review and editing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <name> | | | | | | | | | | | | | | | |

## What the maintainer has to supply

1. The applicable version of the lab's co-authorship guidelines, or the criteria to apply.
2. The author list and its order.
3. Written confirmation from each co-author that they agree to be listed.
4. The CRediT roles for each author.
5. The acknowledgements, including the funders and the grants.

## What happens when this is unblocked

The table above is filled, this note records the guideline version that was applied and the date of
each confirmation, and the author list moves into the manuscript front matter in P3.
