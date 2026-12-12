Paper plan
==========

This page is the short form of the plan. The full plan is ``notes/paper-plan.md``, the plan of
record is ``ROADMAP.md``, and the decisions are in ``notes/adr/``.

The paper
---------

A short software paper that announces WS4, the UBC FRESH Lab's spatially explicit forest estate
model. It says what the software does, who it is for, why it exists, how it is designed, and what
research already depends on it.

The claim
---------

WS4 makes spatial structure part of a forest estate model instead of a post-processing step:
fragments are the decision units, blocks aggregate them at runtime, and adjacency, patch structure,
and road access are enforced inside simulation and optimization rather than allocated afterwards.

Scope
-----

The paper announces software. It does not report research results, it does not quote the lab's other
manuscripts, and it does not claim performance or adoption that is not backed by a record in
``notes/reference/``.

Venue and timing
----------------

The default target is the Journal of Open Source Software. Its pre-review gate requires more than
six months of public development history before submission, and the oldest public commit on the WS4
default branch is dated 2026-10-13. The earliest defensible submission is therefore the second half
of April 2027, and the plan targets May 2027. The decision is recorded in
``notes/adr/0001-venue-and-submission-window.md`` and is the maintainer's to confirm.

Where the manuscript lives
--------------------------

The venue requires the paper to be hosted together with the software. The manuscript is drafted here
and synced into the WS4 repository at submission. See
``notes/adr/0002-manuscript-location.md``.

Phases
------

.. list-table::
   :header-rows: 1
   :widths: 12 30 58

   * - Phase
     - Name
     - Outcome
   * - P0
     - Bootstrap
     - The plan of record, the notes, and the issue tree exist, and the dashboard is green
   * - P1
     - Scope and design
     - Venue, claims, authorship, license, and dates are decided
   * - P2
     - Evidence and readiness
     - Every claim has a record, and every venue gap is closed or recorded
   * - P3
     - Manuscript
     - A complete draft with every required section
   * - P4
     - Internal review
     - Checklist self-audit, fresh-eyes install, and co-author sign-off
   * - P5
     - Submission and review
     - Submitted, reviewed, answered, and archived with a DOI
   * - P6
     - Publication and maintenance
     - The software cites the paper, the announcement is out, and the cadence is set

Evidence discipline
-------------------

Every sentence in the manuscript that asserts behaviour, performance, or adoption traces to a record
in ``notes/reference/``, with the command that produced it, the date, and the output. A claim without
a record is cut, not softened.
