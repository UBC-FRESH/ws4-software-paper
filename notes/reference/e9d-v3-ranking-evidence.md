# Corrected TSA23 ranking and fresh-tape evaluation (T1)

Date: 2026-12-17
Task: P4.3 T1 (#44), branch `feature/p4-internal-review`
Protocol: `experiments/configs/e9d_corrected_protocol.yaml`
Software: WS4 branch `issue-1439-age-aware-treatments`, strict eligibility policy

## What was run

The 16 candidates of the corrected portfolio were ranked twice: H0 on the first-decade
harvested volume of an independent strict conventional replay, H1 on the mean harvested
volume over the original training tapes 301 to 320, with the lower-tail CVaR at alpha 0.2
as the tie-break. The selection was evaluated on 30 fresh tapes, 501 to 530, paired by
seed. The training run is a paired correction exercise, not a new confirmatory test; the
fresh tapes are independent of every earlier run.

## Ranking

| Rank | H0 | H0 m3 | H1 | H1 mean m3 | H1 CVaR m3 |
| --- | --- | --- | --- | --- | --- |
| 1 | L120-open-s7 | 109,251 | L120-spatial-s42 | 49,930 | 45,980 |
| 2 | L120-open-s42 | 106,426 | L120-spatial-s7 | 49,905 | 44,803 |
| 3 | L120-spatial-s42 | 102,436 | L100-spatial-s7 | 41,807 | 36,448 |
| 4 | L120-spatial-s7 | 102,273 | L120-open-s42 | 40,542 | 30,666 |
| 5 | L100-open-s42 | 89,277 | L100-spatial-s42 | 38,993 | 33,985 |

- **H0 and H1 select different schedules**: H0 `L120-open-s7`, H1 `L120-spatial-s42`.
- 16 of 16 candidates change rank between the two objectives.
- All 16 candidates are admissible under an independent strict replay: every decade inside its
  band, and zero opening and green-up violations on the treated blocks of every constrained
  candidate.

## Fresh-tape evaluation, 30 paired tapes

H1 top (`L120-spatial-s42`) minus H0 top (`L120-open-s7`):

| Outcome | Mean difference | Standard error | Tapes favouring the H1 top |
| --- | --- | --- | --- |
| Harvested volume (m3) | 16,921.9 | 1,002.0 | 30 of 30 |
| Final live biomass (t) | 605.8 | 1,598.8 | 18 of 30 |
| Burned footprint (ha) | -37.2 | 17.5 | 9 of 30 |
| Target attainment () | 0.0 | 0.0 | 0 of 30 |

The harvested-volume difference is about seventeen standard errors and holds on every tape.
The biomass difference is inside its standard error and is reported as null. The burned
footprint difference favours the H0 top slightly and is inside two standard errors. Neither
schedule attains the conventional decadal band on any tape, which is what the disturbance
regime implies.

## Artefacts

| Purpose | Path |
| --- | --- |
| Ranking | `paper/results/e9d_v3_ranking.csv` |
| Admissibility | `paper/results/e9d_v3_admissibility.csv` |
| Fresh-tape comparison | `paper/results/e9d_v3_heldout_comparison.csv` |
| Spatial prediction against realization | `paper/results/e9d_v3_spatial_prediction.csv` |
| Training record | `experiments/run_matrix_e9d_v3_train_strict_recorded.csv` |
| Fresh-tape record | `experiments/run_matrix_e9d_v3_fresh_strict_recorded.csv` |
| Portfolio | `experiments/portfolio_v3/portfolio.csv` |

## Claim boundary

The manuscript may say that, under age-aware treatment semantics, the deterministic and the
process-ensemble rankings select different schedules, and that on 30 fresh tapes the ensemble
selection harvests about 16,900 m3 more, on every tape. It may not say that the scenario is
calibrated, that the conventional band is attainable on the process path, or that the
comparison covers the whole estate: it covers a 1,000-block subset of TSA23.
