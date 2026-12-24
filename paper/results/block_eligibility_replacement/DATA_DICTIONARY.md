# Data dictionary: block eligibility replacement experiment

Date: 2026-12-24
Task: P4.3 (#36), parent #5, branch `feature/p4-scientific-rebuild`
Protocol: `experiments/configs/block_eligibility_replacement_protocol.yaml`
Software: WS4 `0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9`, tree
`5d46c16494e5a367e0ee4344d7c76417c15fd665`
Directory: `paper/results/block_eligibility_replacement/`

## Scope, units and conventions

- Instances: pinned TSA23 `subset_1000` (1,000 blocks, 1,797 fragments, 12,850.059 ha)
  and pinned TSA29 `tsa29_subset_1000` (1,000 blocks, 1,554 fragments, 10,945.602 ha).
- Default treatment eligibility: managed-part `block` policy. Whole-block actions require every
  managed constituent fragment (track offers at least one compiled treatment) to be operable;
  unmanaged fragments (tracks with no compiled treatments) are outside the intersection, remain
  unchanged, produce no treatment products, and do not veto a block. A block with no managed
  fragment has no operable action.
- Units: area in hectares (ha), volume in cubic metres (m3), mass in metric tonnes (t), age and
  time offsets in years from the base year. Offsets are zero-based (`offset` 0 is the first
  year of the 10-year process horizon or the first year of the 30-year conventional replay).
- All areas, volumes, state values, counts and ranks are non-negative totals unless a column
  explicitly names a difference or change. Signed columns: paired differences are
  `first - second`; `volume_shortfall_m3` is `deterministic_decade1_m3 - harvested_volume_m3`
  (positive means realized harvest below the deterministic replay); `rank_change` is
  `h0_rank - h1_rank` (positive means H1 ranks a candidate higher than H0).
- Targets: each level is a multiple of the subset-derived decadal reference (TSA23 89,457 m3;
  TSA29 27,191 m3), with a band of ±5% on every decade (`band_m3` is the centre, not an upper
  bound). A candidate is conventionally feasible when all three 30-year decades lie in the band.
  A stochastic run attains its target when its realized first-decade harvest lies inside the
  same band; `attained` is 1 when attained and 0 otherwise.
- Stochastic horizon: 10 years (first decade of the 30-year schedule). Fire regime is the
  documented default graph fire configuration: ignition rate 0.01, spread probability 0.45,
  fuel reference 20 t/ha, distance decay 250 m, severity uniform [0.2, 1.0], mortality factor
  0.8, snag fraction 0.1, salvage delay 1 year, salvage volume 1.0 m3/t, batch fire,
  succession and regeneration enabled, establishment 0.25, max regeneration age 5, initial
  biomass 20 t/ha, initial fuel 3 t/ha, juvenile ceiling 25 t/ha. Annual process order is fire,
  succession, management/harvest, salvage, regeneration.
- Seeds: screening TSA23 301–320, TSA29 601–620 (20 common tapes per subset); holdout TSA23
  801–830, TSA29 901–930 (30 disjoint paired tapes, frozen in the protocol before screening
  scores were computed); fire-off parity seed 1; no-action control uses the 20 screening seeds.
- Spatial rules for `spatial` schedules: 40 ha maximum opening and 10-year green-up, repair
  strategy; `open` schedules are unconstrained by definition. Opening and green-up violation
  counts are always reported from the independent replay with the pinned topology; for `open`
  they are descriptive (not admissibility constraints) and are never hidden as zero. If a
  check is not performed, `spatial_enforced` is false/blank and the result is reported as
  unavailable rather than zero (the replacement replays were all topology-checked).
- TSA29 compiled product accounts expose only `product.HarvestedVolume.managed.Total.CC`
  (and total yield/treated area); species-specific product accounts are absent and appear as
  0.0 in the combined outcome tables for TSA29. TSA23 carries species product accounts `AT`,
  `PL`, `FDI`, `PLI` and `SX`; their sum equals total harvested volume to rounding.
- Fire-off parity rows compare the 10-year process run with the independent 10-year
  conventional replay (`--treatment-eligibility block`) for harvested product volume, treated
  area, scheduled area and refused area. `matches` is 1 when harvested volume and treated area
  both agree within 1e-6; `scheduled_area_matches` and `refused_area_matches` are 1 when the
  rounded areas agree within 0.001 ha. All 16 TSA23 and 15 TSA29 admissible candidates match on
  all four comparisons with 0 fire events. Fire-off does **not** imply zero treatment refusal:
  refusals can occur for schedule/age-window reasons independent of fire (nonzero for 8/16
  TSA23 and 7/15 TSA29 schedules; see `fire_off_refusal_summary.csv` and
  `fire_off_deterministic_audit.csv`). `portfolio_deterministic_decade1_m3` is the portfolio
  manifest's one-decimal first-decade volume from the 30-year conventional replay;
  `process_harvest_m3` and `conventional_harvest_m3` are the exact 10-year fire-off/conventional
  values, and `process_minus_portfolio_decade1_m3` records their small rounding difference
  (absolute value at most 0.049 m3).
- Geometry maps: boundary outlines are the public TSA boundary feathers; fragment shapes are
  from the public instance fragment shapefiles. The public fragment shapefiles cover 1,091 of
  1,797 TSA23 subset fragments and 1,546 of 1,554 TSA29 subset fragments; the map figure states
  this coverage and does not invent missing geometry.

## Tables

| File | Contents and key columns |
| --- | --- |
| `audit_tsa23/`, `audit_tsa29/` | Fixed managed-part base-year audit with pinned topology. `block_eligibility_summary.csv`: treatment, block counts by operability/veto/unmanaged, mixed-status count, total/managed/unmanaged/operable/vetoed area (ha). `block_eligibility_by_block_CC.csv` (and `_FT.csv` for TSA23): per-block fragments, area, managed/unmanaged area, operable flag, veto reason (`outside`, `absent`, `conflict`) or `unmanaged`, operable/inoperable managed fragment area, unmanaged fragment area. `block_veto_examples.csv`: fragment-level rows for first 40 refused blocks (block, fragment, area, age, track, managed flag, treatment, compiled window, resolution status, veto). `old_schedules_replay.csv`: per archived schedule under default block policy with topology: scheduled/treated/refused/unmanaged/managed/ineligible-managed area (ha), harvested volume (m3), decade 1–3 harvest, spatial check status, opening and green-up violation counts, `decades_within_band`. |
| `admissibility_tsa23.csv`, `admissibility_tsa29.csv` | Independent 30-year conventional replay of every replacement portfolio slot: candidate, spatial regime, band (m3), decade 1–3 harvested volume (m3) and deviation from band centre, `decades_within_band`, opening/green-up violations on blocks actually treated, `spatial_enforced`, `spatial_ok`, `admissible`. |
| `candidate_status_tsa23.csv`, `candidate_status_tsa29.csv`, `candidate_status_all.csv` | All 16 slots per subset including inadmissible/duplicate slots: level, spatial, seed, clear-cut rows, feasibility, distinctness, builder acceptance, independent admissibility, spatial checks and violations, reason (`decade-band-miss`, `duplicate-schedule`, `spatial-violation`, `independent-replay-inadmissible`), schedule path and SHA-256. TSA29 `L120-open-s7` is retained with `feasible=False`, `admissible=False`, `reason=decade-band-miss`. |
| `screening_outcomes_tsa23.csv`, `screening_outcomes_tsa29.csv` | One row per screening process run (320 TSA23, 300 TSA29): run_id, candidate, tape, dataset, revision, schedule, `deterministic_decade1_m3` (H0), `band_m3`, `harvested_volume_m3`, `attained` (0/1), `volume_shortfall_m3`, `volume_shortfall_fraction`, `harvest_area_ha` (realized treated area), `harvest_events`, species product volumes (`product_AT_m3`, `product_PL_m3`, `product_FDI_m3`, `product_PLI_m3`, `product_SX_m3`), final state (`biomass_t`, `fuel_t`, `snag_t`, `standing_volume_m3`), `mortality_volume_m3`, `salvage_volume_m3`, burned measures (`burned_footprint_unique_ha` = distinct-fragment area recomputed from event log; `burned_footprint_engine_ha` = engine footprint account; `burned_event_sum_ha`; `burned_cumulative_annual_ha`; `burned_partial_ha`), fire count, scheduled/managed/ineligible-managed/unmanaged/block-refused/status area fields (ha), refusal fractions, status, elapsed seconds, event digest and evaluation SHA-256. `scheduled_area_ha` = managed + unmanaged area; managed area = harvested area + block-refused managed area (to rounding). |
| `ranking_tsa23.csv`, `ranking_tsa29.csv`, `ranking_all.csv` | Per admissible candidate aggregate over 20 screening tapes: deterministic H0 harvest, H1 mean harvest, lower-tail CVaR at alpha 0.2 (`h1_cvar20_m3`), min/max, target attainment share, mean state/area/product measures, mean volume shortfall, band, `h0_rank`, `h1_rank`, `rank_change`. Overall ranking order is H1 mean descending with CVaR20 as tie-break. |
| `ranking_groups_tsa23.csv`, `ranking_groups_tsa29.csv`, `summary_by_instance_regime.csv` | Within-instance group rankings for overall (`all`), each `spatial` policy, each harvest `level`, and each `level_spatial` pair: group type/value, candidate, deterministic and H1 means, attainment share, `group_h0_rank`, `group_h1_rank`. |
| `selection_tsa23.csv`, `selection_tsa29.csv` | Frozen overall selection: H0 top, H1 top, whether they agree, and the two candidates compared on holdout (`selected_first`, `selected_second`). If H0 and H1 agree, the second is the H1 runner-up (separate comparison, not a benefit of ranking). |
| `holdout_outcomes_tsa23.csv`, `holdout_outcomes_tsa29.csv` | One row per 10-year holdout process run for the frozen selected comparisons (60 per subset: 2 selected schedules × 30 tapes), with the same columns and definitions as the screening outcome tables. |
| `holdout_outcomes_tsa23_open.csv` | One row per 10-year holdout run of the additional TSA23 open-policy schedule `L120-open-s42` on the same frozen 30 tapes (801–830): 30 rows, same schema. |
| `holdout_pairs_tsa23.csv`, `holdout_pairs_tsa29.csv`, `holdout_pairs_tsa23_open.csv` | One row per holdout tape with both schedules' values for harvested volume, treated area, final biomass, unique burned footprint and attainment (0/1), plus `difference_* = selected_first - selected_second` for each metric. The `_open` file compares the two same-target (level 1.2) and same-spatial-policy (`open`) schedules `L120-open-s42 - L120-open-s7`. |
| `holdout_summary_tsa23.csv`, `holdout_summary_tsa29.csv`, `holdout_summary_tsa23_open.csv`, `holdout_summary_all.csv` | Per metric paired mean difference, standard error, 95% confidence interval (`mean ± t_{0.975,29}·SE`), t critical value, tapes favouring first/second/ties, and for attainment the first/second attained-tape counts and denominator (`attainment_denominator = 30` paired tapes). `holdout_summary_all.csv` adds `instance` and `comparison` (`selected` or `open_policy`). |
| `refusal_events_tsa23.csv`, `refusal_events_tsa29.csv` | One row per harvest event-year of every screening run with harvest attributes: scheduled, managed, ineligible-managed, unmanaged, block-refused, status absent/outside/conflict, skipped area (ha), product volume (m3), eligible/harvested area, outside-window measures and treatment. |
| `fire_off_parity_tsa23.csv`, `fire_off_parity_tsa29.csv` | Per admissible candidate fire-off process versus independent conventional replay: portfolio deterministic first-decade volume, process/conventional harvest volume (m3), differences, process/conventional treated area (ha), scheduled/managed/unmanaged/refused areas (ha), refused fraction of managed area, process fire count, and parity flags `matches`, `scheduled_area_matches`, `refused_area_matches`. |
| `fire_off_deterministic_audit.csv` | Combined audit table for all 31 admissible schedules joining candidate level/spatial/seed, selection roles, portfolio deterministic decade-1 volume, feasibility/admissibility, fire-off process/conventional harvest and treated area, scheduled/managed/unmanaged/refused area, refused fraction of managed area, fire count and parity flags. |
| `fire_off_refusal_summary.csv` | Per-instance summary of fire-off refusals: admissible and checked schedules, number with nonzero refused area (8/16 TSA23, 7/15 TSA29), minimum/maximum/total refused area (ha), maximum refused fraction of managed area and candidate, and all-parity flags. Nonzero fire-off refusals are expected for schedules with ineligible managed parts or age-window refusals and are not a parity failure when process and conventional agree. |
| `no_action_control_tsa23.csv`, `no_action_control_tsa29.csv`, `no_action_control_summary.csv` | 20-tape no-action (empty schedule) control process runs and per-instance means: zero harvest, final biomass/fuel/snag, unique and engine burned footprint, fire count, mortality and salvage volume. |
| `selected_screening_accounting.csv` | Per instance and selected schedule: deterministic vs screening mean harvest and shortfall, attainment share, scheduled/managed/unmanaged/harvested/block-refused/ineligible-managed mean area (ha), refused fraction of managed area, area-balance residual (scheduled - harvested - refused - unmanaged; zero up to 0.001 ha rounding), biomass vs no-action, mortality/salvage volumes, species product means, burned footprint means. |
| `trajectories_tsa23.csv`, `trajectories_tsa29.csv` | Long raw annual trajectories for screening, holdout (including the additional TSA23 `L120-open-s42` holdout runs), no-action and fire-off runs: phase, run_id, candidate, tape, offset (0–9), account, value. Accounts: `state.biomass_t`, `state.fuel_t`, `state.snag_t`, `bridge.volume_m3`, `product.HarvestedVolume.managed.Total.CC`, `fire.burned_area_ha_annual_unique`, `fire.burned_area_ha_cumulative_annual`. |
| `trajectory_summary_tsa23.csv`, `trajectory_summary_tsa29.csv` | Per phase/candidate/offset/account: tape count, mean, standard deviation, minimum and maximum. State/volume values in the units above. |
| `parity_probe_tsa23.csv`, `parity_old_schedule_tsa23.csv`, `parity_old_schedule_tsa29.csv` | Independent chain-prediction versus full-replay residuals under the default block policy: product, feature, treatment-area and final-state cells and max absolute differences. |
| `fig_study_area_subsets.pdf` | Vector maps: TSA23/TSA29 study-area boundaries with pinned subset location (top), zoomed pinned subset fragments colored by base-year CC operability class (bottom), public geometry coverage note. |
| `fig_harvest_vs_targets.pdf` | Screening H0 deterministic first-decade harvest (diamond), H1 mean and tape range (circle/line), and ±5% target band (grey) per candidate for both instances; selected candidates marked. |
| `fig_rank_comparison.pdf` | H0 versus H1 overall rank slope chart for every admissible candidate, by spatial regime and optimizer seed; selected candidates labelled. |
| `fig_paired_differences.pdf` | Holdout per-tape paired differences and mean ± 95% CI for harvested volume, treated area, final live biomass, unique burned footprint and attainment: TSA23 selected (spatial-s42 − open-s7), TSA23 open-policy same-target comparison (open-s42 − open-s7), and TSA29 selected (spatial-s7 − spatial-s42). |
| `fig_state_trajectories.pdf` | Screening mean annual live biomass, fuel and snag trajectories with 95% CI bands for the two selected schedules and no-action control, both instances. |
| `fig_area_accounting.pdf` | Mean scheduled-area decomposition of the selected screening schedules into harvested, block-refused managed, and unmanaged area, with scheduled/refused/ineligible-managed annotations. |
| `fig_harvest_trajectory.pdf` | Mean annual harvested volume with 95% CI for the selected schedules on the screening tapes, both instances. |

## Reproduction scripts

- `scripts/block_eligibility_audit.py` (WS4) with `--topology` and fixed partial-period
  accounting; `scripts/verify_chain_parity.py` (WS4).
- `experiments/scripts/verify_portfolio_admissibility.py --eligibility block`.
- `experiments/scripts/run_plan_parallel.py` with `experiments/run_matrix_replacement_*.csv`.
- `experiments/scripts/summarize_replacement.py`,
  `experiments/scripts/trajectories_replacement.py`,
  `experiments/scripts/assemble_replacement_tables.py`,
  `experiments/scripts/plot_replacement.py`.
- Exact commands and provenance are in
  `notes/reference/block-eligibility-corrected-evidence.md` and the
  `Managed-part block eligibility replacement` entry appended to
  `experiments/instances.lock.yaml`.
