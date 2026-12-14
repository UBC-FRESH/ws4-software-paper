# Journal of Open Source Software: requirements that shape this plan

Status: reference, re-verify before submission
Retrieved: 2026-12-12
Sources: <https://joss.readthedocs.io/en/latest/submitting.html>,
<https://joss.readthedocs.io/en/latest/review_checklist.html>

This note paraphrases the venue rules in our own words. It is a working summary, not a copy of the
venue's text. Venue policy changes: re-read both pages at the start of P5.1 and record the new date.

## Submission requirements

- The software must be open source under an OSI-approved license, in a repository that anyone can
  clone, browse, and open issues against without registering or paying.
- The software must have an obvious research application, and the submitting author must be a major
  contributor with a GitHub account.
- The paper must not focus on new research results obtained with the software.
- The paper files (`paper.md`, the bibliography, and any figures) must be hosted in a Git repository
  together with the software. A short-lived branch that is never merged is allowed, provided it is
  created from the default branch so that it also carries the submitted source code.
- The paper is written in Markdown as `paper.md`, with a title, summary, author names, affiliations,
  and key references.

## Pre-review screening

A submission that fails any of the first four gates is desk-rejected and may be resubmitted later.

1. **Sufficient public development history.** The repository must have been public for more than six
   months before submission, with active development across that period. The venue runs automated
   checks on the distribution of commits; a repository dump does not count as history.
2. **Demonstrated research impact.** There must be evidence that the software is used for research,
   at minimum by its own developers and ideally by others. Statements about future use do not count.
3. **Good open-source practices.** For a multi-author project this means issues, pull requests, and
   public discussion. For a single-author project, several indicators must be present at once: a
   meaningful commit history over time, tagged releases or a changelog, tests and continuous
   integration, clear documentation, a contributing guide, and stated support or governance
   expectations.
4. **Iterative development over time.** The history must show refinement through use and feedback,
   not a single burst of commits.

Community engagement beyond the authors is a strong positive signal rather than a gate.

## Required paper sections

The review checklist treats each of these as a required section:

- **Summary**: what the software does and why, for a non-specialist reader.
- **Statement of need**: the problems the software solves, the audience, and its relation to other
  work.
- **State of the field**: how the software compares with other commonly used packages, with a
  build-versus-contribute justification where related tools exist.
- **Software design**: the trade-offs weighed, the architecture chosen, and why it matters.
- **Research impact statement**: evidence of realised impact, such as publications, external use, or
  integrations, or credible near-term significance such as benchmarks and reproducible materials.
- **AI usage disclosure**: any use of generative AI in creating the software, the documentation, or
  the paper. The disclosure must name the tools and versions, where they were used, the nature of
  the assistance, and an assertion that human authors reviewed and validated the output and made the
  core design decisions. Non-disclosure is treated as an ethics breach.
- **References**, cited with the venue's citation syntax.

## Review checklist categories

The checklist a reviewer works through covers: conflict of interest; the code of conduct; general
checks (repository, license, contribution and authorship, scope and significance); development
history and open-source practice; functionality (installation, functional claims, performance
claims); documentation (statement of need, installation instructions, example usage, functionality
documentation, automated tests, community guidelines); and the software paper sections above,
including quality of writing.

## After acceptance

- The authors make a tagged release of the software, deposit a copy of that tag with an archiving
  service such as Zenodo or figshare, obtain a DOI for the archive, and post the version and DOI in
  the review thread.
- Authors are expected to answer reviewer questions within about two weeks and to complete requested
  changes within four to six weeks unless a different window is agreed with the editor.

## Policies that affect the plan

- **Authorship**: financial and purely organisational contributions are not enough on their own;
  active project direction and other non-code contributions count. Co-authors must agree to be
  listed and are accountable for the work.
- **Conflict of interest**: authors disclose potential conflicts at submission.
- **Preprints**: posting a preprint before, during, or after submission is allowed and is not
  treated as prior publication.
- **Web-based software**: tools built around a web experience are in scope when they expose a core
  library or show a high level of rigour in domain modelling and testing, and they must be testable
  by a reviewer on a local machine. WS4 ships an optional web surface, so this clause matters for
  the paper's description of what is being reviewed.

## What this means for WS4

- The public history starts on 2026-10-13, so the six-month gate is the binding constraint on the
  submission date. See `notes/adr/0001-venue-and-submission-window.md`.
- The paper must be hosted with the software, so the manuscript is synced into `UBC-FRESH/ws4` at
  submission. See `notes/adr/0002-manuscript-location.md`.
- The AI usage disclosure is mandatory, and this project's own development used coding agents, so
  the disclosure is a first-class section rather than a footnote. P3.5 writes it from a record kept
  as the work happens.
- The archive DOI does not exist yet. P5.4 creates it after acceptance.
