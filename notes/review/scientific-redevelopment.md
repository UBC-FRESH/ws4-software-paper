# WS4 scientific redevelopment: proposed direction

Date: 2026-12-14
Status: historical proposal; EMS accepted in ADR 0006 on 2026-12-14. Active protocol: notes/ems-simulation-plan.md.

## Editorial decision

At the time of the preceding revision the SoftwareX ADR remained in force pending approval. The revised manuscript retains its template and recorded results, but centers the separable forest-state, management-decision, and landscape-evaluation representations. Spatial target penalties are distinguished from hard constraints, the option model is not used as an optimality oracle for the different simulator objective, and schedule replay is not called large-scale spatial optimisation. No new simulations were run in this revision.

## Candidate journals

1. Environmental Modelling & Software: recommended for a full methods/software article with substantial verification, comparison against alternatives, controlled scaling, and a meaningful multi-objective case. Publisher scope: https://shop.elsevier.com/journals/environmental-modelling-and-software/1364-8152 (accessed 2026-12-14). Current draft is not ready for that venue.
2. Ecological Informatics: natural companion to WS3, if ecological spatial metrics and computational evaluation are central. Publisher scope: https://shop.elsevier.com/journals/ecological-informatics/1574-9541 (accessed 2026-12-14).
3. Forest Ecology and Management: better for a substantive forest management/ecological trade-off study than a package description.
4. Forest Policy and Economics: attractive for generalisable policy/economic trade-offs; would require a different emphasis.
5. SoftwareX: retain as a short software-publication option; no automatic venue switch or duplicate publication.

Avoid overlapping papers that report the same contribution. If the flagship methods paper is pursued, a second software note is optional, not a default.

## Evidence and experiment backlog (proposed; no results implied)

| ID | Question | Design and acceptance evidence |
| --- | --- | --- |
| E1 | Correctness | Analytical fragment/transition/operability fixtures; conservation of extensive quantities during compilation; independent patch and route oracles; replay randomly sampled candidate moves against full simulation. Reconcile the greedy-seeding anomaly before relying on seeded runs. Compare equivalent accounts with WS3 and, if licensed/access available, Patchworks. Document tolerances, discrepancies and failures. |
| E2 | Management resolution | Hold the fragment inventory and dynamics fixed; compare alternative supplied partitions, verify whether changing grouping avoids recompilation, measure eligible treatment sets, resource accounts and runtime. Do not claim endogenous block design unless the release implements and tests it. |
| E3 | Spatial trade-offs | Select an estate with usable topology, habitat definitions and roads. Compare aggregate optimisation followed by allocation, direct block scheduling with timber targets, then joint spatial scheduling. Hold horizon, yield and eligibility fixed. Vary timber/habitat targets systematically; independently assess schedules, report opening/green-up violations, core area, realised volume and routing costs. Map outcomes at common offsets. Use actual nondominated solutions, not assumed Pareto optima. |
| E4 | Search quality | Compare seeding and selected heuristic configurations at matched budgets over multiple recorded seeds; show convergence and variability, time to feasible schedule and violations. Compare exact and heuristic solutions only for identical formulations and evaluation; report bounds/status. Test spatial moves as an ablation, not a prerequisite. |
| E5 | Scale | Retain the eight TSAs for heterogeneous schedule replay. Add controlled nested instances and spatial optimisation at increasing scales; measure compilation, load, memory, full and incremental evaluation, search throughput and objective quality under fixed budgets. Log CPU, RAM, OS, release, dependencies, topology, period count and account complexity. |

Prioritise E1, E3 and a defensible E5 before expanding to a full research article. Treat E2 and E4 as supporting evidence, not an exhaustive algorithm paper. The case should be a new experiment for this manuscript; do not reuse unpublished results from other FRESH manuscripts. Archive exact input provenance, commands, targets, weights, seeds, raw and summarised outputs, figure scripts, and a pinned code release. Do not promote an experimental proposal into the abstract or results before evidence exists.

## Figure plan

Conceptual fragment/block/landscape diagram; execution architecture; study-area and schedule maps; timber versus spatial outcomes; convergence; controlled scalability. The existing figures are retained only where they support recorded results. A map and trade-off plot require new experiment outputs.

## Evidence consulted in this revision

- Existing release/behaviour: notes/reference/claim-basis.md; notes/reference/verification-run.md.
- Existing numerical evidence and limitations: notes/reference/instance-inventory.md; paper/instance_results.csv and search_results.csv as indexed by that note.
- Adoption: notes/reference/impact-evidence.md.
- Nelson and Errico (1993), publisher abstract, https://doi.org/10.1093/forestscience/39.1.137: aggregate approximations for adjacency/exclusion periods.
- Liu and Nelson (2000), publisher abstract, https://doi.org/10.1016/S0304-3800(99)00217-3: target-oriented spatial and temporal ecosystem design in FSOS.
- Patchworks features, https://spatial.ca/patchworks/: ForestModel XML, MatrixBuilder and spatial targets. Documentation, not a comparative benchmark.
- All three external references accessed 2026-12-14; no source code audit or independent benchmark was performed.

## Agent assistance and review

ChatGPT (GPT-6.2), 2026-12-14: literature lookup, editorial critique, conceptual notation, LaTeX rewrite and experimental planning. No software execution, code change in WS4, or human sign-off. Existing numerical results were preserved from the branch records. Static citation-key and LaTeX environment pairing checks passed; local compilation and dashboard were not executed. CI and human review are outstanding. Funding and declarations remain author decisions.
