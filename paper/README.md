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
- The abstract, the keywords, and the code metadata table are drafted. The table names `v0.2.0`, the
  permanent link, Apache-2.0, git, the languages and dependencies, the documentation link, and the
  support email.
- The declaration of generative AI use is drafted, as the publisher requires.
- The body is about 1,900 words against the 4,000-word limit. That leaves room for the expansion
  listed below, and nothing is padded to fill it.

## Compilation

The draft uses the publisher's document class, `elsarticle`, which is not installed in this
environment. The body was checked by compiling a copy with the `article` class instead, which
succeeded and produced an eight-page PDF with five overfull or underfull boxes, all in the metadata
table and the tables of account values. The publisher's template is applied at submission, in P5.1.

## Claim to evidence

| Claim in the draft | Record |
| --- | --- |
| The command line exposes fourteen commands | `notes/reference/verification-run.md` |
| A dataset compiles to a manifest and nine Parquet tables, and validates | `notes/reference/verification-run.md` |
| The simulator writes a pre-simulation snapshot and one row per offset | `notes/reference/verification-run.md` |
| The synthetic landscape returns 700.0, 700.0, and 712.5 with no schedule | `notes/reference/verification-run.md` |
| A clearcut on block 1 at offset 0 returns 340.0 for the feature account and adds a product account | `notes/reference/verification-run.md` |
| Seven public repositories depend on WS4, five of them model instances for named estates | `notes/reference/impact-evidence.md` |
| 25 downloads in the last month, one star, no forks, four issues from other accounts | `notes/reference/impact-evidence.md` |
| The release describes no optimality and no allowable-annual-cut guarantee | `notes/reference/claim-basis.md` |
| The feature set the paper describes | `notes/reference/claim-basis.md` |
| WS3 is the aspatial predecessor with a post-hoc allocator | The WS4 scope note in `UBC-FRESH/ws4`, read 2026-12-12 |
| The systematic review of forest harvesting operational planning tools | Cited with its DOI |

## What the draft does not claim

- No performance number. The route-event cache speedup in the release notes was not re-measured, so
  it is dropped rather than cited.
- No published research result from the group's other manuscripts.
- No external adoption beyond the four numbers in the impact section.

## Open items in the draft

Each one is marked `\todo{}` in the source.

1. One sentence on the established commercial estate-modelling systems, verified against the
   systematic review and vendor documentation.
2. The architecture figure, matched to the `v0.2.0` module layout.
3. The funders and the grants in the acknowledgements.
4. A citation to a published WS4 research manuscript, once one exists.

## What the author has to confirm

- The corresponding-author email in the front matter.
- The CRediT roles, which the draft does not yet carry.
- The wording of the generative AI declaration, which names the tool and the reason for its use.
