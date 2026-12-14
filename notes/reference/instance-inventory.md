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

## The sweep

Eight instances were run through `paper/sweep_instances.py`, which records one row per instance in
`paper/instance_results.csv` and the per-decade harvest in `paper/flow_series.csv`. The instances
are TSA27, TSA31, TSA02, TSA18, TSA23, TSA13, TSA29, and TSA08, chosen to span the size range. Run
times range from 1.5 to 84.8 seconds for a 100-year horizon.

## The search runs

Three optimisation runs were made on TSA27, the smallest instance, with the published release.

| Run | Targets | Start | Iterations | Time | Result |
| --- | --- | --- | --- | --- | --- |
| From scratch | minimum only | empty | 200 | 2.8 s | 91 blocks scheduled, penalties above 2.2 million m$^3$ in every decade |
| Warm start | minimum only | shipped schedule | 3,000 | 3.9 s | Every minimum met, penalty 0, and the search stopped |
| Warm start | plus or minus 5 percent band | shipped schedule | 20,000 | 10.3 s | Nine of ten decades inside the band, penalty 3.27 million down to 1.52 million m$^3$, worst decade 5.39 down to 3.89 million m$^3$, blocks 1,449 up to 2,074 |

The band targets are in the run directory used for the search, and the before and after profiles are
in `paper/search_results.csv`.

## What is not yet shown

- The topology-aware operators. They need a block topology file, which these instances do not ship,
  so the search runs exercised the schedule operators and the target evaluator, not the adjacency
  machinery.
- Spatial metrics in a run: patch size, adjacency, core area, and route accounts were not written,
  because the runs passed no topology, patch, or route configuration.
