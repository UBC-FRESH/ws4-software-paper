# Managed-part block eligibility: corrected audit and replacement experiment evidence

Date: 2026-12-24
Task: P4.3 (#36), author review #49, branch `feature/p4-scientific-rebuild`
Handoff: `notes/handoff-block-eligibility.md` (2026-12-24 managed-part update)
Software issue: [UBC-FRESH/ws4#1498](https://github.com/UBC-FRESH/ws4/issues/1498)
Software pull request: [UBC-FRESH/ws4#1499](https://github.com/UBC-FRESH/ws4/pull/1499)
Manuscript issue: [UBC-FRESH/ws4-software-paper#36](https://github.com/UBC-FRESH/ws4-software-paper/issues/36)
Software revision: `0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9`, tree
`5d46c16494e5a367e0ee4344d7c76417c15fd665`
Protocol: `experiments/configs/block_eligibility_replacement_protocol.yaml` (frozen at paper
commit `0832bd5`, before portfolio regeneration, scoring, ranking, or holdout evaluation)
Data dictionary: `paper/results/block_eligibility_replacement/DATA_DICTIONARY.md`
Lock entry: `experiments/instances.lock.yaml`, section
`Managed-part block eligibility replacement (2026-12-24)`

## Outcome

The maintainer-confirmed managed-part semantics are implemented, the review findings on PR
#1499 are fixed, and the full non-overwriting replacement experiment has been run on the pinned
TSA23 and TSA29 1,000-block subsets. All five WS4 PR #1499 checks are green on the execution
revision `0f870cc3`.

- At the base year, **507 of 1,000 TSA23 blocks** (3,829.757 managed ha) and **251 of 1,000
  TSA29 blocks** (1,578.242 managed ha) are operable for clear-cut on their managed part under
  the default `block` policy. The values are unchanged from the 2026-12-24 audit.
- The fixed, topology-aware audit shows that the archived constrained (`spatial`) schedules have
  zero opening or green-up violations on both subsets, while the archived unconstrained (`open`)
  schedules **do** violate spatial constraints (TSA23 4–10 opening and 11–53 green-up
  violations; TSA29 5–11 opening and 7–42 green-up violations). Band counts are unchanged
  (TSA23 3 of 16; TSA29 15 of 16). The earlier statement of zero violations for all archived
  schedules was unverified because that audit omitted the topology; it is superseded.
- The regenerated 16-slot TSA23 portfolio has 16 feasible, distinct, independently admissible
  schedules. The regenerated 16-slot TSA29 portfolio has 15 feasible, distinct, independently
  admissible schedules; the infeasible slot `L120-open-s7` is retained with its reason
  (`decade-band-miss`) and was not retargeted or replaced.
- Stochastic screening used 320 TSA23 runs (16 schedules × 20 tapes, seeds 301–320) and 300
  TSA29 runs (15 admissible schedules × 20 tapes, seeds 601–620); all completed. Holdout
  evaluation used the frozen disjoint seeds TSA23 801–830 and TSA29 901–930 (60 runs per
  subset, all completed). Fire-off checks matched conventional replays for all 16 + 15
  admissible schedules, and the 20-tape no-action control produced zero harvest on both subsets.
- Under the protocol's uncalibrated fire stress test, deterministic 30-year feasibility does not
  imply stochastic first-decade attainment. TSA23 screening mean harvest is far below the
  deterministic replay because whole blocks become inoperable under fire-affected ages and are
  refused (mean refused fraction of managed area 66.3% and 83.9% for the two selected
  schedules). Fire-off seed-1 refusals are much smaller but not zero for every schedule: TSA23
  `L120-spatial-s42` refuses 14.574 ha (3.2% of managed area) and `L120-open-s7` 0 ha; TSA29
  `L120-spatial-s7` refuses 0.513 ha (0.26%) and `L120-spatial-s42` 0 ha; across all admissible
  schedules, 8/16 TSA23 and 7/15 TSA29 have nonzero fire-off refusal (0–32.925 ha and 0–10.175
  ha). TSA29 shortfalls are much smaller (5.5% and 6.0%), with screening refusal fractions of
  5.9% and 6.1%.
- Holding the level-1.2 harvest target and `open` spatial policy fixed, the requested additional
  frozen-holdout comparison of TSA23 `L120-open-s42` (optimizer seed 42) against `L120-open-s7`
  (seed 7) gives a harvested-volume difference of **+9,968.4 m3** (95% CI 8,023.2 to
  11,913.7; 29/30 tapes favour `L120-open-s42`) and treated-area difference +46.6 ha (95% CI
  36.8 to 56.4); final-biomass and burned-footprint confidence intervals include zero. Both
  deterministic first-decade volumes are inside the ±5% band: 106,425.5 m3 (`L120-open-s42`)
  and 109,250.6 m3 (`L120-open-s7`).
- On the holdout, TSA23 `L120-spatial-s42` (H1 top) versus `L120-open-s7` (H0 top) differs by
  **+17,090.7 m3** harvested volume (95% CI 15,364.5 to 18,816.9; 30/30 tapes favour
  spatial-s42). For TSA29, H0 and H1 select the same top schedule `L120-spatial-s7`; the
  separate top-two H1 comparison against `L120-spatial-s42` gives a harvest difference of
  **-171.5 m3** (95% CI -853.9 to 511.0; 15/15 tapes split), so this comparison does not
  establish a harvest difference.

No input dataset, fragment membership, block partition, target, reference, source XML or
manuscript prose was changed. No full-estate or fire-regime calibration claim is made.

## Software and verification

| Item | Value |
| --- | --- |
| WS4 pull request | `UBC-FRESH/ws4#1499`, open; merge requires maintainer approval |
| Execution revision / tree | `0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9` / `5d46c16494e5a367e0ee4344d7c76417c15fd665` |
| PR #1499 CI on execution revision | GitHub Actions run `51618343124`; `Quality gates`, `Green dashboard summary`, `Notebook outputs`, `Clean-checkout contract` and `Pre-commit parity` all passed |
| Earlier revision | `b68d274d` implemented the managed-part semantics and passed CI before the review fixes; it is superseded for this evidence by `0f870cc3` |
| Review fix 1 | `ws4/ecosystem/management.py` filters `definitions` with the same `keep` mask as cohort rows, with a mixed accepted/refused batch regression |
| Review fix 2 | `scripts/block_eligibility_audit.py` passes the pinned topology to the simulator and distinguishes unavailable spatial checks from zero; regression checks topology-verified violations |
| Review fix 3 | `scripts/block_eligibility_audit.py` retains final partial-period harvest totals and checks the band only over complete decades; regression covers partial-period harvest |
| Other checks | Fire-off conventional/process parity and managed/unmanaged accounting regressions; full software test/lint/type/docs/dashboard gates green in the PR CI run |
| Nonstandard modes | `strict` (partial-block) and `legacy` (last-row) remain clearly labelled historical audit modes and were not used for any replacement result |

The exact software revision, input hashes and seed sets are recorded in
`experiments/instances.lock.yaml` under the new replacement entry. Prior entries and prior
outputs are preserved.

## Managed-part semantics (controlling)

A fragment/portion is **managed** when its track offers at least one compiled treatment. A
track with no compiled treatments (including retained area) is **unmanaged**. For a block action
at its pre-event state:

- every managed constituent fragment must qualify for the requested treatment (its track offers
  the treatment, its age lies in a compiled window, and eligible rows agree);
- a missing requested treatment on a managed fragment, an out-of-window age, or a conflict
  vetoes the action on the entire managed part of the block;
- unmanaged fragments are outside the intersection, are unchanged by treatment, and contribute
  no treatment products; they do not veto the block;
- a block with no managed fragment has no operable action;
- when every managed fragment qualifies, each eligible managed constituent follows its own
  XML-defined transition; a refused block keeps its state, produces no product and records no
  treated area.

The semantics are implemented in the conventional simulator, optimizer candidate generation,
native kernel, independent chain-prediction walk, process path, Model II trajectory and
factorized descriptors. The earlier literal all-fragment wording and the interim empty-set
result (`4f712804`/`8a361218`, paper commit `67809e3`) are retracted as superseded history.

## Inputs, base year and references (unchanged)

| Item | TSA23 | TSA29 |
| --- | --- | --- |
| Instance / bundle | `UBC-FRESH/femic-tsa23-instance` `data-2026-10-21` runtime bundle, SHA-256 `d7d6a2ae3ac4b17bdb27c2d25f55ed7e36d1893b20b131e1e3496965c642b775` | validated instance `output/patchworks_tsa29_validated/`, `ForestModelXML` SHA-256 `d70d69124864b2abf35c492d05c821e46b6b75ddf3a7c7dc76af869993d76d5a` |
| Inventory base year | built from **2025 provincial VRI** (`VEG_COMP_LYR_R1_POLY_2025`); the TSR checkpoint projects ages to `PROJECTED_DATE=2025-12-31`, so stand ages are at end-2025 / effective 2026 model start. The programmatic compiled runtime bundle has no explicit `ForestModelXML` `year` attribute. FEMIC provenance also records `source_vintage: "2014"` for the official FAIB THLB overlay, which is not the VRI inventory vintage | validated `ForestModelXML` root `year="2026"`; published snapshot source date 2026-04-03 |
| Pinned dataset | `subset_1000`: manifest SHA-256 `671ad7faf71677e17a8aa9030402b64bcdf6196ed825a24624dfdf558ab448ff`; fragments `a09943c96a4eb611c8287ed55e20a69745a0646cf8b3f63fe6a9baf2d7a387c6`; blocks `a6460ad7ab0ac5554775c98bf4961fc920def42994cf25c2cba6afb6ad658db5` | `tsa29_subset_1000`: manifest SHA-256 `d61382371dc0fa67fafce2298798cbb4a4f478069299b0d84303b2ea41b75053`; fragments `a9dd094be71c0250282cf0f10418fd3d3fd5d7dba2e08cd54f12b2b6a342a06c`; blocks `a4010eddf5873910de36137bf3b8d6ff32efc2d5ba118a9a1ce237f6f201bb9d` |
| Pinned topology | `subset_1000/topology.csv`, SHA-256 `fef700246cab564b6a22158b60a42d6ec60fb7bdfbbb93455f5fd854a8b80baa`, 3,496 edges | `tsa29_subset_1000/topology.csv`, SHA-256 `1baa9002e9441b91f378f898ecae12f963527123da08da6c04853b1b384c8a7c`, 2,862 edges |
| Blocks / fragments / area | 1,000 / 1,797 / 12,850.059 ha (managed 8,633.853, unmanaged 4,216.206) | 1,000 / 1,554 / 10,945.602 ha (managed 4,355.599, unmanaged 6,590.003) |
| No-action replay | `ems/base_empty/account_values.csv`, SHA-256 `d4b90b66763ef69b55130dc3fe9e90c982056566e8369b448237212d269f7ae9` | `tsa29_runtime/replay_c0_filtered/account_values.csv`, SHA-256 `694b70fe99bf36421540d720e5a172a4cb7f1d27cbf964242b81ae18ad45cb72` |
| Derived decadal reference | 89,457 m3: increase in `feature.Yield.managed.Total` from offset 0 to 9 of the no-action replay | 27,191 m3: same rule |

The references are the original subset-derived pilot values (not estate AAC) and were not
retargeted. The fire configuration is the documented default graph fire configuration recorded
in the protocol: ignition rate 0.01, spread 0.45, fuel reference 20 t/ha, distance decay 250 m,
wind off, severity uniform [0.2, 1.0], mortality 0.8, snag 0.1, salvage delay 1 year, salvage
volume 1.0 m3/t, batch fire/succession/regeneration enabled, establishment 0.25, max
regeneration age 5, initial biomass 20 t/ha, initial fuel 3 t/ha, juvenile ceiling 25 t/ha;
annual process order fire → succession → management → salvage → regeneration.

## Fixed base-year audit and archived schedules

All outputs are in `paper/results/block_eligibility_replacement/audit_tsa23/` and `audit_tsa29/`,
generated with the pinned topology.

### Base-year operability

| Item | TSA23 `subset_1000` | TSA29 `tsa29_subset_1000` |
| --- | ---: | ---: |
| Blocks / fragments / total area (ha) | 1,000 / 1,797 / 12,850.059 | 1,000 / 1,554 / 10,945.602 |
| Managed / unmanaged area (ha) | 8,633.853 / 4,216.206 | 4,355.599 / 6,590.003 |
| Clear-cut operable blocks (managed area, ha) | **507** (3,829.757) | **251** (1,578.242) |
| Clear-cut vetoed by age/window | 291 | 303 |
| Clear-cut vetoed by missing treatment on managed fragment | 0 | 0 |
| Clear-cut blocks with no managed fragment | 202 | 446 |
| Clear-cut mixed managed eligibility | 0 | 0 |
| Fuel treatment operable blocks (managed area, ha) | 2 (20.565) | not defined |
| Fuel treatment vetoed missing / age | 190 / 606 | — |

Managed area equals operable plus vetoed managed area: TSA23 3,829.757 + 4,804.096 =
8,633.853 ha; TSA29 1,578.242 + 2,777.357 = 4,355.599 ha. Examples of managed and unmanaged
fragments in the same block remain in `audit_*/block_veto_examples.csv`: e.g. TSA23 block 32
has managed fragment 57 (10.752 ha, age 76, track 55, outside the 90–1,000 clear-cut window)
and unmanaged fragment 58 (3.718 ha, track 56) which is outside the intersection; TSA23 block
1 has managed fragment 1 (2.804 ha, age 132, operable) and unmanaged fragment 2 (0.419 ha), so
block 1 is operable on its managed part.

### Archived 16-schedule replay with topology

| Dataset | Schedules | Scheduled area (ha) | Treated area (ha) | Refused managed area (ha) | Unmanaged area (ha) | Harvested volume (m3) | Decades within band | Spatial violations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| TSA23 | 16 | 949.259–2,207.175 | 619.411–1,342.674 | 11.358–420.414 | 237.677–623.403 | 153,309–304,604 | 3 of 16 | `spatial` 0/0; `open` 4–10 openings, 11–53 green-up |
| TSA29 | 16 | 681.392–1,604.572 | 321.913–681.155 | 0.000–81.024 | 357.728–842.394 | 47,497–120,325 | 15 of 16 | `spatial` 0/0; `open` 5–11 openings, 7–42 green-up |

TSA23 schedules meeting all three decade bands are `L060-open-s7`, `L060-spatial-s42` and
`L100-open-s42`. The one TSA29 schedule missing a decade is `L120-open-s7`. These are replays of
archived schedules, not replacement candidates; `open` schedules are unconstrained by design,
but their realized violations are reported rather than hidden. The constrained schedules have
zero realized violations.

## Replacement portfolio generation and admissibility

The 16 original slots per subset are preserved: levels 0.6/0.8/1.0/1.2 × `open`/`spatial`
(40 ha maximum opening, 10-year green-up, repair) × optimizer seeds 42/7; 30-year horizon,
20,000 iterations, 5-minute wall-clock limit, 4 threads, clear-cut only. Manifests are
`experiments/portfolio_replacement_tsa23/portfolio.csv` and
`experiments/portfolio_replacement_tsa29/portfolio.csv`; every slot is retained whether or not
it is admissible, and no slot was retargeted or replaced.

| Dataset | Slots | Feasible and distinct | Independently admissible | Infeasible slot retained | Open-schedule independent spatial counts |
| --- | ---: | ---: | ---: | --- | --- |
| TSA23 | 16 | 16 | 16 | none | 8 open schedules: 3–11 opening and 16–59 green-up violations on treated blocks; 8 spatial schedules: 0/0 |
| TSA29 | 16 | 15 | 15 | `L120-open-s7`: `feasible=False`, `accepted=False`, `admissible=False`, reason `decade-band-miss` (decade 1 = 52,533.7 m3 vs band 32,629.2 m3, allowed 30,997.8–34,260.7; decades 2–3 within band) | 8 open slots: 5–11 opening and 7–42 green-up (including the retained slot); 8 spatial schedules: 0/0 |

Admissibility is verified by an independent 30-year conventional replay under
`--treatment-eligibility block` with the pinned topology
(`admissibility_*.csv`, `candidate_status_*.csv`). A `spatial` schedule must be in band on all
three decades and have zero opening/green-up violations; `open` schedules are unconstrained by
definition but their realized counts are reported. All 16 TSA23 and 15 admissible TSA29
schedules have `admissible=True`.

## Stochastic screening and rankings

Process runs use a 10-year horizon on the screening tapes (TSA23 301–320, TSA29 601–620).
All 320 TSA23 and 300 TSA29 screening runs completed with status `ok`; the 20 no-action control
runs per subset also completed and produced zero harvest. Full per-tape rows are in
`screening_outcomes_*.csv`; refusal events by year are in `refusal_events_*.csv`; annual
trajectories are in `trajectories_*.csv` and `trajectory_summary_*.csv`.

### Overall rankings and selection

| Dataset | H0 top (deterministic decade-1 m3) | H1 top (mean m3; CVaR20; H0 rank) | H1 runner-up (mean; CVaR20; H0 rank) | Selection rule applied |
| --- | --- | --- | --- | --- |
| TSA23 | `L120-open-s7` (109,250.6) | `L120-spatial-s42` (36,830.273; 28,406.412; H0 rank 3) | `L120-spatial-s7` (35,571.335; 29,184.410; H0 rank 4) | H0 and H1 top differ: compare `L120-spatial-s42` with `L120-open-s7` |
| TSA29 | `L120-spatial-s7` (31,451.1) | `L120-spatial-s7` (29,722.553; 27,920.775; H0 rank 1) | `L120-spatial-s42` (29,216.570; 26,988.182; H0 rank 3) | H0 and H1 select the same top: compare top two H1 schedules separately (`L120-spatial-s7` vs `L120-spatial-s42`) |

The screening objective is mean realized first-decade harvested volume (descending, CVaR at
alpha 0.2 as tie-break), not a risk-averse objective. The two H1 rankings agree on the top
schedule only in TSA29. Within fixed spatial/level groups (`ranking_groups_*.csv`,
`summary_by_instance_regime.csv`): TSA23 top schedules agree in 4 of 8 `level_spatial` groups,
1 of 2 `spatial` groups and 1 of 4 `level` groups; TSA29 agrees in 8 of 8, 2 of 2 and 4 of 4
groups respectively. Group rankings are descriptive and are reported alongside, not substituted
for, the overall selection.

### Selected-schedule screening accounting (20 tapes each)

| Dataset / candidate | Deterministic decade-1 (m3) | Screening mean harvest (m3; 95% CI half-width; range) | Shortfall (m3; %) | Attainment (tapes) | Scheduled / managed / harvested / refused-managed / unmanaged area (ha) | Refused fraction of managed | Ineligible managed fragment (ha) |
| --- | ---: | --- | ---: | ---: | --- | ---: | ---: |
| TSA23 `L120-spatial-s42` | 102,435.5 | 36,830.3 ± 2,768.3; 24,923–46,464 | 65,605.2 (64.0%) | 0/20 | 586.0 / 458.2 / 154.5 / 303.7 / 127.8 | 66.3% | 249.1 |
| TSA23 `L120-open-s7` | 109,250.6 | 19,063.6 ± 2,207.9; 10,372–28,279 | 90,187.0 (82.6%) | 0/20 | 658.3 / 485.4 / 78.2 / 407.2 / 172.9 | 83.9% | 354.1 |
| TSA29 `L120-spatial-s7` | 31,451.1 | 29,722.6 ± 539.9; 27,263–31,451 | 1,728.5 (5.5%) | 2/20 | 410.3 / 194.9 / 183.4 / 11.5 / 215.4 | 5.9% | 6.2 |
| TSA29 `L120-spatial-s42` | 31,077.1 | 29,216.6 ± 638.9; 26,518–30,976 | 1,860.5 (6.0%) | 0/20 | 420.3 / 199.6 / 187.4 / 12.2 / 220.6 | 6.1% | 6.2 |

Selected-schedule mean final state and loss-related quantities are in
`selected_screening_accounting.csv`: TSA23 biomass 315,775 / 315,516 t (no-action mean 317,044
t), mortality 965,218 / 977,352 m3, salvage 57,507 / 58,015 m3, unique burned footprint
9,874.5 / 9,901.5 ha; TSA29 biomass 232,257 / 233,531 t (no-action mean 228,184 t), mortality
79,580 / 79,565 m3, salvage 3,331 / 3,327 m3, burned footprint 2,832.8 / 2,818.4 ha.
The unique-fragment burned footprint recomputed from event logs equals the engine footprint
account in every screening, holdout, no-action and fire-off run to the reported precision.

TSA23 species product means illustrate the product accounting (total harvested volume equals
the sum of species product volumes): `L120-spatial-s42` AT 14,084.6, PL 178.6, FDI 9,951.5,
PLI 4,904.0, SX 7,711.6 m3; `L120-open-s7` AT 1,018.3, PL 0.0, FDI 4,993.2, PLI 10,215.5,
SX 2,836.7 m3. TSA29 compiled accounts expose only total harvested volume (no species-specific
product accounts), so species columns are 0.0 for TSA29 and are not interpreted as zero harvest.

### Volume-loss mechanism and area accounting

In the screening fire runs, scheduled area decomposes as managed + unmanaged area, and managed
area decomposes as harvested + block-refused managed area (to 0.001 ha rounding in the rounded
per-tape tables). For TSA23 `L120-spatial-s42`, 303.7 ha of 458.2 managed ha was refused
(66.3%); `L120-open-s7` refused 407.2 of 485.4 managed ha (83.9%). For TSA29 the refused
managed fractions are 5.9% and 6.1%. `status_outside_area_ha` (managed fragments outside the
compiled window on the blocks being scheduled) is 249.1 and 354.1 ha for TSA23 and 6.2 and
6.2 ha for TSA29; `status_absent_area_ha` is the unmanaged scheduled area (127.8, 172.9, 215.4,
220.6 ha) and `status_conflict_area_ha` is zero. Whole-block refusal applies to the entire
managed part of a vetoed block, so refused managed area can exceed the ineligible managed
fragment area itself.

Under fire-off (seed 1), the same selected schedules have much smaller but not all-zero
refusals: TSA23 `L120-spatial-s42` refuses 14.574 ha (3.2% of managed) and `L120-open-s7` 0 ha;
TSA29 `L120-spatial-s7` refuses 0.513 ha (0.26%) and `L120-spatial-s42` 0 ha. Across all
admissible schedules, 8 of 16 TSA23 schedules and 7 of 15 TSA29 schedules have nonzero fire-off
refusal (range 0–32.925 ha and 0–10.175 ha; summary in `fire_off_refusal_summary.csv`). Fire-off
process and conventional harvest, treated area, scheduled area and refused area match exactly,
so the much larger screening refusals (66.3%/83.9% TSA23; 5.9%/6.1% TSA29 of managed area) are
additional fire-regime refusals layered on schedule/age-window refusals that already exist
without fire. Thus at minimum the observed shortfall combines direct fire mortality and salvage
(see mortality and salvage volumes above) with whole-block harvest refusal associated with
changed eligibility under the fire/succession/regeneration process. This is a descriptive
accounting of the mechanism; the experiment does not estimate a causal share for each component
or calibrate the fire regime. The no-action control mean biomass and burned footprint are in
`no_action_control_summary.csv`; the optional unchanged three-arm pilot was not rerun because
the replacement portfolios cover the frozen levels and spatial regimes and archived pilot
outputs are historical, not replacement evidence.

## Holdout comparison (frozen disjoint seeds)

Holdout tapes were frozen in the protocol before scoring: TSA23 801–830 (30 tapes) and TSA29
901–930 (30 tapes), disjoint from screening sets and all previously inspected tape sets.
Each comparison has 30 paired seeds; `holdout_*` files give per-tape values, paired differences
(`first - second`), standard errors, 95% t confidence intervals (`t_{0.975,29}` = 2.0452),
favouring-tape counts, and attainment counts with denominator 30.

| Dataset / comparison (first − second) | Harvested volume (m3) | Treated area (ha) | Final live biomass (t) | Unique burned footprint (ha) | Target attainment (first vs second; denominator) |
| --- | --- | --- | --- | --- | --- |
| TSA23 `L120-spatial-s42` − `L120-open-s7` | +17,090.685 [15,364.484, 18,816.886]; 30/0 tapes | +72.592 [64.620, 80.564]; 30/0 | -3,137.151 [-5,412.940, -861.363]; 12/18 | -0.255 [-40.351, 39.841]; 12/18 | 0/30 vs 0/30; difference 0.0 [0.0, 0.0] |
| TSA29 `L120-spatial-s7` − `L120-spatial-s42` | -171.453 [-853.860, 510.953]; 15/15 tapes | -6.456 [-10.083, -2.829]; 8/22 | -745.455 [-1,320.824, -170.087]; 7/23 | +16.348 [-10.432, 43.128]; 13/15 (2 ties) | 3/30 vs 0/30; difference 0.1 [-0.014, 0.214] |

For TSA23 the H1-selected `L120-spatial-s42` delivers substantially more screening-ranked and
held-out harvest than H0's `L120-open-s7` on every paired tape (and more treated area), while
final live biomass is lower and burned footprint is not distinguishable. This comparison
changes the spatial management policy (spatial vs open) at the same level 1.2 target; it is not
a same-policy comparison. For TSA29 the top two H1 schedules do not differ detectably in
harvested volume or burned footprint on the holdout; `L120-spatial-s42` has slightly more
treated area and final biomass, while `L120-spatial-s7` attained the ±5% realized band on 3 of
30 tapes versus 0 of 30 (confidence interval for the difference includes zero). These are
paired comparisons within the fixed spatial/level selection settings, not a benefit of changing
the ranking rule.

### Additional open-policy holdout comparison (same target and spatial policy)

The requested evaluation of TSA23 `L120-open-s42` used the existing frozen holdout seeds
801–830 (30 paired tapes; all 30 runs `ok`) with the identical 10-year process configuration
(`fire`, default `block` policy, dataset `subset_1000`, schedule SHA-256
`b2d6f66f6284ac1c248cb66747605a77412863eb7ad683d9073058f1755f32d1`, topology
`subset_1000/topology.csv`, no extra flags) and was paired tape-by-tape with the existing
`L120-open-s7` holdout runs. Both schedules hold the harvest target and spatial management
policy constant: both are level 1.2 × 89,457 = 107,348.4 m3 with a ±5% band
(101,981.0–112,715.8 m3) and both use the unconstrained `open` policy; only the optimizer
seed/schedule differs (42 vs 7). Both deterministic first-decade volumes lie inside the band:
106,425.5 m3 (exact fire-off/conventional 106,425.458 m3) for `L120-open-s42` and 109,250.6 m3
(exact 109,250.615 m3) for `L120-open-s7`. Their screening means were 28,768.2 and 19,063.6 m3
(shortfalls 77,657.3 m3 / 73.0% and 90,187.0 m3 / 82.6%).

| Comparison (first − second) | Harvested volume (m3) | Treated area (ha) | Final live biomass (t) | Unique burned footprint (ha) | Target attainment (first vs second; denominator) |
| --- | --- | --- | --- | --- | --- |
| TSA23 `L120-open-s42` − `L120-open-s7` | +9,968.408 [8,023.157, 11,913.660]; 29/1 tapes | +46.626 [36.841, 56.411]; 29/1 | -1,556.098 [-3,987.357, 875.162]; 11/19 | -17.395 [-55.180, 20.389]; 12/18 | 0/30 vs 0/30; difference 0.0 [0.0, 0.0]; 30 paired tapes |

Holding target and spatial policy fixed, `L120-open-s42` yields more harvested volume and treated
area than `L120-open-s7` on 29 of 30 paired holdout tapes. The paired final-biomass and burned
footprint intervals include zero, and neither schedule attained the realized ±5% band on any
holdout tape. This is a same-policy schedule comparison (optimizer seed 42 vs 7), separate from
the selected H0/H1 comparison above that changes spatial policy.

## Fire-off parity, chain prediction and no-action control

- **Fire-off conventional/process parity:** all 16 TSA23 and 15 TSA29 admissible schedules were
  run for 10 years at seed 1 with `--ignition-rate 0` and compared with independent 10-year
  conventional replays under the default block policy. All 31 runs match in harvested product
  volume and treated area (differences reported as 0.0 at 9 decimal places; `matches=1`), with
  fire count 0, `scheduled_area_matches=1` and `refused_area_matches=1`; process and
  conventional scheduled/refused areas agree. Treatment refusal with fire off is not all zero:
  TSA23 `L120-spatial-s42` refuses 14.574 ha of 458.189 managed ha (3.2%) and `L120-open-s7`
  0 ha; TSA29 `L120-spatial-s7` refuses 0.513 ha of 194.870 managed ha (0.26%) and
  `L120-spatial-s42` 0 ha; 8/16 TSA23 and 7/15 TSA29 admissible schedules have nonzero fire-off
  refusal (maximum 32.925 ha for TSA23 `L080-spatial-s42` and 10.175 ha for TSA29
  `L080-open-s42`). Files: `fire_off_parity_tsa23.csv`, `fire_off_parity_tsa29.csv`,
  `fire_off_deterministic_audit.csv`, `fire_off_refusal_summary.csv`.
- **Deterministic harvest volume reporting:** the portfolio manifest stores first-decade
  harvest rounded to 0.1 m3 from the 30-year conventional replay; the fire-off parity tables
  store the exact 10-year process/conventional values to 3 decimals and the difference between
  those two media is 0.0 at 9 decimals. For the selected and additional TSA23 schedules:
  H0-top `L120-open-s7` = 109,250.6 m3 (exact 109,250.615), H1-top `L120-spatial-s42` =
  102,435.5 m3 (exact 102,435.501), and `L120-open-s42` = 106,425.5 m3 (exact 106,425.458);
  TSA29 `L120-spatial-s7` = 31,451.1 m3 (exact 31,451.092) and `L120-spatial-s42` = 31,077.1
  m3 (exact 31,077.116). The earlier GitHub summary wording that attached 102,435.5 m3 to H0
  top is corrected: 102,435.5 is the deterministic volume of H1-top `L120-spatial-s42`; H0-top
  `L120-open-s7` is 109,250.6 m3. `fire_off_deterministic_audit.csv` records both values and
  the rounding difference (absolute value at most 0.049 m3) for every admissible schedule.
- **Chain prediction versus full replay (default block policy):**

| Dataset and schedule | Product cells / max abs difference | Feature cells / max abs difference | Treatment-area cells / max abs difference | Final-state cells / max abs difference |
| --- | --- | --- | --- | --- |
| TSA23 probe (block 1 and 660 treated; blocks 32 and 115 refused) | 50 / 0.0 | 2,449 / 0.0 | 11 / 6.7e-07 | 1,797 / 0 |
| TSA23 archived `L120-open-s42` | 453 / 0.0 | 2,449 / 0.0 | 11 / 5.05e-06 | 1,797 / 0 |
| TSA29 archived `L120-spatial-s7` | 90 / 0.0 | 3,534 / 0.0 | 11 / 9.92e-06 | 1,554 / 0 |

- **No-action control:** 20 screening-seed runs per subset, zero harvest everywhere. TSA23 mean
  biomass 317,043.8 t, fuel 51,251.1 t, snag 2,656.2 t, unique burned footprint 9,891.8 ha,
  mortality 979,506.8 m3, salvage 57,810.3 m3; TSA29 mean biomass 228,184.0 t, fuel 38,599.9 t,
  snag 997.6 t, burned footprint 2,796.2 ha, mortality 79,790.8 m3, salvage 3,285.8 m3.

## Interpretation and limits

1. The managed-part correction is scientifically consequential: the feasible clear-cut set is
   nonempty on both subsets, and the replacement portfolios are largely admissible. The earlier
   empty-set conclusion was an artifact of treating unmanaged retained portions as managed
   constituents; it is retracted.
2. Deterministic 30-year feasibility and stochastic first-decade attainment are separate
   results. Every TSA23 candidate is conventionally feasible, and 15 of 16 TSA29 candidates are;
   nonetheless first-decade realized attainment under the prescribed fire stress test is 0% for
   the selected TSA23 schedules and at most 10% (3 of 30 holdout tapes) for TSA29
   `L120-spatial-s7`.
3. TSA23's large shortfall is associated with whole-block refusal under the fire regime, not
   only with direct fire mortality. Fire-off runs match the conventional deterministic replay
   exactly, including nonzero schedule/age-window refusals for some candidates (8/16 TSA23 and
   7/15 TSA29; selected values above), whereas fire screening runs refuse most TSA23 managed
   area and also show large mortality and salvage volumes. TSA29's managed scheduled area is
   much smaller relative to unmanaged area and its refusal fraction is correspondingly low.
4. The hypothetical graph fire regime is uncalibrated and was not validated against observed
   fire; no calibration or full-estate inference is claimed. The 1,000-block subsets are
   pinned convenience subsets and estimates apply to them, not the full TSA estates.
5. TSA23's public runtime bundle has no explicit `ForestModelXML` year attribute; the 2025 VRI
   source and `PROJECTED_DATE=2025-12-31` projection support an effective 2026 base year, but
   the FEMIC provenance also records a 2014 vintage for the separate FAIB THLB overlay. TSA29's
   validated XML explicitly sets `year="2026"`.
6. Public fragment geometry is incomplete for TSA23 (1,091 of 1,797 subset fragments) and
   TSA29 (1,546 of 1,554); the map figure states the coverage and does not fabricate missing
   geometry. TSA29 compiled accounts lack species-specific product values.
7. Holdout comparisons are paired and descriptive, with 30 pairs; no multiplicity-adjusted
   confirmatory claim is made. The optional unchanged three-arm pilot was not rerun.
8. PR #1499 remains open and unmerged; merge requires maintainer approval. No manuscript prose
   (`paper/paper.tex`, `paper/references.bib`) or editorial figures were edited.

## Deliverables, data dictionary and reproduction

All replacement tables, trajectories, data dictionary and seven vector PDF figures are under
`paper/results/block_eligibility_replacement/`:
`admissibility_*.csv`, `candidate_status_*.csv` / `candidate_status_all.csv`,
`screening_outcomes_*.csv`, `ranking_*.csv`, `ranking_groups_*.csv` /
`summary_by_instance_regime.csv`, `selection_*.csv`, `holdout_outcomes_*.csv`,
`holdout_pairs_*.csv`, `holdout_summary_*.csv` / `holdout_summary_all.csv`,
`holdout_outcomes_tsa23_open.csv`, `holdout_pairs_tsa23_open.csv`,
`holdout_summary_tsa23_open.csv`, `refusal_events_*.csv`, `fire_off_parity_*.csv`,
`fire_off_deterministic_audit.csv`, `fire_off_refusal_summary.csv`,
`no_action_control_*.csv` / `no_action_control_summary.csv`,
`selected_screening_accounting.csv`, `trajectories_*.csv`,
`trajectory_summary_*.csv`, `audit_*/`, chain-parity CSVs, `DATA_DICTIONARY.md`, and figures
`fig_study_area_subsets.pdf`, `fig_harvest_vs_targets.pdf`, `fig_rank_comparison.pdf`,
`fig_paired_differences.pdf`, `fig_state_trajectories.pdf`, `fig_area_accounting.pdf`,
`fig_harvest_trajectory.pdf`. The data dictionary gives units, sign conventions, file and
column definitions, seed sets and derivations.

Reproduction commands (run from the paper branch with WS4 at `0f870cc3` on `PYTHONPATH`;
substitute the pinned runtime/dataset paths):

```
export PYTHONPATH=/path/to/ws4-at-0f870cc3
WS4=/path/to/ws4
python scripts/block_eligibility_audit.py --dataset $TSA23_SUBSET \
    --topology $TSA23_SUBSET/topology.csv \
    --portfolio experiments/portfolio/portfolio.csv --years 30 --examples 40 \
    --out paper/results/block_eligibility_replacement/audit_tsa23 \
    --replay-dir $TSA23_RUNTIME/replacement_audit_replay_tsa23
python scripts/block_eligibility_audit.py --dataset $TSA29_SUBSET \
    --topology $TSA29_SUBSET/topology.csv \
    --portfolio experiments/portfolio_tsa29/portfolio.csv --years 30 --examples 40 \
    --out paper/results/block_eligibility_replacement/audit_tsa29 \
    --replay-dir $TSA29_RUNTIME/replacement_audit_replay_tsa29
python scripts/verify_chain_parity.py --dataset $TSA23_SUBSET \
    --schedule paper/results/block_eligibility/parity_probe_schedule.csv --years 30 \
    --eligibility block --out paper/results/block_eligibility_replacement/parity_probe_tsa23.csv
python scripts/verify_chain_parity.py --dataset $TSA23_SUBSET \
    --schedule experiments/portfolio/sched_L120-open-s42.csv --years 30 \
    --eligibility block --out paper/results/block_eligibility_replacement/parity_old_schedule_tsa23.csv
python scripts/verify_chain_parity.py --dataset $TSA29_SUBSET \
    --schedule experiments/portfolio_tsa29/sched_L120-spatial-s7.csv --years 30 \
    --eligibility block --out paper/results/block_eligibility_replacement/parity_old_schedule_tsa29.csv
python experiments/scripts/build_replacement_portfolios.py --runtime $TSA23_RUNTIME \
    --dataset subset_1000 --replay $TSA23_RUNTIME/base_empty --ws4 $WS4 \
    --out experiments/portfolio_replacement_tsa23 --tag _repl --workers 10
python experiments/scripts/build_replacement_portfolios.py --runtime $TSA29_RUNTIME \
    --dataset tsa29_subset_1000 --replay $TSA29_RUNTIME/replay_c0_filtered --ws4 $WS4 \
    --out experiments/portfolio_replacement_tsa29 --tag _repl --workers 10
python experiments/scripts/verify_portfolio_admissibility.py \
    --portfolio experiments/portfolio_replacement_tsa23/portfolio.csv --runtime $TSA23_RUNTIME \
    --dataset subset_1000 --ws4 $WS4 --years 30 --eligibility block \
    --replay-prefix replacement_admissibility_ \
    --out paper/results/block_eligibility_replacement/admissibility_tsa23.csv
python experiments/scripts/verify_portfolio_admissibility.py \
    --portfolio experiments/portfolio_replacement_tsa29/portfolio.csv --runtime $TSA29_RUNTIME \
    --dataset tsa29_subset_1000 --ws4 $WS4 --years 30 --eligibility block \
    --replay-prefix replacement_admissibility_ \
    --out paper/results/block_eligibility_replacement/admissibility_tsa29.csv
# Plans are committed as experiments/run_matrix_replacement_*.csv; drive each with:
python experiments/scripts/run_plan_parallel.py --matrix $PLAN --record $RECORD --ws4 $WS4 \
    --runtime $RUNTIME --workers $WORKERS
# The open-policy holdout plan uses existing frozen seeds 801-830:
# experiments/run_matrix_replacement_holdout_tsa23_open.csv
# Summaries, trajectories, combined tables, figures:
python experiments/scripts/summarize_replacement.py --runtime $RUNTIME --dataset $DATASET \
    --prefix $PREFIX --portfolio $PORTFOLIO --admissibility $ADMISSIBILITY \
    --screening-record $SCREEN_RECORD --noaction-record $NOACTION_RECORD \
    --fireoff-record $FIREOFF_RECORD --holdout-record $HOLDOUT_RECORD \
    --holdout-selected $SELECTED_FIRST,$SELECTED_SECOND \
    [--additional-holdout-record experiments/run_matrix_replacement_holdout_tsa23_open_recorded.csv \
     --additional-holdout-label open --additional-holdout-selected L120-open-s42,L120-open-s7] \
    --revision 0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9 \
    --out-dir paper/results/block_eligibility_replacement
python experiments/scripts/trajectories_replacement.py --prefix $PREFIX --runtime $RUNTIME \
    --record screen=$SCREEN_RECORD --record holdout=$HOLDOUT_RECORD \
    [--record holdout=experiments/run_matrix_replacement_holdout_tsa23_open_recorded.csv] \
    --record noaction=$NOACTION_RECORD --record fireoff=$FIREOFF_RECORD \
    --out-dir paper/results/block_eligibility_replacement
python experiments/scripts/assemble_replacement_tables.py \
    --results paper/results/block_eligibility_replacement
python experiments/scripts/plot_replacement.py \
    --results paper/results/block_eligibility_replacement \
    --tsa23-fragments $TSA23_PUBLIC_FRAGMENTS --tsa29-fragments $TSA29_PUBLIC_FRAGMENTS \
    --tsa23-boundary $TSA23_BOUNDARY --tsa29-boundary $TSA29_BOUNDARY \
    --tsa23-dataset $TSA23_SUBSET --tsa29-dataset $TSA29_SUBSET
python scripts/dashboard.py
```

Prior `paper/results/block_eligibility/` and commits `a5d91f6`/`c2e452a` remain archived
audit/interim history; `experiments/portfolio_block_tsa23/` and
`experiments/portfolio_block_tsa29/` remain the superseded interim empty-set outputs; the prior
protocol and lock entry are preserved. The earlier empty-set result (`67809e3`) and the
unverified zero-spatial-violation statement are superseded by this evidence.

## Software merge verification (2026-12-24)

WS4 [PR #1499](https://github.com/UBC-FRESH/ws4/pull/1499) was squash-merged to `main` as `c6b10e1afac964c2fa824eb28a27d64cf2493699`. The executed revision remains `0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9`. The pre-merge main revision was `3aa7c16b66e8267173611897a62f406a664d1e14`, which was an ancestor of the tested revision. The GitHub comparisons from that common base to each revision returned the same 30 changed paths; all 30 corresponding file blob SHAs matched. Thus the merged source matches the executed source; no experiments were rerun or relabelled.
