# Milestone verification

Dataset `subset_1000`: 1000 blocks, 1797 fragments, 12,850.1 ha, 3496 topology edges.

## 1. Schedule transfer

| Arm | Header | Rows | Blocks | Blocks in dataset | Rows beyond horizon |
| --- | --- | --- | --- | --- | --- |
| c0 | block_id,treatment,offset | 0 | 0 | 0/0 | 0 |
| s1 | block_id,treatment,offset | 160 | 160 | 160/160 | 107 |
| s2 | block_id,treatment,offset | 208 | 208 | 208/208 | 128 |
| s3 | block_id,treatment,offset | 150 | 150 | 150/150 | 102 |

| Run | Scheduled blocks in horizon | Harvest events | Blocks harvested | Harvested outside the horizon schedule | Latest harvest year |
| --- | --- | --- | --- | --- | --- |
| c0-fire-fix-seed301 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-fix-seed302 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-fix-seed303 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-fix-seed304 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-fix-seed305 | 0 | 0 | 0 | 0 | -1 |
| s1-fire-fix-seed301 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-fix-seed302 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-fix-seed303 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-fix-seed304 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-fix-seed305 | 53 | 10 | 53 | 0 | 9 |
| s2-fire-fix-seed301 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-fix-seed302 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-fix-seed303 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-fix-seed304 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-fix-seed305 | 80 | 10 | 80 | 0 | 9 |
| s3-fire-fix-seed301 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-fix-seed302 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-fix-seed303 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-fix-seed304 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-fix-seed305 | 48 | 10 | 48 | 0 | 9 |

Verdict: **pass**. Every schedule uses the `offset` header the pinned revision requires, every scheduled block exists in the dataset, no harvest event falls outside the process horizon, and every harvested block is scheduled inside that horizon. The schedules carry rows beyond the horizon because they were optimised over 30 years; those rows are not harvested in a 10-year run.

## 2. Fragment identifiers

Fragment identifiers in the event logs that are absent from the dataset: **0**.

Verdict: **pass**.

## 3. Spatial consistency

Block edges in the topology file: 3496, of which **0** have an endpoint outside the dataset.

Fragment-level fire edges recomputed here from that topology and the dataset's fragment-to-block map: **12121**. Edges reported by the process runs: [12121].

Blocks reported by the process runs: [1000], against 1000 unique block identifiers in the dataset.

Verdict: **pass**.

The runs report `fragments` as [3778] against 1797 fragment rows in the dataset. That field counts cohort rows, not fragments, so it is not a spatial inconsistency, but the label misleads anyone reading the run metadata. It is filed as `UBC-FRESH/ws4#1482`.

## 4. State conservation

| Run | Engine burned ha | Distinct fragments burned ha, whole run | Ratio | Estate ha | Harvest ha |
| --- | --- | --- | --- | --- | --- |
| c0-fire-fix-seed301 | 31,810.3 | 9,868.0 | 3.22 | 12,850.1 | 0.0 |
| c0-fire-fix-seed302 | 37,490.7 | 9,916.5 | 3.78 | 12,850.1 | 0.0 |
| c0-fire-fix-seed303 | 36,837.3 | 10,045.4 | 3.67 | 12,850.1 | 0.0 |
| c0-fire-fix-seed304 | 39,683.7 | 9,872.5 | 4.02 | 12,850.1 | 0.0 |
| c0-fire-fix-seed305 | 38,069.5 | 10,043.2 | 3.79 | 12,850.1 | 0.0 |
| s1-fire-fix-seed301 | 29,224.6 | 9,813.3 | 2.98 | 12,850.1 | 559.1 |
| s1-fire-fix-seed302 | 38,052.0 | 9,982.2 | 3.81 | 12,850.1 | 559.1 |
| s1-fire-fix-seed303 | 35,769.0 | 9,890.4 | 3.62 | 12,850.1 | 559.1 |
| s1-fire-fix-seed304 | 37,719.1 | 9,867.9 | 3.82 | 12,850.1 | 559.1 |
| s1-fire-fix-seed305 | 36,719.5 | 9,932.2 | 3.70 | 12,850.1 | 559.1 |
| s2-fire-fix-seed301 | 30,980.0 | 9,784.8 | 3.17 | 12,850.1 | 582.2 |
| s2-fire-fix-seed302 | 37,979.5 | 10,003.5 | 3.80 | 12,850.1 | 582.2 |
| s2-fire-fix-seed303 | 35,211.4 | 9,876.2 | 3.57 | 12,850.1 | 582.2 |
| s2-fire-fix-seed304 | 47,788.6 | 9,379.2 | 5.10 | 12,850.1 | 582.2 |
| s2-fire-fix-seed305 | 35,873.6 | 10,060.5 | 3.57 | 12,850.1 | 582.2 |
| s3-fire-fix-seed301 | 30,985.0 | 9,817.7 | 3.16 | 12,850.1 | 412.3 |
| s3-fire-fix-seed302 | 39,413.4 | 9,596.0 | 4.11 | 12,850.1 | 412.3 |
| s3-fire-fix-seed303 | 35,575.7 | 9,836.7 | 3.62 | 12,850.1 | 412.3 |
| s3-fire-fix-seed304 | 33,436.1 | 9,670.6 | 3.46 | 12,850.1 | 412.3 |
| s3-fire-fix-seed305 | 37,973.7 | 9,927.7 | 3.83 | 12,850.1 | 412.3 |

Verdict: **pass with a recorded defect**. The distinct-fragment burned area and the harvested area never exceed the estate, but the engine's burned-area account does, because it counts a fragment once per propagation event. The defect is filed as `UBC-FRESH/ws4#1481`.

The distinct column counts each fragment once however many offsets it burned in, which is the quantity that has to stay inside the estate. The results table reports the same quantity summed per offset, which is the area burned over the horizon and is larger.

## 5. Reproducibility

Repeat of `c0-fire-fix-seed301`: event digest identical, evaluation file identical.
`c0-fire-fix-seed302` (same arm, different seed): event digest different.

Verdict: **pass**.

## 6. Account semantics

| Arm | Standing m3, conventional managed, first offset | Standing m3, process bridge, first offset | Standing m3, conventional managed, last offset | Standing m3, process bridge, last offset | Harvest m3, conventional, horizon | Harvest ha, process | Harvest events, process |
| --- | --- | --- | --- | --- | --- | --- | --- |
| c0 | 916,233 | 1,315,784 | 1,005,690 | 427,071 | 0 | 0.0 | 0 |
| s1 | 906,515 | 1,302,941 | 912,806 | 409,930 | 90,797 | 559.1 | 10 |
| s2 | 912,858 | 1,310,739 | 917,287 | 390,400 | 85,956 | 582.2 | 10 |
| s3 | 910,644 | 1,309,632 | 934,992 | 405,289 | 68,630 | 412.3 | 10 |

`bridge.volume_m3` is a standing-volume state account, not a harvested-volume account. It is computed per offset from the compiled track age-to-volume curves, with `merchantable_fraction` 1.0 and a default rate of 0 for a species that has no curve, and the bridge module documents itself as provisional and not calibrated to observed data. The conventional standing account covers managed area only, so the two are not expected to agree even at the first offset.

The process path reports harvest as area and event count. It has no harvested-volume account, so the even-flow band the three schedules were optimised against cannot be checked on the process path; only the conventional replay can check it.

The conventional replay carries no disturbance, so its standing volume grows while the process bridge falls. That divergence is the effect of the stochastic fire regime, not a disagreement between two calculations of the same quantity.

The two process state views are not a fixed multiple of one another. In the control run the ratio of `bridge.volume_m3` to `state.biomass_t` moves from 2.00 to 1.33 m3 per tonne across the horizon. The documented 0.5 t/m3 density and 1.5 expansion factor apply where biomass is derived from compiled volume curves; they do not enter `bridge.volume_m3`.

Verdict: **recorded**. The accounts are what the pinned revision defines them to be, and the differences from the conventional replay are explained rather than reconciled. The missing harvested-volume account is a capability gap on the process path, not a defect in these runs.

