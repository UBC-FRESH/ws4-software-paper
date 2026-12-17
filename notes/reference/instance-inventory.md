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

Managed area is the harvestable portion reported by each instance. It is not the area of the
compiled dataset: for TSA27 the compiled dataset covers 216,217 ha, of which 51,454 ha are managed.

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
times range from 1.3 to 75.5 seconds for a 100-year horizon.

The results file records three size measures, and they are not interchangeable:

| Measure | Meaning | Total across the eight |
| --- | --- | --- |
| Compiled fragments | rows of the compiled dataset, which is what the model simulates | 2,598,507 |
| Source polygons | rows of each instance's own fragment inventory | 1,541,338 |
| Dataset area | sum of the compiled fragment areas | 12,049,346 ha |
| Managed area | the harvestable portion reported by the instance | 4,940,774 ha |

A compiled dataset can hold more fragments than the inventory it was compiled from, so the compiled
count must not be read as a polygon count.

## The search runs

Three optimisation runs were made on TSA27, the smallest instance, with the published release.

| Run | Targets | Start | Iterations | Time | Result |
| --- | --- | --- | --- | --- | --- |
| From scratch | minimum only | empty | 200 | 2.8 s | 91 blocks scheduled, penalties above 2.2 million m$^3$ in every decade |
| Warm start | minimum only | shipped schedule | 3,000 | 3.9 s | Every minimum met, penalty 0, and the search stopped |
| Warm start | plus or minus 5 percent band | shipped schedule | 20,000 | 10.3 s | Nine of ten decades inside the band, penalty 3.27 million down to 1.52 million m$^3$, worst decade 5.39 down to 3.89 million m$^3$, blocks 1,449 up to 2,074 |

The band targets are in the run directory used for the search, and the before and after profiles are
in `paper/search_results.csv`.

## The spatial run

WS4 prices spatial rules in the objective: a run supplies a block topology and the search prices
opening size, green-up, and core area on every candidate move, alongside the account targets.

- The topology was built by `paper/build_topology.py` from the instance's own geometry,
  `tsa27_model_universe_official.gpkg`, which is in a projected metric coordinate system. It holds
  8,144 blocks and 5,355 touching edges, in the `src_block,dst_block,distance_m` format WS4 reads.
- The run used the same warm start and band targets as the search above, with a 40 ha maximum
  opening, a ten-year green-up interval, and a spatial weight of 1.0.

| Measure | Shipped schedule | After 20,000 iterations |
| --- | --- | --- |
| Objective, targets plus spatial penalty | 3,275,570 | 1,530,921 |
| Blocks scheduled | 1,449 | 2,054 |
| Violations | 109, of which 93 opening and 16 green-up | 54, all opening |
| Total violating area | 11,573.5 ha | 8,514.9 ha |
| Largest opening | 1,148.4 ha | 1,148.4 ha |
| Run time | not applicable | 73.6 s |

The search removes every green-up violation and cuts the violating area by 26 percent. It does not
remove the largest opening, because the run prices the rule rather than repairing it; the violations
are listed in the constraint report, and the repair strategy is available and disabled by default.

## The exact lane against the heuristic

The exact lane, `ws4 solve-mip`, needs the `opt` extra. It solves the option-selection model and
states its own boundary: it prices additive targets and optional stand-centred opening rows, and it
does not model green-up, core area, patch distribution, routes, or spread connectivity.

A fair comparison needs both methods on the same dataset, so `paper/subset_dataset.py` built a
1,012-block subset of TSA27, which `ws4 validate` accepts and which reproduces the subproblem the
lane's own `--limit-blocks 1000` selects.

| Run | Objective | Blocks | Status |
| --- | --- | --- | --- |
| Exact lane | 21,374,583, replayed at 21,374,581 | 12 | proven optimal for the option model, 1,108 variables |
| Simulated annealing, 20,000 iterations, same dataset and targets | 21,374,450 | 12 | heuristic |

The heuristic is 0.0006 percent below the option model's optimum. The difference is the model, not
the search: the heuristic prices the simulator's account deltas, which the option model
approximates. On the full instance the option model does not finish within fifteen minutes here.

## A seeded run that does not add up

Two runs with `--seed-greedy` were made and are not reported. In the band-target run the schedule
holds 87 blocks covering 416 hectares, and the product accounts report exactly 2,362,500 m$^3$ in
every one of the ten decades, which is the band maximum to the cubic metre and about 56,000 m$^3$
per hectare. That is not physically possible, so the seeded schedule and the account evaluation
disagree for band targets. The anomaly is reported as an issue in the software repository rather
than used in the paper.

## What is not yet shown

- A bound on solution quality. The runs report penalties and violations, not an optimality gap.
- Patch-size, spread-connectivity, and route targets in a run. They are configured the same way as
  the opening and green-up rules, and this paper does not exercise them.## The exact lane against the heuristic

The exact lane, `ws4 solve-mip`, needs the `opt` extra. It solves the option-selection model and
states its own boundary: it prices additive targets and optional stand-centred opening rows, and it
does not model green-up, core area, patch distribution, routes, or spread connectivity.

A fair comparison needs both methods on the same dataset, so `paper/subset_dataset.py` built a
1,012-block subset of TSA27, which `ws4 validate` accepts and which reproduces the subproblem the
lane's own `--limit-blocks 1000` selects.

| Run | Objective | Blocks | Status |
| --- | --- | --- | --- |
| Exact lane | 21,374,583, replayed at 21,374,581 | 12 | proven optimal for the option model, 1,108 variables |
| Simulated annealing, 20,000 iterations, same dataset and targets | 21,374,450 | 12 | heuristic |

The heuristic is 0.0006 percent below the option model's optimum. The difference is the model, not
the search: the heuristic prices the simulator's account deltas, which the option model
approximates. On the full instance the option model does not finish within fifteen minutes here.

## A seeded run that does not add up

Two runs with `--seed-greedy` were made and are not reported. In the band-target run the schedule
holds 87 blocks covering 416 hectares, and the product accounts report exactly 2,362,500 m$^3$ in
every one of the ten decades, which is the band maximum to the cubic metre and about 56,000 m$^3$
per hectare. That is not physically possible, so the seeded schedule and the account evaluation
disagree for band targets. The anomaly is reported as an issue in the software repository rather
than used in the paper.

## What is not yet shown

- The topology-aware operators. They need a block topology file, which these instances do not ship,
  so the search runs exercised the schedule operators and the target evaluator, not the adjacency
  machinery.
- Spatial metrics in a run: patch size, adjacency, core area, and route accounts were not written,
  because the runs passed no topology, patch, or route configuration.
