# Scientific rebuild: evidence and remaining empirical work

Date: 2026-12-20. Draft based on main b5ffe2a9, plus the author-directed whole-block eligibility correction (UBC-FRESH/ws4#1498). This is a source map for the manuscript, not new simulation evidence.

| Manuscript content | Evidence |
| --- | --- |
| Fragment, block, track, product and spatial-account model | WS4 model definitions and conventional engine at the published revision; `unified-architecture-evidence.md`, `claim-basis.md` |
| Required eligibility intersection and atomic whole-block treatment | [Maintainer review on WS4 #1495](https://github.com/UBC-FRESH/ws4/pull/1495#issuecomment-7813688378), [correction #1498](https://github.com/UBC-FRESH/ws4/issues/1498); the historical runs do not establish this rule |
| Cohort representation, disturbance, fire footprint, timber accounting | WS4 process and fire implementations; `e0-e9-milestone-evidence.md`, `unified-architecture-evidence.md` |
| Hypothetical graph spread and fire parameters | WS4 graph fire implementation and experiment configuration at the pinned revision; `experiments/instances.lock.yaml` and the numerical experiment notes below; FBP and raster capabilities are described separately and not used in the reported experiment |
| Study areas, targets, run budgets and sampling | `e9d-v3-ranking-evidence.md`, `tsa29-readiness.md`, `tsa29-confirmation-evidence.md`, `experiments/instances.lock.yaml` |
| Historical portfolio feasibility, rank changes and verification | `e9d-corrected-evidence.md`, `e9d-v3-ranking-evidence.md`, `tsa29-confirmation-evidence.md`; `paper/results/e9d_v3_admissibility.csv`, `e9d_v3_spatial_prediction.csv`, `tsa29_admissibility.csv`, `tsa29_subset1000_chain_parity.csv` in the results directory |
| Historical rankings | `paper/results/e9d_v3_ranking.csv`, `paper/results/tsa29_ranking.csv` |
| Historical paired results and target attainment | `paper/results/e9d_v3_heldout_comparison.csv`, `paper/results/tsa29_confirmation.csv` |
| Earlier conventional scale and C5 comparison | `instance-inventory.md`, `c5-patchworks-verification.md`, `verification-run.md`; not a benchmark for the intended whole-block formulation |
| Earlier fire/no-fire transfer experiment | `e0-e9-milestone-evidence.md`, `paper/results/milestone_results.csv`, `nofire_results.csv`; archive only because of changed eligibility and accounting |

The paired table uses column means rounded independently, and paired difference means and two-sided 95% t intervals calculated from the 30 recorded differences (not from two independent samples). The figure source reads the ranking and paired CSVs directly, and distinguishes the historical partial-block policy from the intended model. The reported first-decade target is a subset-derived experimental target, not an allowable annual cut. Rankings across spatial policies are illustrative; within-policy comparisons are needed to identify the effect of the selection criterion without changing planning constraints. The TSA29 two leading candidates are not a contrast between selection methods: both methods selected the same candidate.

Reproduced the manuscript PDF locally with the publisher's class and Tectonic, checked that all 19 references used in the LaTeX source resolve, and inspected page layout. No WS4 simulations were executed during this rebuild. The original numerical results remain immutable; the correction should replace the primary results, not be described as a new ecological analysis. The remote handoff specifies verification of eligibility, both replacement portfolios, confirmation runs, explicit inventory vintage and actual study-area maps. The draft is not submission-ready until those are incorporated and independently reviewed. Funding details and final declarations require author verification.
