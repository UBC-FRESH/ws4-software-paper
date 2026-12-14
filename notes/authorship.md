# Authorship and acknowledgements

Status: decided and recorded; two inputs remain for the author before submission
Date: 2026-12-14
Related: `ROADMAP.md` (P1.3), `notes/section-plan.md`

This note is the P1.3 deliverable. It records the guidelines that govern the decision, the decision
itself, the criteria applied to each person, and what is still open.

The guidelines document is a lab policy. It is not reproduced in this public repository; this note
cites it and applies it.

## The guidelines

- Document: FRESH Lab Co-authorship Guidelines, Draft v0.1, dated 8 November 2026, owner FRESH Lab,
  maintainer Greg Paradis.
- Read on 2026-12-14. The PDF was extracted to text with `pdftotext -layout`; the extracted text was
  read in full and is not stored in this repository.
- The guidelines state that the target journal's policy takes precedence for that submission, and
  that they do not replace UBC policy, the Tri-Agency Framework, or the journal's author
  instructions.

## The decision

The maintainer stated on 2026-12-14 that the author is himself: **Gregory Paradis**. The author list
is therefore a single author, and the corresponding author is the same person.

## The criteria, applied

The guidelines require all four criteria to hold for each person, per paper. They are adapted from
the ICMJE recommendations.

| # | Criterion | Status for the author | Evidence |
| --- | --- | --- | --- |
| 1 | Substantial intellectual contribution to the conception or design of the work, or to the acquisition, analysis, or interpretation of the data | Met | He directs and authors the work the paper describes: in `UBC-FRESH/ws4`, 792 of the commits across all branches carry his name, he authored 929 of the 933 issues and 510 of the 523 pull requests, and the repository's phases, decisions, and release notes are his |
| 2 | Drafting or critical revision of the manuscript for important intellectual content | Pending | The manuscript does not exist yet. P3 writes it, and the guidelines require him to draft or critically revise it, not to read it for typos |
| 3 | Final approval of the version to be published | Pending | P4.3 and P5.2. The guidelines require every author to have seen and approved the submitted version |
| 4 | Agreement to be accountable for all aspects of the work | Pending | The guidelines treat this as a commitment made at submission: reading the submitted version, approving the final version and the contribution statement, being accountable for the paper as a whole, responding to queries, disclosing conflicts and funding, and reporting errors |

Criteria 2 to 4 are met at the manuscript stage, not now. The guidelines say that someone who meets
criterion 1 and has not yet had the opportunity to review and approve should be given that
opportunity before the list is settled, which is what P4.3 does.

## Author order

With one author, the order question does not arise. The guidelines settle order before submission
and record it in writing; with a single author, this note is that record.

## CRediT contribution statement

The journal requires CRediT roles, and the guidelines require each author to have at least one
specific role that matches what the manuscript describes. The proposal below follows the evidence
above. The author confirms or corrects it; the guidelines say a contribution line is drafted by the
person and confirmed, not written for them.

| Role | Proposed for the author | Basis |
| --- | --- | --- |
| Conceptualization | Yes | The problem statement and the architecture decisions in `UBC-FRESH/ws4` |
| Methodology | Yes | The model design and the decision records the paper describes |
| Software | Yes | The repository history above |
| Project administration | Yes | The phase and issue workflow that produced the software |
| Supervision | Yes | Direction of the work, including the agent-assisted development |
| Validation | Yes | The verification records the paper cites |
| Writing, original draft | Yes | P3, with the agent drafting and the author revising |
| Writing, review and editing | Yes | P4.3 |
| Funding acquisition, Data curation, Formal analysis, Investigation, Resources, Visualization | To confirm | The paper may not involve these; the author decides |

## AI tools

The guidelines say that AI tools are not authors and cannot take responsibility, that their use must
be disclosed as the journal requires, and that substantive use is described in the methods or the
acknowledgements. The publisher requires a declaration before the references. The running record of
agent assistance in `notes/` is the source for that declaration, and the human author remains
responsible for everything in the submitted work.

## The other-contributor check

The guidelines require that every person who meets the criteria is listed, and that people who
contributed without meeting them are named in the acknowledgements with a specific description. Two
other accounts appear in the WS4 repository. What they did is now recorded:

| Account | Activity in `UBC-FRESH/ws4` | Read against the criteria |
| --- | --- | --- |
| `cooperthom` | Three open defect reports: option arrays overflow above 32,767 tracks (#1443); chain helpers disagree with `simulate()` for same-year treatments (#1442); the simulator keys treatments so that only the last age window survives (#1439) | Substantive defect reports against the software. They are not a contribution to the conception or design of this paper, and criteria 2 to 4 cannot hold for a manuscript that does not exist yet |
| `annatobiasz` | One closed defect report: period-indexed `targets.yaml` breaks the web API endpoints (#172) | The same reading |

Recommendation: acknowledge both by name, with the specific defect reports, unless the author judges
that the reports amount to a substantial intellectual contribution to the design of the work. In
that case they are offered the opportunity to review and approve the manuscript, and the author list
is revisited before submission. The guidelines require permission before naming individuals in the
acknowledgements if the journal requires it.

## Acknowledgements

Draft, for the author to confirm:

> The author thanks <name for the account `cooperthom`> and <name for the account `annatobiasz`>
> for defect reports against the simulator and the web API, and for the discussion that followed
> them.

The names are left as placeholders on purpose. The accounts are recorded by handle; the author
supplies the names, and the guidelines require permission before naming individuals if the journal
requires it.

No funding statement exists in `UBC-FRESH/ws4`. A search of the repository's Markdown, reStructuredText,
`CITATION.cff`, and `pyproject.toml` files for acknowledgement and funding language returned nothing
on 2026-12-14, so there is no funding acknowledgement to carry forward. The author supplies the
funders and the grants before submission.

## Still open before submission

1. The funders and the grants, for the acknowledgements.
2. Permission to name the two contributors, if the journal requires it.
3. The author's confirmation of the CRediT roles in the table above.
4. The author's decision on the other-contributor check: acknowledge, or offer the opportunity to
   review and approve and revisit the list.
5. Written sign-off on the submitted version, which the guidelines require from every author.

None of these blocks P2. The manuscript does not exist yet, and the acknowledgements are finalised
with the manuscript in P3.

## What happens next

P3 fills the front matter from this note. P4.1 checks the pre-submission items that the guidelines
list: every author meets the criteria, the contribution statement matches the manuscript and the
acknowledgements, the order and the corresponding author are recorded, and every author has seen and
approved the submitted version.
