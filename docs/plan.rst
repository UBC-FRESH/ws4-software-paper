Paper plan
==========

This page is the short form of the plan. The full plan is ``notes/paper-plan.md``, the plan of
record is ``ROADMAP.md``, and the decisions are in ``notes/adr/``.

The paper
---------

An Environmental Modelling & Software research article introducing and independently evaluating
WS4, the UBC FRESH Lab's spatially explicit forest estate model.

The claim
---------

WS4 makes spatial structure part of a forest estate model instead of a post-processing step:
fragments retain forest state, blocks are management decision units, and configured adjacency,
patch and network accounts can enter schedule evaluation rather than only post-processing.
Finite penalties do not guarantee hard-constraint feasibility.

Scope
-----

The paper reports new controlled experiments on pinned public FEMIC instances, not results from
other manuscripts. The protocol is ``notes/ems-simulation-plan.md``.

Venue and timing
----------------

The maintainer approved EMS on 2026-12-14 (ADR 0006). E0–E6 and author review gate submission;
the former SoftwareX requirements and dates are historical. Exact EMS submission requirements
must be rechecked.

Where the manuscript lives
--------------------------

The manuscript stays here and links pinned code, public data and reproducibility artifacts.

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
     - Historical initial draft; EMS expansion in P4
   * - P4
     - Internal review
     - E0–E6 evaluation, archive, fresh-eyes test and author sign-off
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
