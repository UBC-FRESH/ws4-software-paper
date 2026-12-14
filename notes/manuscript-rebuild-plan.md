# Manuscript rebuild plan

Status: plan, for the maintainer's approval
Date: 2026-12-14
Trigger: the Phase 4 review finding in `notes/review/benchmark-comparison.md`
Related: `notes/reference/instance-inventory.md`, `notes/section-plan.md`, `ROADMAP.md` (Phase 4)

The review compared the draft with published SoftwareX papers and found it short of the standard:
a toy example, two self-citations, descriptive claims, and prose that describes the paper rather
than arguing a contribution. This plan closes that gap. It is carried inside Phase 4, because the
review is what produced it.

## The target

Measured from MOOSE, ADIOS 2, and TSFEL, and from the four thousand words the template allows.

| Measure | Our draft | Target |
| --- | --- | --- |
| Words | 2,240 | 3,500 to 4,000 |
| References | 2 | 25 to 30 |
| Self-citations | 100 percent | 25 percent or less |
| Figures | 2 | 4 to 6, at least two of them results |
| Example | Two fragments | Several real forest estates, with a results table and a results figure |
| Optimiser evidence | None | At least one search run on a real instance |
| Claims | Descriptive | Quantitative, with the number and its source in the sentence |

## The tasks

### P4.5 Replace the illustrative example with real instances

Run a scripted sweep over instances that span the size range, for example TSA27 at 51,454 ha, TSA02
at 272,286 ha, TSA08 at 1,432,269 ha, and TSA29 at 1,660,053 ha. For each, record the fragment and
block counts, the managed area, the initial standing volume, the target and achieved annual harvest,
the scheduled blocks, the horizon, and the wall clock.

Deliverables: a results table across the instances, and two figures: achieved annual harvest against
target for two or three instances, and standing volume or managed area over the horizon.

The two-fragment synthetic example stays only as a one-sentence scale check, or goes.

Evidence: `notes/reference/instance-inventory.md` already holds the instance list and one verified
run. The sweep is scripted so that every row in the table is reproducible.

### P4.6 Show the optimiser

The paper's claim is that spatial structure participates in optimisation. Nothing in the draft shows
a search. Build target and weight files for at least one instance and run `ws4 optimize`, then report
what the search did: the objective, the constraints it respected, the spatial accounts it wrote, and
the schedule it produced against the one in the instance.

If a search run is not feasible in this environment, say so in the paper and narrow the claim to
what the evidence supports.

### P4.7 Rebuild the reference list

Target 25 to 30 references, with a quarter or fewer self-citations. The list has to cover:

- forest estate modelling, including WS3 and the systems a reader would otherwise use;
- spatially explicit harvest scheduling, classic and current;
- optimisation methods the engine uses: mixed-integer programming, metaheuristics, goal programming;
- the systematic review of forest harvesting operational planning tools;
- comparable open-source tools in adjacent fields;
- the libraries the software depends on;
- the data sources the instances consume, such as the vegetation resource inventory and the timber
  harvestable land base.

Every reference is verified through Crossref, and every reference is cited in the text.

### P4.8 Rewrite the prose

Lead with what the software does and what it achieves, not with what the paper does. Put the number
and its source in the sentence that makes the claim. Cut sentences that describe the paper. Add a
comparison against the alternatives a reader would weigh. Make the Impact section evidence-led, with
external citations for the field's problem and our own numbers only where they are the evidence.

### P4.9 Re-run the checks

After the rebuild, re-run the template check, the claim check, the figure script, and the compile
with the publisher's class. Confirm the word count, the figure count, and the page count.

## Order and dependencies

1. P4.5 and P4.6 first, because the results decide what the paper can claim.
2. P4.7 next, because the reference list is written against the claims.
3. P4.8 last, because the prose follows the evidence.
4. P4.9 after all of them.

## What is already proven

- The instances exist: 34 of them, with official schedules and summaries.
- The published release runs them: TSA02, 70,103 fragments, 100 years, 3.39 s, and an even-flow
  result within 0.4 percent of target.
- The claim basis does not change: the run used `ws4==0.2.0`.

## Risks

| Risk | Mitigation |
| --- | --- |
| The optimiser run needs inputs that do not exist yet | P4.6 builds them, and the plan allows the claim to be narrowed if a search cannot be run |
| The sweep is slow on the largest instances | The sweep records wall clock, and the paper reports it rather than hiding it |
| The reference list grows without being read | Every reference is cited in the text, and the self-citation share is measured |
| The rewrite re-introduces an unsupported claim | P4.9 re-runs the claim check after the rewrite, not before it |

## Out of scope

- Submitting the paper. That is P5.
- Reporting results from the group's other manuscripts.
- Changing the software to make a result look better.
