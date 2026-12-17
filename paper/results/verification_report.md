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
| c0-fire-seed301 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-seed302 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-seed303 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-seed304 | 0 | 0 | 0 | 0 | -1 |
| c0-fire-seed305 | 0 | 0 | 0 | 0 | -1 |
| s1-fire-seed301 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-seed302 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-seed303 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-seed304 | 53 | 10 | 53 | 0 | 9 |
| s1-fire-seed305 | 53 | 10 | 53 | 0 | 9 |
| s2-fire-seed301 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-seed302 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-seed303 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-seed304 | 80 | 10 | 80 | 0 | 9 |
| s2-fire-seed305 | 80 | 10 | 80 | 0 | 9 |
| s3-fire-seed301 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-seed302 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-seed303 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-seed304 | 48 | 10 | 48 | 0 | 9 |
| s3-fire-seed305 | 48 | 10 | 48 | 0 | 9 |
| c0-nofire-seed301 | 0 | 0 | 0 | 0 | -1 |
| c0-nofire-seed302 | 0 | 0 | 0 | 0 | -1 |
| c0-nofire-seed303 | 0 | 0 | 0 | 0 | -1 |
| c0-nofire-seed304 | 0 | 0 | 0 | 0 | -1 |
| c0-nofire-seed305 | 0 | 0 | 0 | 0 | -1 |
| s1-nofire-seed301 | 53 | 10 | 53 | 0 | 9 |
| s1-nofire-seed302 | 53 | 10 | 53 | 0 | 9 |
| s1-nofire-seed303 | 53 | 10 | 53 | 0 | 9 |
| s1-nofire-seed304 | 53 | 10 | 53 | 0 | 9 |
| s1-nofire-seed305 | 53 | 10 | 53 | 0 | 9 |
| s2-nofire-seed301 | 80 | 10 | 80 | 0 | 9 |
| s2-nofire-seed302 | 80 | 10 | 80 | 0 | 9 |
| s2-nofire-seed303 | 80 | 10 | 80 | 0 | 9 |
| s2-nofire-seed304 | 80 | 10 | 80 | 0 | 9 |
| s2-nofire-seed305 | 80 | 10 | 80 | 0 | 9 |
| s3-nofire-seed301 | 48 | 10 | 48 | 0 | 9 |
| s3-nofire-seed302 | 48 | 10 | 48 | 0 | 9 |
| s3-nofire-seed303 | 48 | 10 | 48 | 0 | 9 |
| s3-nofire-seed304 | 48 | 10 | 48 | 0 | 9 |
| s3-nofire-seed305 | 48 | 10 | 48 | 0 | 9 |
| c0-behaviour-seed301 | 0 | 0 | 0 | 0 | -1 |
| c0-behaviour-seed302 | 0 | 0 | 0 | 0 | -1 |
| c0-behaviour-seed303 | 0 | 0 | 0 | 0 | -1 |
| c0-behaviour-seed304 | 0 | 0 | 0 | 0 | -1 |
| c0-behaviour-seed305 | 0 | 0 | 0 | 0 | -1 |
| s1-behaviour-seed301 | 53 | 10 | 53 | 0 | 9 |
| s1-behaviour-seed302 | 53 | 10 | 53 | 0 | 9 |
| s1-behaviour-seed303 | 53 | 10 | 53 | 0 | 9 |
| s1-behaviour-seed304 | 53 | 10 | 53 | 0 | 9 |
| s1-behaviour-seed305 | 53 | 10 | 53 | 0 | 9 |
| s2-behaviour-seed301 | 80 | 10 | 80 | 0 | 9 |
| s2-behaviour-seed302 | 80 | 10 | 80 | 0 | 9 |
| s2-behaviour-seed303 | 80 | 10 | 80 | 0 | 9 |
| s2-behaviour-seed304 | 80 | 10 | 80 | 0 | 9 |
| s2-behaviour-seed305 | 80 | 10 | 80 | 0 | 9 |
| s3-behaviour-seed301 | 48 | 10 | 48 | 0 | 9 |
| s3-behaviour-seed302 | 48 | 10 | 48 | 0 | 9 |
| s3-behaviour-seed303 | 48 | 10 | 48 | 0 | 9 |
| s3-behaviour-seed304 | 48 | 10 | 48 | 0 | 9 |
| s3-behaviour-seed305 | 48 | 10 | 48 | 0 | 9 |

Verdict: **pass**. Every schedule uses the `offset` header the pinned revision requires, every scheduled block exists in the dataset, no harvest event falls outside the process horizon, and every harvested block is scheduled inside that horizon. The schedules carry rows beyond the horizon because they were optimised over 30 years; those rows are not harvested in a 10-year run.

## 2. Fragment identifiers

Fragment identifiers in the event logs that are absent from the dataset: **0**.

Verdict: **pass**.

## 3. Spatial consistency

Block edges in the topology file: 3496, of which **0** have an endpoint outside the dataset.

Fragment-level fire edges recomputed here from that topology and the dataset's fragment-to-block map: **12121**. Edges reported by the process runs: [12121].

Blocks reported by the process runs: [1000], against 1000 unique block identifiers in the dataset.

Verdict: **pass**.

The run metadata reports `fragments` as [1797] against 1797 fragment rows in the dataset, and `cohorts` as [3778]. The fragment count is checked, so a run whose metadata disagrees with the dataset fails this check. The cohort count is reported for reference; the metadata defect `UBC-FRESH/ws4#1482`, which reported cohort rows under `fragments`, is fixed.

## 4. State conservation

| Run | Event sum ha | Cumulative annual ha | Partial ha | Footprint ha | Independent annual unique ha | Estate ha | Harvest ha |
| --- | --- | --- | --- | --- | --- | --- | --- |
| c0-fire-seed301 | 31,810.3 | 19,584.5 | 11,761.2 | 9,868.0 | 19,584.5 | 12,850.1 | 0.0 |
| c0-fire-seed302 | 37,490.7 | 18,283.1 | 11,453.9 | 9,916.5 | 18,283.1 | 12,850.1 | 0.0 |
| c0-fire-seed303 | 36,837.3 | 19,749.1 | 11,863.7 | 10,045.4 | 19,749.1 | 12,850.1 | 0.0 |
| c0-fire-seed304 | 38,539.9 | 19,183.4 | 11,290.9 | 9,923.3 | 19,183.4 | 12,850.1 | 0.0 |
| c0-fire-seed305 | 38,069.5 | 19,414.1 | 11,765.4 | 10,043.2 | 19,414.1 | 12,850.1 | 0.0 |
| s1-fire-seed301 | 30,923.5 | 19,525.9 | 11,573.8 | 9,826.1 | 19,525.9 | 12,850.1 | 414.8 |
| s1-fire-seed302 | 38,321.5 | 18,336.3 | 11,566.3 | 9,944.6 | 18,336.3 | 12,850.1 | 414.8 |
| s1-fire-seed303 | 36,059.9 | 18,879.8 | 11,564.2 | 9,903.4 | 18,879.8 | 12,850.1 | 414.8 |
| s1-fire-seed304 | 37,798.0 | 18,935.3 | 11,098.2 | 9,906.1 | 18,935.3 | 12,850.1 | 414.8 |
| s1-fire-seed305 | 36,884.7 | 18,589.6 | 11,308.2 | 10,002.8 | 18,589.6 | 12,850.1 | 414.8 |
| s2-fire-seed301 | 31,100.6 | 18,973.9 | 11,476.0 | 9,811.3 | 18,973.9 | 12,850.1 | 420.9 |
| s2-fire-seed302 | 36,698.5 | 18,845.1 | 11,414.0 | 9,914.5 | 18,845.1 | 12,850.1 | 420.9 |
| s2-fire-seed303 | 36,107.7 | 19,622.3 | 11,549.8 | 10,021.0 | 19,622.3 | 12,850.1 | 420.9 |
| s2-fire-seed304 | 37,811.7 | 18,617.9 | 10,956.3 | 9,802.3 | 18,617.9 | 12,850.1 | 420.9 |
| s2-fire-seed305 | 37,887.3 | 18,231.1 | 11,391.4 | 9,659.5 | 18,231.1 | 12,850.1 | 420.9 |
| s3-fire-seed301 | 30,573.5 | 18,953.4 | 11,356.3 | 9,806.6 | 18,953.4 | 12,850.1 | 308.5 |
| s3-fire-seed302 | 39,891.0 | 18,138.6 | 11,571.0 | 9,867.9 | 18,138.6 | 12,850.1 | 308.5 |
| s3-fire-seed303 | 36,647.9 | 19,607.3 | 11,796.6 | 10,018.3 | 19,607.3 | 12,850.1 | 308.5 |
| s3-fire-seed304 | 33,570.7 | 18,370.9 | 10,788.3 | 9,693.8 | 18,370.9 | 12,850.1 | 308.5 |
| s3-fire-seed305 | 37,410.1 | 18,791.6 | 11,488.8 | 9,990.4 | 18,791.6 | 12,850.1 | 308.5 |
| c0-nofire-seed301 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 0.0 |
| c0-nofire-seed302 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 0.0 |
| c0-nofire-seed303 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 0.0 |
| c0-nofire-seed304 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 0.0 |
| c0-nofire-seed305 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 0.0 |
| s1-nofire-seed301 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 414.8 |
| s1-nofire-seed302 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 414.8 |
| s1-nofire-seed303 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 414.8 |
| s1-nofire-seed304 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 414.8 |
| s1-nofire-seed305 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 414.8 |
| s2-nofire-seed301 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 420.9 |
| s2-nofire-seed302 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 420.9 |
| s2-nofire-seed303 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 420.9 |
| s2-nofire-seed304 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 420.9 |
| s2-nofire-seed305 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 420.9 |
| s3-nofire-seed301 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 308.5 |
| s3-nofire-seed302 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 308.5 |
| s3-nofire-seed303 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 308.5 |
| s3-nofire-seed304 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 308.5 |
| s3-nofire-seed305 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 12,850.1 | 308.5 |
| c0-behaviour-seed301 | 113,544.7 | 102,424.1 | 51,591.3 | 11,445.9 | 102,424.1 | 12,850.1 | 0.0 |
| c0-behaviour-seed302 | 135,213.3 | 101,550.3 | 55,996.4 | 11,445.9 | 101,550.3 | 12,850.1 | 0.0 |
| c0-behaviour-seed303 | 102,291.2 | 102,291.2 | 48,695.8 | 11,445.9 | 102,291.2 | 12,850.1 | 0.0 |
| c0-behaviour-seed304 | 102,473.3 | 102,473.3 | 49,263.9 | 11,445.9 | 102,473.3 | 12,850.1 | 0.0 |
| c0-behaviour-seed305 | 102,421.4 | 102,421.4 | 49,286.8 | 11,445.9 | 102,421.4 | 12,850.1 | 0.0 |
| s1-behaviour-seed301 | 112,817.0 | 101,720.3 | 51,233.4 | 11,438.4 | 101,720.3 | 12,850.1 | 414.8 |
| s1-behaviour-seed302 | 134,151.8 | 100,754.9 | 55,528.5 | 11,431.1 | 100,754.9 | 12,850.1 | 414.8 |
| s1-behaviour-seed303 | 101,679.8 | 101,679.8 | 48,402.7 | 11,443.3 | 101,679.8 | 12,850.1 | 414.8 |
| s1-behaviour-seed304 | 101,670.9 | 101,670.9 | 48,869.7 | 11,445.9 | 101,670.9 | 12,850.1 | 414.8 |
| s1-behaviour-seed305 | 101,656.8 | 101,656.8 | 48,913.2 | 11,426.8 | 101,656.8 | 12,850.1 | 414.8 |
| s2-behaviour-seed301 | 112,791.0 | 101,672.0 | 51,237.6 | 11,444.4 | 101,672.0 | 12,850.1 | 420.9 |
| s2-behaviour-seed302 | 134,383.8 | 100,871.9 | 55,643.3 | 11,450.3 | 100,871.9 | 12,850.1 | 420.9 |
| s2-behaviour-seed303 | 101,474.6 | 101,474.6 | 48,311.3 | 11,440.6 | 101,474.6 | 12,850.1 | 420.9 |
| s2-behaviour-seed304 | 101,819.2 | 101,819.2 | 48,937.4 | 11,448.8 | 101,819.2 | 12,850.1 | 420.9 |
| s2-behaviour-seed305 | 101,594.7 | 101,594.7 | 48,896.6 | 11,436.2 | 101,594.7 | 12,850.1 | 420.9 |
| s3-behaviour-seed301 | 112,684.4 | 101,577.5 | 51,191.3 | 11,437.0 | 101,577.5 | 12,850.1 | 308.5 |
| s3-behaviour-seed302 | 134,327.6 | 100,811.0 | 55,614.3 | 11,439.6 | 100,811.0 | 12,850.1 | 308.5 |
| s3-behaviour-seed303 | 101,615.4 | 101,615.4 | 48,393.8 | 11,431.3 | 101,615.4 | 12,850.1 | 308.5 |
| s3-behaviour-seed304 | 101,927.3 | 101,927.3 | 48,991.1 | 11,441.2 | 101,927.3 | 12,850.1 | 308.5 |
| s3-behaviour-seed305 | 101,686.4 | 101,686.4 | 48,971.7 | 11,430.4 | 101,686.4 | 12,850.1 | 308.5 |

Verdict: **pass**. Every run keeps the footprint and the harvested area inside the estate, keeps the partial area at or below the cumulative annual area, keeps the event sum at or above it, keeps the cumulative annual area at or above the footprint, and reproduces the engine's cumulative annual area from an independent count of the distinct fragments in the event log.

## 5. Reproducibility

Repeat of `c0-fire-seed301`: event digest identical, evaluation file identical.
`c0-fire-seed302` (same arm, different seed): event digest different.

Verdict: **pass**.

## 6. Account semantics

Required conventional replay evidence: present for every arm.

| Run | Lane | Arm | Harvest m3, conventional, horizon | Harvest m3, process | Difference m3 | Harvest ha, process | Standing m3, process | Salvage m3 | Mortality m3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| c0-fire-seed301 | fire | c0 | 0 | 0.0 | 0 | 0.0 | 427,071 | 54,611.3 | 943,889.6 |
| c0-fire-seed302 | fire | c0 | 0 | 0.0 | 0 | 0.0 | 399,092 | 58,662.6 | 969,880.5 |
| c0-fire-seed303 | fire | c0 | 0 | 0.0 | 0 | 0.0 | 394,271 | 57,712.2 | 974,315.2 |
| c0-fire-seed304 | fire | c0 | 0 | 0.0 | 0 | 0.0 | 391,449 | 59,272.8 | 977,964.8 |
| c0-fire-seed305 | fire | c0 | 0 | 0.0 | 0 | 0.0 | 405,817 | 57,672.7 | 965,609.4 |
| s1-fire-seed301 | fire | s1 | 90,797 | 35,645.0 | -55,152 | 414.8 | 408,020 | 54,037.9 | 927,580.5 |
| s1-fire-seed302 | fire | s1 | 90,797 | 38,268.7 | -52,529 | 414.8 | 369,718 | 59,147.5 | 960,274.1 |
| s1-fire-seed303 | fire | s1 | 90,797 | 30,618.3 | -60,179 | 414.8 | 385,026 | 56,223.4 | 953,569.4 |
| s1-fire-seed304 | fire | s1 | 90,797 | 36,254.5 | -54,543 | 414.8 | 372,952 | 58,503.6 | 960,280.5 |
| s1-fire-seed305 | fire | s1 | 90,797 | 38,446.4 | -52,351 | 414.8 | 388,585 | 54,240.7 | 944,314.5 |
| s2-fire-seed301 | fire | s2 | 85,956 | 41,178.6 | -44,777 | 420.9 | 400,667 | 53,459.4 | 928,273.6 |
| s2-fire-seed302 | fire | s2 | 85,956 | 35,696.2 | -50,260 | 420.9 | 376,628 | 57,088.3 | 956,436.9 |
| s2-fire-seed303 | fire | s2 | 85,956 | 45,868.9 | -40,087 | 420.9 | 360,865 | 57,943.9 | 961,595.7 |
| s2-fire-seed304 | fire | s2 | 85,956 | 44,651.3 | -41,305 | 420.9 | 374,031 | 57,781.4 | 950,523.9 |
| s2-fire-seed305 | fire | s2 | 85,956 | 46,872.7 | -39,083 | 420.9 | 383,913 | 58,077.7 | 940,684.7 |
| s3-fire-seed301 | fire | s3 | 68,630 | 32,543.3 | -36,087 | 308.5 | 414,948 | 52,777.2 | 923,408.7 |
| s3-fire-seed302 | fire | s3 | 68,630 | 28,590.1 | -40,040 | 308.5 | 377,198 | 58,748.8 | 962,419.0 |
| s3-fire-seed303 | fire | s3 | 68,630 | 27,080.4 | -41,550 | 308.5 | 377,081 | 57,178.6 | 963,647.6 |
| s3-fire-seed304 | fire | s3 | 68,630 | 24,421.9 | -44,208 | 308.5 | 399,947 | 57,363.9 | 946,017.0 |
| s3-fire-seed305 | fire | s3 | 68,630 | 32,821.8 | -35,808 | 308.5 | 388,817 | 54,875.6 | 949,194.0 |
| c0-nofire-seed301 | nofire | c0 | 0 | 0.0 | 0 | 0.0 | 1,456,289 | 0.0 | 0.0 |
| c0-nofire-seed302 | nofire | c0 | 0 | 0.0 | 0 | 0.0 | 1,456,289 | 0.0 | 0.0 |
| c0-nofire-seed303 | nofire | c0 | 0 | 0.0 | 0 | 0.0 | 1,456,289 | 0.0 | 0.0 |
| c0-nofire-seed304 | nofire | c0 | 0 | 0.0 | 0 | 0.0 | 1,456,289 | 0.0 | 0.0 |
| c0-nofire-seed305 | nofire | c0 | 0 | 0.0 | 0 | 0.0 | 1,456,289 | 0.0 | 0.0 |
| s1-nofire-seed301 | nofire | s1 | 90,797 | 90,797.4 | 0 | 414.8 | 1,362,914 | 0.0 | 0.0 |
| s1-nofire-seed302 | nofire | s1 | 90,797 | 90,797.4 | 0 | 414.8 | 1,362,914 | 0.0 | 0.0 |
| s1-nofire-seed303 | nofire | s1 | 90,797 | 90,797.4 | 0 | 414.8 | 1,362,914 | 0.0 | 0.0 |
| s1-nofire-seed304 | nofire | s1 | 90,797 | 90,797.4 | 0 | 414.8 | 1,362,914 | 0.0 | 0.0 |
| s1-nofire-seed305 | nofire | s1 | 90,797 | 90,797.4 | 0 | 414.8 | 1,362,914 | 0.0 | 0.0 |
| s2-nofire-seed301 | nofire | s2 | 85,956 | 85,956.0 | 0 | 420.9 | 1,367,406 | 0.0 | 0.0 |
| s2-nofire-seed302 | nofire | s2 | 85,956 | 85,956.0 | 0 | 420.9 | 1,367,406 | 0.0 | 0.0 |
| s2-nofire-seed303 | nofire | s2 | 85,956 | 85,956.0 | 0 | 420.9 | 1,367,406 | 0.0 | 0.0 |
| s2-nofire-seed304 | nofire | s2 | 85,956 | 85,956.0 | 0 | 420.9 | 1,367,406 | 0.0 | 0.0 |
| s2-nofire-seed305 | nofire | s2 | 85,956 | 85,956.0 | 0 | 420.9 | 1,367,406 | 0.0 | 0.0 |
| s3-nofire-seed301 | nofire | s3 | 68,630 | 68,630.1 | 0 | 308.5 | 1,385,150 | 0.0 | 0.0 |
| s3-nofire-seed302 | nofire | s3 | 68,630 | 68,630.1 | 0 | 308.5 | 1,385,150 | 0.0 | 0.0 |
| s3-nofire-seed303 | nofire | s3 | 68,630 | 68,630.1 | 0 | 308.5 | 1,385,150 | 0.0 | 0.0 |
| s3-nofire-seed304 | nofire | s3 | 68,630 | 68,630.1 | 0 | 308.5 | 1,385,150 | 0.0 | 0.0 |
| s3-nofire-seed305 | nofire | s3 | 68,630 | 68,630.1 | 0 | 308.5 | 1,385,150 | 0.0 | 0.0 |
| c0-behaviour-seed301 | behaviour | c0 | 0 | 0.0 | 0 | 0.0 | 7,810 | 73,726.3 | 1,325,077.4 |
| c0-behaviour-seed302 | behaviour | c0 | 0 | 0.0 | 0 | 0.0 | 6,159 | 67,982.2 | 1,325,091.2 |
| c0-behaviour-seed303 | behaviour | c0 | 0 | 0.0 | 0 | 0.0 | 9,734 | 79,522.4 | 1,330,311.4 |
| c0-behaviour-seed304 | behaviour | c0 | 0 | 0.0 | 0 | 0.0 | 9,131 | 76,771.2 | 1,330,103.9 |
| c0-behaviour-seed305 | behaviour | c0 | 0 | 0.0 | 0 | 0.0 | 9,907 | 77,513.3 | 1,330,318.4 |
| s1-behaviour-seed301 | behaviour | s1 | 90,797 | 15,554.1 | -75,243 | 414.8 | 7,699 | 73,140.1 | 1,309,421.2 |
| s1-behaviour-seed302 | behaviour | s1 | 90,797 | 13,430.7 | -77,367 | 414.8 | 6,072 | 67,332.6 | 1,311,567.1 |
| s1-behaviour-seed303 | behaviour | s1 | 90,797 | 19,485.2 | -71,312 | 414.8 | 9,469 | 78,788.5 | 1,310,808.9 |
| s1-behaviour-seed304 | behaviour | s1 | 90,797 | 17,561.1 | -73,236 | 414.8 | 8,923 | 75,913.0 | 1,312,527.8 |
| s1-behaviour-seed305 | behaviour | s1 | 90,797 | 18,634.5 | -72,163 | 414.8 | 9,631 | 76,625.1 | 1,311,722.2 |
| s2-behaviour-seed301 | behaviour | s2 | 85,956 | 11,403.8 | -74,552 | 420.9 | 7,677 | 73,135.8 | 1,313,645.3 |
| s2-behaviour-seed302 | behaviour | s2 | 85,956 | 9,830.8 | -76,125 | 420.9 | 6,105 | 67,562.6 | 1,315,247.0 |
| s2-behaviour-seed303 | behaviour | s2 | 85,956 | 18,091.6 | -67,864 | 420.9 | 9,454 | 78,733.2 | 1,312,228.8 |
| s2-behaviour-seed304 | behaviour | s2 | 85,956 | 16,659.4 | -69,297 | 420.9 | 8,786 | 76,108.9 | 1,313,568.0 |
| s2-behaviour-seed305 | behaviour | s2 | 85,956 | 17,826.2 | -68,130 | 420.9 | 9,567 | 76,720.2 | 1,312,574.0 |
| s3-behaviour-seed301 | behaviour | s3 | 68,630 | 9,462.9 | -59,167 | 308.5 | 7,633 | 73,203.1 | 1,315,676.6 |
| s3-behaviour-seed302 | behaviour | s3 | 68,630 | 8,912.3 | -59,718 | 308.5 | 6,105 | 67,574.3 | 1,316,130.0 |
| s3-behaviour-seed303 | behaviour | s3 | 68,630 | 13,208.8 | -55,421 | 308.5 | 9,513 | 78,779.2 | 1,317,092.0 |
| s3-behaviour-seed304 | behaviour | s3 | 68,630 | 13,172.5 | -55,458 | 308.5 | 9,006 | 76,223.2 | 1,316,869.7 |
| s3-behaviour-seed305 | behaviour | s3 | 68,630 | 14,217.0 | -54,413 | 308.5 | 9,617 | 76,804.5 | 1,316,183.9 |

Harvested volume is the compiled product account `product.HarvestedVolume.managed.Total.CC`, evaluated on the realized pre-treatment cohort state. The process path reports every compiled product label and does not sum them, because a dataset may report the same volume under more than one label. Standing volume is `bridge.volume_m3`, salvage volume is `salvage.volume_m3`, and fire mortality volume is `mortality.volume_m3`; the four are separate accounts and are never added together.

Every run is checked. In a lane without fire the harvested volume of the process path has to equal the conventional replay exactly; in a lane with fire the two differ, because the realized pre-treatment state differs from the undisturbed conventional state.

Verdict: **pass**.

