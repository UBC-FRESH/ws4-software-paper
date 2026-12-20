# Whole-block treatment eligibility: corrected evidence

Date: 2026-12-20
Task: P4.3 (#36), author review #49, branch `feature/p4-scientific-rebuild`
Handoff: `notes/handoff-block-eligibility.md`
Software issue: [UBC-FRESH/ws4#1498](https://github.com/UBC-FRESH/ws4/issues/1498)
Software pull request: [UBC-FRESH/ws4#1499](https://github.com/UBC-FRESH/ws4/pull/1499)
Software revision: `4f7128044e4191d2db3edf273d6297758a8b9c9c`, tree `bcdfed1508414829ac33f4dee97b56b6c9b84bb0` (head `8a361218` differs only in the refreshed example notebooks); CI run 50664701586 is green on all five jobs
Protocol: `experiments/configs/block_eligibility_protocol.yaml`

## Outcome

**No admissible schedule was found on either pinned subset.** Under the intended whole-block
semantics, a block is operable for a treatment only when every constituent fragment is. On the
pinned TSA23 and TSA29 1,000-block partitions, no block is operable for clear-cut at the base year,
and the clear-cut feasible set is empty over the 30-year horizon. The corrected optimizer therefore
produces no clear-cut candidates, all 16 candidate slots in each regime are empty and inadmissible,
and the old schedules treat nothing.

The experiment stops here, as the handoff directs ("If no admissible schedules in a regime,
explicitly report that finding; do not force the experiment"). No screening run, ranking, holdout
evaluation or confirmation was performed, and no seed set was consumed.

## Required semantics and what changed in WS4

Eligibility and operability are defined in the forest model XML per fragment. At the instant before
a block treatment, the treatments available to the block are the intersection of the sets available
to its constituent fragments: each fragment's own track must offer the treatment and its own
pre-event age must lie inside a compiled window of that track. A fragment whose track does not offer
the treatment vetoes the block as surely as one outside its window. A refused block keeps its
state, makes no product, records no treated area and disturbs nothing. When every fragment qualifies
each follows its own window's transition.

Pull request #1499 makes that the default semantics in the optimizer, the conventional simulator
and the process path. The optimizer no longer picks the largest treatment-bearing fragment: it
generates candidate chains from the intersection over all fragments and follows each fragment's own
transitions through rotations. The numba kernel implements the same intersection. The process path
refuses a block when any positive-area cohort is inoperable, including a cohort whose track does not
offer the treatment. The former partial-block (`strict`) and last-row (`legacy`) policies remain
only as named nonstandard modes for historical audit.

## Verification of the software

- New tests: 13 in `tests/test_block_eligibility.py` and 5 in `tests/test_block_eligibility_audit.py`
  (39.9 of 40 ha refused; missing-treatment veto; age veto; heterogeneous transitions; second
  rotation; optimizer candidate intersection; chain prediction against replay for mixed blocks;
  refused block changes no patch metric, violation or product; kernel and Python parity; process
  cohort refusal and heterogeneous treatment).
- Chain prediction against an independent full replay under the block policy:

| Dataset and schedule | Product accounts | Feature accounts | Treatment areas | Final state |
| --- | --- | --- | --- | --- |
| TSA23 probe (block 660 FT at year 6 eligible, blocks 1/32/115 CC refused) | 0.0 over 41 cells | 0.0 over 2,449 cells | 6.7e-07 ha | 0 over 1,797 fragments |
| TSA23 old schedule `L120-open-s42` | none produced | 0.0 over 2,449 cells | 5.05e-06 ha | 0 over 1,797 fragments |
| TSA29 old schedule `L120-spatial-s7` | none produced | 0.0 over 3,534 cells | 9.92e-06 ha | 0 over 1,554 fragments |

- Full suite 2,760 passed; `ruff check`, `ruff format --check`, `mypy --strict` over 542 files,
  the documentation build and the docstring audit are green; the repository dashboard is green.

## Reproduction on the actual blocks

`scripts/block_eligibility_audit.py` (WS4) lists every block and its fragments with track, age,
treatment window and status at the base year, and replays schedules under the corrected rule.

### Base-year operability, clear-cut

| Item | TSA23 `subset_1000` | TSA29 nested `tsa29_subset_1000` |
| --- | --- | --- |
| Blocks | 1,000 | 1,000 |
| Fragments | 1,797 | 1,554 |
| Area (ha) | 12,850.1 | 10,945.6 |
| Blocks operable for clear-cut | **0** | **0** |
| Blocks vetoed: a fragment's track does not offer the treatment | 999 | 1,000 |
| Blocks vetoed by age only | 1 | 0 |
| Blocks with mixed-status fragments | 507 | 251 |
| Area operable for clear-cut (ha) | 0.0 | 0.0 |

Fuel treatment (`FT`): 0 of 1,000 blocks operable at the base year on either subset; one TSA23
block (660, a single 1.518 ha fragment at age 24 on track 624) becomes operable for `FT` at years
6, 16 and 26 (windows 30, 40 and 50).

### Fragment-level evidence for refused blocks

From `paper/results/block_eligibility/tsa23_subset1000/block_veto_examples.csv` (first 40 refused
blocks, 140 fragment rows):

| Block | Fragment | Area (ha) | Age | Track | CC window | Status | Veto |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2.803798 | 132 | 1 | 80 to 1,000 | single | absent |
| 1 | 2 | 0.418958 | 132 | 2 | none | absent | absent |
| 32 | 57 | 10.752258 | 76 | 55 | 90 to 1,000 | outside | absent; outside |
| 32 | 58 | 3.717655 | 76 | 56 | none | absent | absent; outside |
| 115 | 190 | 12.205916 | 28 | 107 | 70 to 1,000 | outside | absent; outside |
| 115 | 191 | 1.987010 | 28 | 108 | none | absent | absent; outside |

The precise veto for block 1 is the second fragment: its track (2) offers no clear-cut, so the
block's intersection is empty even though fragment 1 is inside its window. Blocks 32 and 115 are
vetoed by both reasons. The same structure holds on TSA29 (`block_veto_examples.csv` there: block
13124, fragments 21407 on track 126 with window 140 to 1,000 and 21408 on track 127 with no
clear-cut).

### Old schedules under the corrected rule

The 16 archived TSA23 schedules (`experiments/portfolio/portfolio.csv`) and the 16 TSA29 schedules
(`experiments/portfolio_tsa29/portfolio.csv`) were replayed under the whole-block rule:

| Dataset | Schedules | Scheduled area (ha) | Treated area (ha) | Refused area (ha) | Harvested volume (m3) | Decades within band | Spatial violations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TSA23 | 16 | 949.3 to 2,207.2 | 0.0 | 949.3 to 2,207.2 | 0 | 0 of 16 | 0 |
| TSA29 | 16 | 681.4 to 1,604.6 | 0.0 | 681.4 to 1,604.6 | 0 | 0 of 16 | 0 |

Every scheduled block is refused; the refused area equals the scheduled area. On the TSA23
schedules the refused area splits into fragments whose track does not offer the treatment and
managed fragments whose age is outside the window (for `L060-open-s42`, 268.8 ha unmanaged and
131.5 ha ineligible managed of 1,091.5 ha scheduled).

### Candidate regeneration

The 16 candidate slots were regenerated with the corrected optimizer on both subsets, with the
original target levels, spatial regimes, optimizer seeds (7 and 42), search budget (20,000
iterations, five minutes, four threads) and plus or minus 5 percent bands
(`experiments/portfolio_block_tsa23/portfolio.csv`,
`experiments/portfolio_block_tsa29/portfolio.csv`):

| Dataset | Slots | Clear-cut rows per slot | Admissible | Reason |
| --- | --- | --- | --- | --- |
| TSA23 | 16 | 0 | **0** | no clear-cut candidate chain: every block vetoed by the intersection |
| TSA29 | 16 | 0 | **0** | no clear-cut candidate chain: every block vetoed by the intersection |

The corrected optimizer's candidate set has 0 blocks with a clear-cut chain on TSA23 and 0 blocks
with any chain on TSA29; on TSA23 one block has fuel-treatment chains only, which the clear-cut
action set excludes. No target was retargeted, no block partition or source XML was changed, and no
admissible schedule was forced.

## Interpretation

The whole-block intersection is not a narrowing of the previous results; it empties the feasible
clear-cut set on the pinned partitions. The cause is the block partition itself: 797 of the 1,000
TSA23 blocks contain more than one fragment, and all but one of those blocks mix fragments whose
tracks offer clear-cut with fragments whose tracks do not (or whose ages are outside the window).
Only one TSA23 block has every fragment on a clear-cut-offering track, and its fragment reaches the
minimum age (90) at year 66, beyond the 30-year horizon. On TSA29 all 1,000 blocks contain a
fragment whose track does not offer the treatment.

This answers the maintainer's question directly: the discrepancy is fully explained by the
intersection semantics, and once the optimizer is restricted to the correct feasible treatment
schedules, **no schedule is feasible** and the decadal harvest targets are unattainable on these
partitions. The earlier results (the permissive and partial-block portfolios, rankings and
confirmations) are historical evidence for those policies only and are not confirmation of the
intended model.

Making the experiment possible requires a change to the model inputs, which is the maintainer's
decision and was not done here: either define blocks whose fragments share the same treatment
operability (for example, split blocks along the management/treatment boundary), or define the
treatment eligibility in the forest model XML so that the constituents of a block share it. The
handoff forbids changing fragment membership, targets or source XML to make the intersection
nonempty.

## Artefacts and data dictionary

All under `paper/results/block_eligibility/`. Units: areas in hectares (ha), volume in cubic metres
(m3), ages in years, offsets in years from the base year. No signed quantities; all areas and
volumes are non-negative totals over the 30-year horizon unless noted.

| File | Contents |
| --- | --- |
| `tsa23_subset1000/block_eligibility_summary.csv`, `tsa29_subset1000/block_eligibility_summary.csv` | Per treatment: blocks, operable blocks, vetoed blocks by reason, mixed-status blocks, total and operable area (ha) |
| `.../block_eligibility_by_block_CC.csv`, `.../block_eligibility_by_block_FT.csv` | Per block: fragment count, area (ha), treatment, operable flag, veto reasons (`absent`, `outside`, `conflict`), operable and inoperable fragment area (ha) |
| `.../block_veto_examples.csv` | Fragment-level rows for the first 40 refused blocks: block, fragment, area (ha), age (years), track, treatment, compiled window begin and end (empty when the track offers none), resolution status, veto |
| `.../old_schedules_replay.csv` | Per old schedule under the corrected rule: scheduled, treated, refused, unmanaged, managed and ineligible-managed area (ha); harvested volume (m3); decade 1 to 3 harvest (m3); opening and green-up violations on treated blocks; whether every decade is within the band |
| `parity_probe_schedule.csv`, `parity_probe_tsa23.csv`, `parity_old_schedule_tsa23.csv`, `parity_old_schedule_tsa29.csv` | Chain-prediction against full-replay residuals under the block policy |
| `fig_block_eligibility.pdf` | Vector figure: (a) blocks by veto reason and (b) fragment area by operability, for both subsets |
| `experiments/portfolio_block_tsa23/portfolio.csv`, `experiments/portfolio_block_tsa29/portfolio.csv` | Regenerated candidate slots with `feasible`, `distinct`, `accepted` and schedule hashes |
| `experiments/configs/block_eligibility_protocol.yaml` | Frozen protocol and pins for this correction |

Prior outputs (`paper/results/e9d_*`, `experiments/portfolio`, `portfolio_v3`, `portfolio_tsa29`)
are preserved unchanged and recorded as superseded policy experiments in
`experiments/instances.lock.yaml`.

## Reproduction commands

Run from the paper branch with WS4 at the pinned revision on `PYTHONPATH`:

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
python experiments/scripts/build_portfolio.py --replay <no_action_replay> --ws4 <ws4> \
    --runtime <runtime> --dataset <subset> --out experiments/portfolio_block_tsa23 \
    --tag _block --iterations 20000 --time-limit 00:05:00 --threads 4
python experiments/scripts/plot_block_eligibility.py --root paper/results/block_eligibility \
    --out paper/results/block_eligibility/fig_block_eligibility.pdf
```

## Limitations

- The finding is about the two pinned 1,000-block subsets and the compiled treatment definitions
  they carry. No full-estate inference is made.
- The disturbance scenario is untouched and uncalibrated; it was not exercised because no schedule
  can be treated.
- The stochastic screening, ranking and holdout stages were not run: the feasible clear-cut set is
  empty, so there is no admissible candidate to evaluate.
- The nonstandard `strict` and `legacy` policies remain in the code for historical audit only and
  were not used for any result here.
