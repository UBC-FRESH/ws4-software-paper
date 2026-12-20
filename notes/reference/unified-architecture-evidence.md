# Unified estate and ecosystem process architecture — evidence audit

Date: 2026-12-14
Status: source/documentation inspection, not executed verification.
Audited WS4 main commit: 884876971c3d5cf5116d8dab937063ea615500f7. This is a candidate for E0 version freeze, not an approved release.
The maintainer identifies the synthesis of deterministic forest estate modelling and stochastic spatial ecosystem simulation as the primary contribution.

## Implementation and history

| Milestone | Merged commit | Evidence |
| --- | --- | --- |
| P144 stochastic landscape engine | https://github.com/UBC-FRESH/ws4/commit/d6522e3c7d33db395c55d8083d8a34de441c2f30 | Event record, keyed random tape, state/package and replay; initial fire slice |
| P179 generic executor | https://github.com/UBC-FRESH/ws4/commit/04bcb2816bf0eddf89ee3c2b5b4da5bcafa45819 | Generic event-source protocol |
| P185 LANDIS equations | https://github.com/UBC-FRESH/ws4/commit/b4986fed34f3a58ddf647d825f74f24ca599fbc2 | Python kernel and reference tests |
| P186 succession process | https://github.com/UBC-FRESH/ws4/commit/296e26a4cadf032b7dcb4d1a024c08a64eb5324b | Cohort transition source |
| P189 reference traits | https://github.com/UBC-FRESH/ws4/commit/850ca4241545bc483e462672096ed08e50aa9218 | 16-species trait table and age mortality |
| P199 live R parity | https://github.com/UBC-FRESH/ws4/commit/5523cb98a28c6c634c155b21c91b559cdd2b4223 | Randomized kernel comparison |
| P210 transition alignment | https://github.com/UBC-FRESH/ws4/commit/dded837ef610ee151805f4d2d2a6755f417bdbd3 | Annual transition alignment |
| Compiled dataset runner | https://github.com/UBC-FRESH/ws4/commit/fe7b3256f80d28abc0d67a432a18bb5ed3597c67 | Schedule evaluation from compiled tables |
| Topology and candidate search | https://github.com/UBC-FRESH/ws4/commit/c3d1afd96385e931bf76da84b80eb1f8195517f1 | Block topology and tracks in process search |
| Dataset optimizer | https://github.com/UBC-FRESH/ws4/commit/aa71fbbd24a1eb70344f87bf59b06d6765b030a8 | Process optimization command |
| Raster fire bridge | https://github.com/UBC-FRESH/ws4/commit/96f1641a923a90091a44e0e6fff7fa25281820ba | Raster growth into process executor |
| Fragment raster | https://github.com/UBC-FRESH/ws4/commit/bc2988d1675f92770e5467d745aab8b22f578a1d | Spatial support for growth fires |

Commands: GitHub commits/main, branches (first 100), search commits (stochastic landscape, process executor, LANDIS, process dataset, raster growth), and fetch_file at the pin. Roadmap and changelog identify completed phases. Branch history includes feature/p198-landis-r-parity and transition-alignment branches; merged commits above are stronger evidence than branch names.

## Contracts inspected

- [P144 design](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/notes/design/ws4-stochastic-landscape.md): controlled decisions and uncontrolled processes as events, management and ecological states, optional site support, keyed tape and account observers. Design aspirations (one optimizer, adaptive policies, continuous event time) are not proof of implementation.
- [Executor documentation](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/ecosystem-process.rst) and [executor source](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/executor.py): annual phase loop, canonical ordering within emitted batches, repeat until empty, owner/year/phase/scenario validation, optional apply_many, event log. Same-phase source declaration order and batch boundaries matter; no global continuous-time event queue or enforced exclusive state-write ownership.
- [Tape source](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/tape.py): BLAKE2b-derived stream key and NumPy Philox counter; key includes process, spatial unit, year and draw index. Common random numbers pair candidates but do not eliminate all scenario variance. Confirm reproducibility with independent runs.
- [Compiled dataset runner](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/ecosystem-dataset.rst) and [dataset source](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/dataset.py): reads tracks, features, curves, treatments and fragments; species-proportion curves split initial cohorts, defaults if unavailable, topology maps block edges to fragment edges, default vectorized LANDIS succession. Volume-to-biomass defaults density 0.5 t/m3 and expansion 1.5 are provisional; reference species aliases are not calibrated BC traits. ProcessDataset.evaluate, search, optimize, growth_fire_source and fragment support exist.
- [Management source](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/management.py): harvest fraction removes live cohorts, creates bare age-zero cohorts, preserves area, maps removed cohort to compiled target track where defined. Newer source carries track transitions beyond the older management docs; removal still simplified, not all conventional treatment/product semantics.
- [Evaluation source](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/evaluation.py): runs actual process scenario with management, succession, fire, salvage, regeneration and bridge. Objective validator rejects non-final-period, flow, risk-aggregated, accumulating-product and snapshot targets. Do not claim full estate goal programming on stochastic process path.
- [Process optimization](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/process-optimization.rst), [process search](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/process-search.rst), [dataset docs](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/ecosystem-dataset.rst): candidate ranking and bounded strict hill-climb with treatment windows and export of schedule; distinct from full conventional optimizer. Some docs are older than dataset code, so inspect current source and tests before claims.
- [Risk overlay](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/risk-optimization.rst), [scenarios](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/ecosystem-scenarios.rst): weighted scenario statistics incl. mean, quantile, probability and CVaR, account-multiplier overlay in conventional optimizer, validation split. Overlay is not full process simulation; do not claim full stochastic portfolio optimization.
- [Fire process](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/ecosystem-fire.rst) and [growth adapter](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/growth_fire.py), [estate fire](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/ws4/ecosystem/estate_fire.py): stochastic graph fire with optional FBP behavior, raster growth adapter, overlap/support and disturbance effects. Audit whether raster fuel input is refreshed dynamically versus precomputed, and which processes consume effects; no assumption of every-move recoupling.
- [LANDIS docs](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/docs/reference/ecosystem-landis.rst): sumB, competition, ANPP, developmental and age mortality; batch and per-fragment implementations. No full LBSE equivalence; dispersal, serotiny, resprouting and additional light competition not implemented.

## Existing quantitative verification, not newly reproduced

[P199 report](https://github.com/UBC-FRESH/ws4/blob/884876971c3d5cf5116d8dab937063ea615500f7/notes/reports/p199-landis-r-parity.md): randomized cases, live Biomass_core R reference (commit 21b3392324c2787a47751be808cbf9e595f308c0), max absolute error 4.73e-11 for age mortality; ANPP 4.97e-13, growth mortality 4.55e-13, competition 4.72e-16 or less, sumB zero. Captured fixtures, five tests reported passing at 1e-8 tolerance. Kernel comparison, not landscape validation.

Current LANDIS docs report P200 10 x 10 100 m landscape, 10 years, P210 aligned year-10 biomass 9444 vs 9460 (-0.169%); P211 heterogeneous case 10809.75 vs 10822 (-0.113%). Reproduce pinned scripts, verify units/time alignment (including annual offset vs end-of-year), and retain residuals rather than claim identical full trajectories. These are toy references, not BC calibration.

## Claim boundary

The central claim is an integrated framework with deterministic estate optimization and native stochastic landscape-process simulation, a common compiled representation and schedule/target interfaces. It is not a claim of a single fully unified optimizer, general continuous-time DES, exact full LANDIS/SpaDES parity, or calibrated disturbance and cohort-yield feedback for all treatments. A new process source may be demonstrated via a small test; no wind/insect/drought module claimed unless inspected. Comparative novelty requires a bounded literature review of forest estate tools and landscape process systems. No private data, model runs, independent verification or software changes performed for this audit.
