# Whole-block treatment eligibility on the managed part: corrected evidence

Date: 2026-12-24
Task: P4.3 (#36), author review #49, branch `feature/p4-scientific-rebuild`
Handoff: `notes/handoff-block-eligibility.md`
Software issue: [UBC-FRESH/ws4#1498](https://github.com/UBC-FRESH/ws4/issues/1498)
Software pull request: [UBC-FRESH/ws4#1499](https://github.com/UBC-FRESH/ws4/pull/1499)
Software revision: `b68d274daff5a6378bb55cb23e7c414b1bec55a5`, tree `2a588177577482996f5f2da016cc23dadd150393` (functional managed-part change `8295ebb9`; chain-parity refusal reporting `6429f6df`; refreshed example output `b68d274d`; the earlier interim revision `4f712804`/`8a361218` is superseded)
Protocol: `experiments/configs/block_eligibility_protocol.yaml`

## Outcome

**The feasible clear-cut set is not empty once eligibility is evaluated on the managed part of a
block.** The pinned TSA23 subset has **507 of 1,000 blocks** operable for clear-cut at the base
year (3,829.757 managed ha), and the pinned TSA29 subset has **251 of 1,000** (1,578.242 managed
ha). The corrected optimizer has clear-cut candidate chains for 561 TSA23 blocks and 348 TSA29
blocks. The 32 archived schedules now treat managed area under the corrected rule: 3 of the 16
TSA23 schedules and 15 of the 16 TSA29 schedules meet every decade's ±5% band, with zero realized
opening or green-up violations.

The interim result of 2026-12-20 (revision `4f712804`/`8a361218`, commit `67809e3` on this
branch) reported zero operable blocks and no admissible schedule. That result was **wrong**: its
`block` policy counted the unmanaged portion of a block (retained area on a track with no
treatments) as a constituent that had to offer the treatment. The policy has been corrected so
that the intersection is over the block's managed part, which is how Patchworks block logic
works. The interim result is retained in Git history as superseded; it is not a permissive or
partial-block policy result.

The replacement portfolio regeneration and the paired stochastic screening/ranking/holdout
stages of the handoff were **not executed** after this correction. No seed tape was consumed for
them. No target, block partition, inventory or source XML was changed.

## Corrected semantics

A block has a managed part and an unmanaged part. In the compiled matrix:

- a fragment/portion is **managed** when its track offers at least one compiled treatment;
- a fragment/portion is **unmanaged** when its track offers no treatments (for example retained
  area, which the matrix builder moves to `IFM = unmanaged` through `RETENTION`). No treatment is
  eligible there.

Treatment eligibility and operability are tested on the managed part only:

- a block is operable for a treatment at a time only when **every managed constituent fragment**
  is eligible and operable at its own pre-event track and age: its track offers the treatment,
  its age lies inside a compiled window of that track, and the eligible rows agree;
- a missing treatment on a managed fragment vetoes the whole block, as does an out-of-window age
  or conflicting eligible rows;
- unmanaged fragments are outside the intersection and remain unchanged by a treatment; they do
  not veto the block;
- when every managed fragment qualifies, each follows its own transition; a refused block keeps
  its state, produces no product and records no treated area;
- a block with no managed fragment has no operable treatment.

Pull request #1499 makes this the default in the conventional simulator, the optimizer's
candidate generation, the native kernel, an independent chain-prediction walk, the process path,
the Model II trajectory and the factorized option descriptors. The former partial-block
(`strict`) and last-row (`legacy`) policies remain only as named nonstandard modes for historical
audit.

## Verification of the software

- New and updated tests in `tests/test_block_eligibility.py`,
  `tests/test_block_eligibility_audit.py`, `tests/test_treatment_windows.py`,
  `tests/test_legacy.py` cover: a 39.9/40 ha managed block refused; a missing treatment on one
  managed fragment vetoing the block; an unmanaged fragment not vetoing and staying unchanged;
  age veto; heterogeneous qualifying transitions; second rotation; optimizer candidate
  intersection; chain prediction against replay; refused block producing no product, treated
  area, state or spatial change; kernel/Python parity; Model II and factorized paths; process
  cohorts refusing, treating heterogeneous managed cohorts, and ignoring unmanaged cohorts.
- Full suite: 2,778 tests passed; `ruff check`, `ruff format --check`, `mypy --strict`
  over 191 source files, docs build and docstring audit green; local dashboard and WS4 PR
  #1499 CI evidence are recorded on the pull request.
- Chain prediction against an independent full replay under the corrected block policy
  (`scripts/verify_chain_parity.py`):

| Dataset and schedule | Product accounts | Feature accounts | Treatment areas | Final state |
| --- | --- | --- | --- | --- |
| TSA23 probe (block 1 and 660 treated, blocks 32 and 115 refused at their scheduled years) | 0.0 over 50 cells | 0.0 over 2,449 cells | 6.7e-07 ha | 0 over 1,797 fragments |
| TSA23 old schedule `L120-open-s42` | 0.0 over 453 cells | 0.0 over 2,449 cells | 5.05e-06 ha | 0 over 1,797 fragments |
| TSA29 old schedule `L120-spatial-s7` | 0.0 over 90 cells | 0.0 over 3,534 cells | 9.92e-06 ha | 0 over 1,554 fragments |

## Reproduction on the actual blocks

`scripts/block_eligibility_audit.py` (WS4) lists every block and its fragments with track, age,
managed flag, treatment window and status at the base year, and replays schedules under the
corrected rule.

### Base-year operability

| Item | TSA23 `subset_1000` | TSA29 nested `tsa29_subset_1000` |
| --- | --- | --- |
| Blocks | 1,000 | 1,000 |
| Fragments (portions) | 1,797 | 1,554 |
| Total area (ha) | 12,850.059 | 10,945.602 |
| Managed area (ha) | 8,633.853 | 4,355.599 |
| Unmanaged area (ha) | 4,216.206 | 6,590.003 |
| Clear-cut `CC`: blocks operable | **507** | **251** |
| Clear-cut `CC`: managed area operable (ha) | 3,829.757 | 1,578.242 |
| Clear-cut `CC`: blocks vetoed by age/window | 291 | 303 |
| Clear-cut `CC`: blocks vetoed by missing treatment on a managed fragment | 0 | 0 |
| Clear-cut `CC`: blocks with no managed fragment | 202 | 446 |
| Clear-cut `CC`: blocks with mixed managed eligibility | 0 | 0 |
| Fuel treatment `FT`: blocks operable | 2 | not defined |
| Fuel treatment `FT`: managed area operable (ha) | 20.565 | — |
| Fuel treatment `FT`: blocks vetoed: missing / age | 190 / 606 | — |

The managed area equals operable plus vetoed managed area: TSA23 3,829.757 + 4,804.096 =
8,633.853 ha; TSA29 1,578.242 + 2,777.357 = 4,355.599 ha. On TSA23, 190 managed blocks are
vetoed for `FT` because their managed track offers clear-cut but not fuel treatment, and 606
because their managed age is outside every `FT` window.

### Fragment-level evidence

From `paper/results/block_eligibility/tsa23_subset1000/block_veto_examples.csv` and the TSA29
counterpart (first refused blocks):

| Dataset | Block | Fragment | Area (ha) | Age | Track | Managed | Window | Status | Veto |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| TSA23 | 32 | 57 | 10.752258 | 76 | 55 | yes | 90 to 1,000 | outside | outside |
| TSA23 | 32 | 58 | 3.717655 | 76 | 56 | no | none | absent | (unmanaged, outside test) |
| TSA23 | 115 | 190 | 12.205916 | 28 | 107 | yes | 70 to 1,000 | outside | outside |
| TSA23 | 115 | 191 | 1.987010 | 28 | 108 | no | none | absent | (unmanaged, outside test) |
| TSA29 | 13647 | 22335 | 1.832973 | 106 | 122 | yes | 120 to 1,000 | outside | outside |
| TSA29 | 13647 | 22336 | 2.025884 | 106 | 123 | no | none | absent | (unmanaged, outside test) |

A block that was wrongly refused under the interim policy is now treated on its managed part.
For example, TSA23 block 1 has fragment 1 (2.803798 ha, track 1, age 132, managed, `CC` window 80
to 1,000) and fragment 2 (0.418958 ha, track 2, age 132, unmanaged). Fragment 1 is operable for
clear-cut; fragment 2 is outside the intersection and stays unchanged; block 1 is therefore
operable for clear-cut. Other examples: TSA23 block 235 (managed 0.732173 ha, unmanaged 0.970555
ha), block 393 (managed 0.884547 ha, unmanaged 40.327316 ha), TSA29 block 13124 (managed
3.004634 ha, unmanaged 3.320855 ha). The two `FT`-operable TSA23 blocks are 25749 (managed
14.360491 ha) and 44637 (managed 6.204371 ha).

### Old schedules replayed under the corrected rule

The 16 archived TSA23 schedules (`experiments/portfolio/portfolio.csv`) and the 16 archived TSA29
schedules (`experiments/portfolio_tsa29/portfolio.csv`) were replayed under the corrected
whole-block rule:

| Dataset | Schedules | Scheduled area (ha) | Treated area (ha) | Refused managed area (ha) | Harvested volume (m3) | Decades within band | Spatial violations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TSA23 | 16 | 949.259 to 2,207.175 | 619.411 to 1,342.674 | 11.358 to 420.414 | 153,309 to 304,604 | 3 of 16 | 0 |
| TSA29 | 16 | 681.392 to 1,604.572 | 321.913 to 681.155 | 0.000 to 81.024 | 47,497 to 120,325 | 15 of 16 | 0 |

For the TSA23 schedules the refused managed area is the part of the scheduled managed area whose
block had an ineligible managed fragment; the unmanaged area (237.677 to 623.403 ha) is reported
separately and is unchanged. TSA23 schedules meeting every decade's band are `L060-open-s7`,
`L060-spatial-s42` and `L100-open-s42`. The TSA29 schedule missing the band is `L120-open-s7`
(its other 15 meet every decade). These are replays of archived schedules, not newly optimized
candidates.

### Candidate generation check

`Optimizer.candidates()` under the corrected rule lists candidate chains on the pinned subsets:
on TSA23 561 blocks have at least one clear-cut chain (728 have any candidate chain); on TSA29
348 blocks have a clear-cut chain. The 16-slot portfolio regeneration called for by the handoff
was not run after this correction, and the archived `portfolio_block_*` directories remain the
superseded empty output of the interim policy. No screening, ranking or holdout run was made.

## Interpretation

The earlier conclusion that the pinned partitions have an empty feasible clear-cut set was an
artifact of counting the unmanaged retained portion of each block as a treatment-ineligible
constituent. Under Patchworks block logic the unmanaged portion has no eligible treatments by
definition and is outside block operability; the managed parts of these blocks are operable in
507 TSA23 blocks and 251 TSA29 blocks at the base year. The previous suggestion that blocks must
be split along the management boundary or the XML redefined is retracted: no change to fragment
membership, block partitions, targets or source XML is needed.

The historical results under the permissive and partial-block policies remain archived and are
not confirmation of the intended model. The corrected evidence above replaces the interim
empty-set report; the replacement portfolio/screening/ranking experiments remain to be run.

## Artefacts and data dictionary

All under `paper/results/block_eligibility/`. Units: areas in hectares (ha), volume in cubic
metres (m3), ages in years, offsets in years from the base year. No signed quantities; all areas
and volumes are non-negative totals over the 30-year horizon unless noted.

| File | Contents |
| --- | --- |
| `tsa23_subset1000/block_eligibility_summary.csv`, `tsa29_subset1000/block_eligibility_summary.csv` | Per treatment: blocks, operable/vetoed/unmanaged counts, veto reasons, mixed-status count, total/managed/unmanaged/operable/vetoed area (ha) |
| `.../block_eligibility_by_block_CC.csv`, `.../block_eligibility_by_block_FT.csv` | Per block: fragment count, total/managed/unmanaged area (ha), treatment, operable flag, veto reasons on the managed part (`absent`, `outside`, `conflict`) or `unmanaged`, operable/inoperable managed fragment area (ha), unmanaged fragment area (ha) |
| `.../block_veto_examples.csv` | Fragment-level rows for the first 40 refused blocks: block, fragment, area (ha), age (years), track, managed flag, treatment, compiled window begin/end (empty when the track offers none), resolution status, veto |
| `.../old_schedules_replay.csv` | Per old schedule under the corrected rule: scheduled, treated, refused managed, unmanaged, managed and ineligible-managed area (ha); harvested volume (m3); decade 1 to 3 harvest (m3); opening and green-up violations on treated blocks; whether every decade is within the band |
| `parity_probe_schedule.csv`, `parity_probe_tsa23.csv`, `parity_old_schedule_tsa23.csv`, `parity_old_schedule_tsa29.csv` | Chain-prediction against full-replay residuals under the block policy |
| `fig_block_eligibility.pdf` | Vector figure: (a) blocks by operability class and (b) fragment area by managed/managed-inoperable/unmanaged, for both subsets |
| `experiments/portfolio_block_tsa23/portfolio.csv`, `experiments/portfolio_block_tsa29/portfolio.csv` | Superseded interim empty candidate slots; to be regenerated |
| `experiments/configs/block_eligibility_protocol.yaml` | Frozen protocol and pins for this correction |

Prior outputs (`paper/results/e9d_*`, `experiments/portfolio`, `portfolio_v3`, `portfolio_tsa29`)
are preserved unchanged and recorded as superseded policy experiments in
`experiments/instances.lock.yaml`. The interim block-eligibility output from `67809e3` is
preserved in Git history.

## Reproduction commands

Run from the paper branch with WS4 at revision `b68d274d` on `PYTHONPATH`:

```
python scripts/block_eligibility_audit.py --dataset <tsa23_subset_1000> \
    --out paper/results/block_eligibility/tsa23_subset1000 \
    --portfolio experiments/portfolio/portfolio.csv --years 30
python scripts/block_eligibility_audit.py --dataset <tsa29_subset_1000> \
    --out paper/results/block_eligibility/tsa29_subset1000 \
    --portfolio experiments/portfolio_tsa29/portfolio.csv --years 30
python scripts/verify_chain_parity.py --dataset <tsa23_subset_1000> \
    --schedule paper/results/block_eligibility/parity_probe_schedule.csv \
    --years 30 --eligibility block --out paper/results/block_eligibility/parity_probe_tsa23.csv
python scripts/verify_chain_parity.py --dataset <tsa23_subset_1000> \
    --schedule experiments/portfolio/sched_L120-open-s42.csv \
    --years 30 --eligibility block --out paper/results/block_eligibility/parity_old_schedule_tsa23.csv
python scripts/verify_chain_parity.py --dataset <tsa29_subset_1000> \
    --schedule experiments/portfolio_tsa29/sched_L120-spatial-s7.csv \
    --years 30 --eligibility block --out paper/results/block_eligibility/parity_old_schedule_tsa29.csv
python experiments/scripts/plot_block_eligibility.py --root paper/results/block_eligibility \
    --out paper/results/block_eligibility/fig_block_eligibility.pdf
```

## Limitations

- The finding is about the two pinned 1,000-block subsets and the compiled treatment definitions
  they carry. No full-estate inference is made.
- The replacement portfolio regeneration, screening, ranking and holdout stages were not run
  after the corrected semantics; the old-schedule replays and base-year audit are computational
  evidence of feasibility, not an optimized comparison. No seed set was consumed.
- The disturbance scenario is untouched and uncalibrated; it was not exercised in this
  correction.
- The nonstandard `strict` and `legacy` policies remain in the code for historical audit only and
  were not used for any result here.
