# Internal review

Status: P4.3 record
Date: 2026-12-14
Reviewer: the agent that wrote the draft
Scope: the manuscript at the Phase 3 merge, checked against the venue requirements, the claim
records, and the checklist in `notes/review/review-package.md`

This review is not a substitute for the author's review, and it is not a fresh-eyes test. The agent
wrote the draft, so it cannot be surprised by it. It can check the draft against the requirements
and against the records, and it did.

## Findings

Findings from the template and guide check are in `notes/review/template-check.md`. This note adds
the findings that come from reading the draft against its own records.

| # | Finding | Severity | Recommendation |
| --- | --- | --- | --- |
| R1 | The impact section says the package recorded 25 downloads "in the month before submission". The figure was read on 2026-12-14, and submission is planned for 2027 | High | Date the figure to the record, not to the submission |
| R2 | The impact section says "the paper states it plainly", which is self-referential | Low | Remove the clause |
| R3 | Three capability descriptions are sourced from the software's own documentation and were not exercised in a run: the spatial subsystem, the road and route subsystem, and the optimisation engine | Medium | Add them to the claim table with their source, so the claim-to-record rule covers them |
| R4 | The route sentence ends "so that a schedule is evaluated with the cost of reaching it", which is an inference from the subsystem's description | Low | Soften to what the subsystem does |
| R5 | The optimisation sentence ends "so a search can be repeated", which is an inference from seed recording | Low | Soften to what is recorded |
| R6 | The paper describes a search engine that was never run for the paper | Medium | Say so in the text, so a reviewer does not expect a search result |
| R7 | The example section does not say where the inputs are or what a schedule file looks like | High | State the repository path, the tag, and the schedule header |

## What the review did not find

- No claim without a record. Every number in the draft was traced to
  `notes/reference/verification-run.md`, `notes/reference/impact-evidence.md`, or
  `notes/reference/claim-basis.md`.
- No result from the group's other manuscripts.
- No performance claim. The route-event cache speedup is absent, and no search was run.
- No citation without a bibitem, and no bibitem without a citation.

## Disposition

R1 to R7 are accepted and applied in P4.4, and the decisions are recorded in
`notes/review/review-log.md`. The findings from the template check are applied in the same change.
