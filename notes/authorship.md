# Authorship and acknowledgements

Status: author list decided; acknowledgements and the other-contributor check are open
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

## Still open

1. **Acknowledgements.** The funders, the grants, and any specific thanks. The guidelines require a
   specific description rather than a general thank-you, and permission before naming individuals if
   the journal requires it.
2. **The other-contributor check.** The guidelines require that every person who meets the four
   criteria is listed, and that people who contributed without meeting them are named in the
   acknowledgements with a specific description. Two other accounts appear in the WS4 repository:
   `cooperthom` authored 3 issues and `annatobiasz` authored 1. Nothing is known about what they did
   on this paper. The author confirms whether either made a substantial intellectual contribution;
   if so, they are offered the opportunity to review and approve, and the list is revisited.
3. **Written sign-off.** The guidelines say an email thread in which every author confirms the list
   is sufficient, and that silence is not. With one author, this note records his statement; the
   final sign-off happens on the submitted version.
4. **The journal's late-change rules.** The guidelines ask that they are checked before the list is
   frozen. SoftwareX requires CRediT roles; its late-change rules were not read.

## What happens next

P3 fills the front matter from this note. P4.1 checks the pre-submission items that the guidelines
list: every author meets the criteria, the contribution statement matches the manuscript and the
acknowledgements, the order and the corresponding author are recorded, and every author has seen and
approved the submitted version.
