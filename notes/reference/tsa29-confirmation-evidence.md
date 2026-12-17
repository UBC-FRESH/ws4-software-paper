# TSA29 confirmation on the nested subset (T2)

Date: 2026-12-17
Task: P4.3 T2 (#45), branch `feature/p4-internal-review`
Protocol: `experiments/configs/tsa29_confirmation_protocol.yaml`
Instance: the validated `compiled_tsa29` build on a deterministic 1,000-block nested subset

## What was run

The corrected optimizer produced 16 candidates on the subset; an independent strict replay
admitted 15 of them. The admissible set was ranked twice: H0 on the first-decade harvested
volume of that replay, H1 on the mean harvested volume over tapes 601 to 620, with the
lower-tail CVaR at alpha 0.2 as the tie-break. Because the two objectives selected the same
schedule, the frozen rule compared the top two H1 schedules on 30 fresh tapes, 701 to 730.

## Admissibility

- 15 of 16 candidates are admissible. The refused candidate is `L120-open-s7`, whose
  first decade misses its band; the miss is reported, not retargeted.
- Every constrained candidate has zero opening and zero green-up violations on the blocks the
  replay actually treated.

## Ranking

| Rank | H0 | H0 m3 | H1 | H1 mean m3 | H1 CVaR m3 |
| --- | --- | --- | --- | --- | --- |
| 1 | L120-spatial-s7 | 31,451 | L120-spatial-s7 | 30,557 | 29,412 |
| 2 | L120-open-s42 | 31,317 | L120-open-s42 | 30,167 | 26,594 |
| 3 | L120-spatial-s42 | 31,077 | L120-spatial-s42 | 30,124 | 28,932 |
| 4 | L100-spatial-s7 | 28,538 | L100-spatial-s7 | 27,610 | 26,537 |
| 5 | L100-open-s7 | 28,448 | L100-open-s7 | 27,221 | 23,858 |

- **H0 and H1 select the same schedule**, `L120-spatial-s7`.

## Confirmation, 30 fresh paired tapes

H1 top (`L120-spatial-s7`) minus H1 second (`L120-open-s42`):

| Outcome | Mean difference | Standard error | Tapes favouring the first |
| --- | --- | --- | --- |
| Harvested volume (m3) | 1,285.71 | 692.72 | 12 of 30 |
| Final live biomass (t) | 1,256.20 | 246.33 | 25 of 30 |
| Burned footprint (ha) | -9.94 | 12.78 | 12 of 30 |
| Target attainment () | -0.37 | 0.12 | 3 of 30 |

Read faithfully, the confirmation is mixed:

- The harvested-volume difference, 1,286 m3, is about 1.9 standard errors and favours the
  first schedule on only 12 of 30 tapes. **It is not a demonstrated difference.**
- The final live biomass difference, 1,256 t, is about five standard errors and favours the
  first schedule on 25 of 30 tapes.
- Target attainment favours the second schedule: 60 percent of tapes
  against 23 percent for the first.
- The burned-footprint difference is inside its standard error.

## Artefacts

| Purpose | Path |
| --- | --- |
| Admissibility | `paper/results/tsa29_admissibility.csv` |
| Ranking | `paper/results/tsa29_ranking.csv` |
| Confirmation | `paper/results/tsa29_confirmation.csv` |
| Chain parity on the subset | `paper/results/tsa29_subset1000_chain_parity.csv` |
| Qualification | `paper/results/tsa29_qualification.json`, `paper/results/tsa29_subset1000_qualification.json` |
| Records | `experiments/run_matrix_tsa29_train_strict_recorded.csv`, `experiments/run_matrix_tsa29_confirm_strict_recorded.csv` |
| Portfolio | `experiments/portfolio_tsa29/portfolio.csv` |

## Claim boundary

The manuscript may say that on a second instance the two objectives select the same
schedule, and that the confirmation does not demonstrate a harvested-volume difference
between the top two schedules. It may not say that the ensemble ranking improves the decision
on TSA29, that the subset represents the estate, or that the disturbance regime is calibrated.
