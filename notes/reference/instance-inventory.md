# Instance inventory: what the paper can actually run

Status: evidence for the manuscript rebuild
Date: 2026-12-14
Related: `notes/reference/verification-run.md`, `notes/reference/claim-basis.md`

The workspace holds 34 compiled WS4 model instances for British Columbia timber supply areas, each
with an official schedule and a schedule summary. This note records what they are, and one run that
was made to prove they work with the published release.

## What is available

| Measure | Range across the 34 instances |
| --- | --- |
| Managed area | 51,454 ha (TSA27) to 1,660,053 ha (TSA29) |
| Initial managed standing volume | 38.6 million m³ to 627.6 million m³ |
| Annual harvest target | 119,791 to 2,937,509 m³ per year |
| Blocks in the official schedule | 721 to 230,767 |
| Schedule feasibility | All 34 summaries report `feasible: true` |

Each instance directory holds `output/ws4_official/` with the compiled dataset, `output/schedules/`
with the schedule, and `output/ws4_schedule_summary_official.json` with the summary read above.

## The verified run

TSA02 was simulated with the published release, `ws4==0.2.0`, from a clean environment.

| Item | Value |
| --- | --- |
| Dataset | `tsa02-tsr-instance/output/ws4_official` |
| Fragments | 70,103 |
| Blocks | 70,103 |
| Managed area | 272,286 ha |
| Initial managed standing volume | 111,221,496 m³ |
| Schedule | `output/schedules/reconstructed_greedy_official.csv`, 12,173 blocks, decadal offsets 0 to 90 |
| Horizon | 100 years |
| Wall clock | 3.39 s |
| Harvest per year | 619,988 to 622,324 m³ |
| Target | 619,746 m³ per year |
| Validation | `ws4 validate` reported the dataset valid |

The run reproduces the instance's own summary: the achieved annual harvest sits within 0.4 percent
of the target across the horizon. A 20-year run of the same instance took 1.45 s.

## What this means for the paper

- The paper's illustrative example can be a real forest estate instead of a two-fragment fixture.
- The paper can report scale: fragments, area, standing volume, scheduled blocks, and wall clock.
- The paper can report a result that matters to a forest planner: an even-flow schedule that meets
  its target across a century.
- The claim basis does not change. The run used `ws4==0.2.0`, which is the release the paper already
  describes.

## What is not yet shown

- No optimisation run. The instances ship schedules and summaries, not target and weight files, so
  `ws4 optimize` needs inputs that have to be built. The paper's central claim is about optimisation
  under spatial constraints, so this gap matters.
- No spatial metrics were reported in the run above: patch size, adjacency, core area, and route
  accounts were not written, because the run passed no topology, patch, or route configuration.
- One instance was run, not several. A table across instances needs the runs to be scripted and
  recorded.
