# Review log

Status: P4.4 record
Date: 2026-12-14
Draft reviewed: `paper/paper.tex` at the Phase 3 merge, commit `7696946`
Draft after revision: this branch
Related: `notes/review/template-check.md`, `notes/review/internal-review.md`,
`notes/review/fresh-eyes.md`, `notes/review/review-package.md`

Every finding from the three reviews, its decision, and where it was applied.

## Template and guide check

| # | Finding | Decision | Applied |
| --- | --- | --- | --- |
| T10 | No CRediT contribution statement | Accept | A statement was added after the conclusions, with the roles proposed in `notes/authorship.md` |
| T14 | No declaration of competing interest | Accept | A declaration was added. The author confirms it |
| T15 | No data availability statement | Accept | A statement was added, naming the repository and the tag that hold the example inputs |
| T19 | A reader cannot run the example from the listing alone | Accept | The example section now names `examples/synthetic/`, the `v0.2.0` tag, and the schedule header, and says the inputs are not in the published package |
| T20 | Commercial use and spin-offs are not addressed | Accept | A sentence was added: none is known to the author |
| T24 | The abstract uses "we" in a single-author paper | Accept | Changed to "The paper describes" |
| T12 | The funders are missing | Open | The author supplies them. No funding statement exists in the software repository |

## Internal review

| # | Finding | Decision | Applied |
| --- | --- | --- | --- |
| R1 | The download figures were dated to submission rather than to the record | Accept | The sentence now says the figures were read on 2026-12-14 and describes the preceding month, week, and day |
| R2 | "the paper states it plainly" is self-referential | Accept | The clause was removed |
| R3 | Three capability descriptions are sourced from the software's documentation, not from a run | Accept | They are now in the claim table in `paper/README.md`, with their source |
| R4 | The route sentence ended in an inference | Accept | The clause was removed, leaving what the subsystem does |
| R5 | The optimisation sentence ended in an inference from seed recording | Accept | The clause was removed |
| R6 | The paper describes a search engine that was never run | Accept | A sentence now says no search was run and that the paper makes no claim about search behaviour or performance |
| R7 | The example section does not say where the inputs are or what a schedule file looks like | Accept | Covered by T19 |

## Fresh-eyes walkthrough

| # | Finding | Decision | Applied |
| --- | --- | --- | --- |
| F1 | The paper does not say where the example inputs are | Accept | Covered by T19 |
| F2 | The paper does not state the schedule grammar | Accept | Covered by T19 |
| F3 | The published package does not ship the example inputs | Accept, in the software repository | Tracked as `UBC-FRESH/ws4#1472` |
| F4 | The README quick start cannot be run | Accept, in the software repository | Tracked as `UBC-FRESH/ws4#1471` |

## Claim check after the revision

Every number and every factual statement in the revised draft was checked against its record.

| Claim | Record | Result |
| --- | --- | --- |
| 700.0, 700.0, 712.5, 725.0, 340.0, 360.0, 380.0 | `notes/reference/verification-run.md` | Matches |
| Fourteen commands, nine Parquet tables, a manifest, and a valid dataset | The same record | Matches |
| The fresh run reproduces the recorded values | The reproduction check in the same record | Matches |
| 25 downloads in the preceding month, one in the week, none in the day, read on 2026-12-14 | `notes/reference/impact-evidence.md` | Matches |
| One star, no forks, 933 issues, four of them from accounts other than the maintainer | The same record | Matches |
| Seven public dependent repositories, five of them model instances for named estates | The same record | Matches |
| 23 studies from 2005 to 2024, mostly mixed-integer programming or GIS models, no independent validation | The review, read in its preprint | Matches |
| The WS3 paper names the WS4 prototype and describes post-hoc allocation | The WS3 paper, read in its preprint | Matches |
| The spatial, route, and optimisation subsystems exist as described | The WS4 scope note and release notes | Matches, as documentation rather than as a run |
| `v0.2.0`, commit `7ec919ee`, Apache-2.0, and the documentation site | `notes/reference/claim-basis.md` and `ws4-venue-readiness.md` | Matches |

Two statements in the revised draft are the author's to confirm rather than the agent's to verify:
the CRediT roles, and the declaration that there are no competing interests. Both are marked in
`paper/README.md`.

## Limits after the revision

- Abstract: 87 words, against "about 100".
- Main text: about 2,240 words, against 4,000.
- Figures: 2, against 6.
- Tables: 3, which the template excludes from the page count.
- Compile: ten pages in the `elsarticle` class, with the metadata table on page 2, the five sections
  across pages 3 to 9, and the references on page 10. The template asks that the word limit take
  priority over the page count, and the submission template may paginate differently.

## What is still open

- The human fresh-eyes test, which the agent cannot run.
- The author's own review and sign-off.
- The funders.
- The author's confirmation of the CRediT roles and the competing-interest declaration.
