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

The venue is the maintainer's decision in P1.1, and the evidence is in
``notes/reference/venue-comparison.md``. The recommended default is a Methods Paper in the Canadian
Journal of Forest Research, with an optional short software paper as a companion. The first proposal
named the Journal of Open Source Software; that journal is not in Web of Science or Scopus, and its
six-month public-history gate would delay submission to mid-April 2027. The proposal is in
``notes/adr/0003-target-venue.md``.

Where the manuscript lives
--------------------------

The manuscript is drafted here. JOSS requires the paper to be hosted together with the software, so
the submission copy is synced into the WS4 repository when JOSS is part of the plan. A domain
journal does not require that, although the described release still needs an archive DOI. See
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
