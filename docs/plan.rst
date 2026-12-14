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
fragments retain forest state, blocks are management decision units, and configured adjacency,
patch and network accounts can enter schedule evaluation rather than only post-processing.
Finite penalties do not guarantee hard-constraint feasibility.

Scope
-----

The paper announces software. It does not report research results, it does not quote the lab's other
manuscripts, and it does not claim performance or adoption that is not backed by a record in
``notes/reference/``.

Venue and timing
----------------

The paper is an Original Software Publication in SoftwareX. The maintainer chose it on
2026-12-14, and the decision is in ``notes/adr/0004-softwarex-venue.md``. The requirements are in
``notes/reference/softwarex-requirements.md``, and the comparison with the other venues is in
``notes/reference/venue-comparison.md``. SoftwareX is in Scopus and listed in Web of Science, it has
no public-development-history gate, and it asks for a 4,000-word paper with five mandatory sections
and a code metadata table. The submission date is set by evidence readiness, not by a venue gate.

Where the manuscript lives
--------------------------

The manuscript is drafted here and submitted from here. The journal requires the software to be on
GitHub, because it forks the repository, and the paper's metadata table points at the WS4 repository
and the named code version. See ``notes/adr/0002-manuscript-location.md``.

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
     - Every claim has a record, the worked example runs, and every venue requirement is met
   * - P3
     - Manuscript
     - A complete draft in the journal's template, within 4,000 words
   * - P4
     - Internal review
     - Template check, fresh-eyes install, and co-author sign-off
   * - P5
     - Submission and review
     - Submitted, reviewed, answered, and the tagged release matches the metadata table
   * - P6
     - Publication and maintenance
     - The software cites the paper, the announcement is out, and the cadence is set

Evidence discipline
-------------------

Every sentence in the manuscript that asserts behaviour, performance, or adoption traces to a record
in ``notes/reference/``, with the command that produced it, the date, and the output. A claim without
a record is cut, not softened.
