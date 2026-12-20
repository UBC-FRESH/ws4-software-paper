# Handoff: E9d-hybrid decision experiment

Date: 2026-12-15
Branch: `feature/p4-internal-review`
Evidence: `notes/reference/e9d-hybrid-evidence.md`
Milestone evidence: `notes/reference/e0-e9-milestone-evidence.md`
Pins: `experiments/instances.lock.yaml`
Frozen configuration: `experiments/configs/e9d_hybrid.yaml`
For: the agent editing the manuscript with the maintainer

## What was run

A portfolio of 16 conventional schedules was ranked twice, by the deterministic conventional replay
(H0) and by a process ensemble over 20 common training tapes (H1). The selected schedules were
compared on 30 independent held-out tapes. In all, 440 process runs were made at
`b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42`: 320 training, 60 held-out, and 60 reproducing the
earlier milestone.

## Numbers to use

Ranking, top five of 16 (`paper/results/e9d_ranking.csv`):

| Rank | H0 | H0 harvest (m3) | H1 | H1 mean (m3) | H1 CVaR (m3) |
| --- | --- | --- | --- | --- | --- |
| 1 | L120-open-s42 | 103,524 | L120-open-s42 | 57,848 | 50,425 |
| 2 | L120-spatial-s7 | 102,718 | L120-spatial-s42 | 48,783 | 44,223 |
| 3 | L120-open-s7 | 102,484 | L120-spatial-s7 | 41,105 | 35,426 |
| 4 | L120-spatial-s42 | 102,334 | L100-spatial-s7 | 41,002 | 34,758 |
| 5 | L100-open-s42 | 90,797 | L120-open-s7 | 40,710 | 33,694 |

- H0 and H1 select the same schedule, `L120-open-s42`.
- 14 of the 16 schedules change rank; the rank correlation is 0.91.
- The process regime realizes about 44 percent of the conventional harvest on average.

Held-out comparison of the top two H1 schedules on 30 tapes, paired by seed
(`paper/results/e9d_heldout_comparison.csv`):

| Outcome | Mean difference | Standard error | Tapes favouring the H1 top |
| --- | --- | --- | --- |
| Harvested volume (m3) | +9,412.6 | 850.3 | 29 of 30 |
| Final live biomass (t) | +2,834.1 | 2,243.8 | 20 of 30 |
| Burned footprint (ha) | +20.3 | 24.7 | 16 of 30 |
| Target attainment | 0.0 | 0.0 | 0 of 30 |

Common random numbers (`paper/results/e9d_crn_check.csv`, ten tapes and 150 pairs): severity is
identical on every fragment both schedules burned in the same year, with a maximum difference of
0.0. Ignition sets are not identical, because a schedule that harvests a block leaves its
fragments fuelless and the fire process does not ignite a fuelless fragment; of 23,231 ignitions,
22,973 were shared and 258 were drawn by only one schedule.

Computational cost: 7,436 s for the 320 training runs, 1,380 s for the 60 held-out runs, and
2,524 s for the 60 milestone runs, summed over six parallel workers.

## Claim boundary

The manuscript may say:

- A conventional portfolio of 16 schedules was ranked by a deterministic replay and by a process
  ensemble over 20 common tapes, and the two rankings selected the same schedule.
- The process ensemble reorders the runners-up, and its ordering is confirmed on 30 held-out
  tapes: the first-ranked schedule harvests about 9,400 m3 more than the second, on 29 of 30
  tapes.
- The paired comparison uses common random draws, verified rather than assumed.

The manuscript may not say:

- That the scenario is a calibrated ecological projection. It is the engine's default fire regime,
  a hypothetical stress test; the public bundle ships no historical fire-size sample.
- That the process path attains the conventional harvest band. Under this regime it realizes about
  44 percent of the conventional harvest, and no held-out tape attains the band.
- That the experiment used the full protocol portfolio and tape budget. The plan allows up to 20
  schedules and asks for 20 training tapes and 30 held-out tapes; this run uses 16 schedules and
  meets the tape budget.
- That the held-out comparison covered the H0 and H1 selections as different schedules. They are
  the same schedule, so the frozen rule compares the top two H1 schedules.
- That the raster fire-growth sources or the FBP stand curves were used. The compiled dataset
  carries neither a fragment raster nor an analysis-unit identifier.

## Files

| Purpose | Path |
| --- | --- |
| Frozen configuration | `experiments/configs/e9d_hybrid.yaml` |
| Portfolio | `experiments/portfolio/portfolio.csv` and the 16 schedules |
| Plans and records | `experiments/run_matrix_e9d_train.csv`, `experiments/run_matrix_e9d_train_recorded.csv`, `experiments/run_matrix_e9d_heldout.csv`, `experiments/run_matrix_e9d_heldout_recorded.csv` |
| Per-run training outcomes | `paper/results/e9d_training_outcomes.csv`, 320 rows |
| Portfolio spatial audit | `paper/results/e9d_portfolio_spatial_audit.csv` |
| Ranking | `paper/results/e9d_ranking.csv` |
| Common-random-number check | `paper/results/e9d_crn_check.csv` |
| Held-out comparison | `paper/results/e9d_heldout_comparison.csv` |
| Milestone results and verification | `paper/results/milestone_results.csv`, `paper/results/verification_report.md` |
| Reproduction commands | section 10 of the milestone evidence note, and the scripts in `experiments/scripts/` |

## Merged-stack items completed

The merged-stack handoff (`notes/handoff-e9d-merged.md`) asked for a reproducibility gate, the
per-run training outcomes, the freeze provenance, regenerated lane figures, a corrected metadata
check, the treatment-area and spatial-compliance audit, and stronger common-random-number
diagnostics. All of them are done and recorded in `notes/reference/e9d-hybrid-evidence.md`, under
"Handoff items completed", with the artefact for each.

## Still open

- In `UBC-FRESH/ws4`: pull requests #1487, #1489, #1490, #1492 and #1494 are open and green; a
  merge go is requested on #1487. Issues #1480 and #1493 are open; #1493 has a pull request.
- The runs were made on a pre-merge integration revision. If any pull request changes, the
  experiment has to be re-run.
- In this project: the rest of E0 (the other instances and the public TSR crosswalk), lanes L1 and
  L2, and the confirmatory portfolio with its held-out evaluation on the flagship instance.
