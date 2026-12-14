# Manuscript draft

Status: first draft, 2026-12-14
File: `paper.tex`
Venue: SoftwareX, Original Software Publication

This is the working draft of the paper. It is written against the release named in
`notes/reference/claim-basis.md`, and every factual statement in it traces to a record in
`notes/reference/`.

## State

- The five mandatory sections are drafted: Motivation and significance, Software description,
  Illustrative examples, Impact, and Conclusions.
- The CRediT contribution statement, the competing-interest declaration, and the data availability
  statement were added in the Phase 4 revision.
- The abstract is 87 words against the template's "about 100 words". The main text is about 2,240
  words against the 4,000-word limit, measured with figures, tables, the command listing, and the
  references excluded.
- Two figures, against the limit of six: the architecture overview and the account values of the
  example. Both are produced by `paper/make_figures.py` from `paper/example_accounts.csv`, which
  holds the values recorded by the verification run.
- The mandatory code metadata table is complete, including the support email.
- The declaration of generative AI use is drafted, as the publisher requires.
- One item remains marked in the source: the funders in the acknowledgements.

## Compilation

The manuscript compiles with the publisher's document class. `elsarticle.cls` is not installed in
this environment, so it was generated from the CTAN package with `latex elsarticle.ins` and used
through `TEXINPUTS`. Two passes produced a ten-page PDF after the Phase 4 revision: page 1 is the
front matter, page 2 is the metadata table, pages 3 to 9 carry the five sections and the
declarations, and page 10 carries the references. The template excludes metadata, tables, figures,
and references from its six-page limit, and it asks that the word limit take priority over the page
count.

The publisher's own template is applied at submission, in P5.1, because the submission template may
differ from the class used here.

## Claim to evidence

| Claim in the draft | Record |
| --- | --- |
| The command line exposes fourteen commands | `notes/reference/verification-run.md` |
| A dataset compiles to a manifest and nine Parquet tables, and validates | `notes/reference/verification-run.md` |
| The simulator writes a pre-simulation snapshot and one row per offset | `notes/reference/verification-run.md` |
| The synthetic landscape returns 700.0, 700.0, and 712.5 with no schedule | `notes/reference/verification-run.md` |
| A clearcut on block 1 at offset 0 returns 340.0 for the feature account and adds a product account | `notes/reference/verification-run.md` |
| A fresh run reproduces the recorded values | The reproduction check in the same record |
| WS3's spatial representation is a post-hoc allocation that does not enforce adjacency, road-building, or block-shape constraints, and the WS3 paper names the WS4 prototype | The WS3 paper, DOI `10.1016/j.ecoinf.2026.103688`, read in its preprint and recorded in `notes/reference/impact-evidence.md` |
| The 2005 to 2024 review found 23 studies, mostly mixed-integer programming or GIS models, hard-coded to sites, rarely open source, with no independent validation | The review, DOI `10.1080/14942119.2026.2662184`, read in its preprint |
| Seven public repositories depend on WS4, five of them model instances for named estates | `notes/reference/impact-evidence.md` |
| 25 downloads in the last month, one star, no forks, four issues from other accounts | `notes/reference/impact-evidence.md` |
| No published study uses WS4 | The search record in `notes/reference/impact-evidence.md` |
| The release describes no optimality and no allowable-annual-cut guarantee | `notes/reference/claim-basis.md` |
| The feature set the paper describes | `notes/reference/claim-basis.md` |
| The spatial subsystem carries adjacency, topology, patch metrics, and core-area handling | The WS4 scope note and release notes, as documentation rather than as a run |
| The road and route subsystem models access, haul cost, destination eligibility, and exclusive routing | The same two records |
| The optimisation engine is weighted goal programming over a layered search stack, and stochastic search records its seed | The same two records. No search was run for the paper, and the draft says so |
| The example inputs are in the repository at the tag, and not in the published package | `notes/review/fresh-eyes.md`, and `UBC-FRESH/ws4#1472` |
| No commercial use and no spin-off company are known | The author's statement |

## What the draft does not claim

- No performance number. The route-event cache speedup in the release notes was not re-measured, so
  it is dropped rather than cited.
- No published research result from the group's other manuscripts.
- No external adoption beyond the four numbers in the impact section.

## Open items in the draft

One item is marked `\todo{}` in the source: the funders and the grants in the acknowledgements. No
funding statement exists in the software repository, so there is nothing to carry forward.

The sentence about established commercial estate-modelling systems was removed rather than written
from memory. The systematic review does not name them, and the vendor documentation was not read, so
a claim about them would have had no record behind it.

## What the author has to confirm

- The corresponding-author email in the front matter.
- The CRediT roles in the contribution statement.
- The declaration that there are no competing interests.
- The statement that no commercial use and no spin-off company are known.
- The wording of the generative AI declaration, which names the tool and the reason for its use.

## Review state

The Phase 4 review records are `notes/review/template-check.md`,
`notes/review/internal-review.md`, `notes/review/fresh-eyes.md`, and `notes/review/review-log.md`.
The human fresh-eyes test and the author's own review are outstanding.
