# Change Log

Newest entries last. Each milestone gets a dated entry that matches the roadmap status and the GitHub issue comments.

## 2026-12-12

- Created WS4 Software Paper from the UBC-FRESH dev workflow seed. The agent contract, roadmap, docs skeleton, and validator came from the seed. Every phase is planned, and no parent issues exist yet.

## 2026-12-12

- P0.1 Recorded the paper plan in `notes/paper-plan.md`, the WS4 evidence inventory and the venue requirements in `notes/reference/`, and adapted `AGENTS.md`, `README.md`, and the docs page to this project. Commit `7b16ad6`. The task's scope grew to include the contract adaptation, and that change is recorded in a comment on issue #8.
- P0.2 Proposed `notes/adr/0001-venue-and-submission-window.md` and `notes/adr/0002-manuscript-location.md`. Both stay `proposed` until the maintainer decides in P1.1. Commit `ca7df9d`.
- P0.3 Created the issue tree: parent issues #1 to #7 for phases P0 to P6, and child issues #8 to #11 for the Phase 0 tasks, each linked as a sub-issue of #1. Recorded the numbers in `ROADMAP.md` and set Phase 0 to `active`. Commit `cf49864`.
- P0.4 Dashboard on the head commit of `feature/p0-bootstrap`: lint, format, types, tests, validator, and docs are green, and the overall verdict is GREEN. The validator reports three warnings, for the recommended files `LICENSE`, `CODE_OF_CONDUCT.md`, and `CITATION.cff`, which do not exist yet. The license is a P1.4 decision.
- P0.4 Made the repository public and enabled GitHub Pages, on the maintainer's approval. Before the flip, the names of private manuscript repositories were removed from `notes/reference/ws4-evidence-inventory.md`. The `Docs` run 49017203765 was re-run and concluded success, and `https://ubc-fresh.github.io/ws4-software-paper/` returns HTTP 200. The repository still has no license file, which is the P1.4 decision.
- P0.4 Recorded the venue evidence in `notes/reference/venue-comparison.md` after the maintainer questioned the first venue proposal, and superseded ADR 0001 with `notes/adr/0003-target-venue.md`. The recommendation is now a domain paper as the primary, with an optional short software paper as a companion. The plan note, the docs page, the roadmap, and the agent contract follow the venue rather than assume one.
- P0.4 Opened pull request #12 from `feature/p0-bootstrap` into `main`, and wrote the close-out report in `notes/reports/p0-closeout.md`. The report records one red CI job on `main`: the `Docs` workflow's deploy job fails because GitHub Pages is not enabled for this private repository. The report names the command that fixes it, and that command waits for the maintainer's approval. The pull request is queued and has not merged.

## 2026-12-14

- P1.1 The maintainer chose SoftwareX as the venue. `notes/adr/0004-softwarex-venue.md` records the decision and supersedes ADR 0003. ADR 0002 is amended for the SoftwareX rules and stays `proposed` until the maintainer confirms it.
- P1.1 Aligned the plan with the decision: `notes/paper-plan.md` carries the five mandatory sections, the code metadata table, the 4,000-word limit, and the impact evidence needs; `ROADMAP.md` rewrites P1 to P6 against the template; `docs/plan.rst` and `AGENTS.md` follow.
- Phase 0 closed. Pull request #12 was squash-merged as `009c173`, the branch `feature/p0-bootstrap` was deleted, and issue #1 was closed with a closeout comment that cites the merge commit. `main` is green on CI and on the docs deploy.
- Phase 1 launched on `feature/p1-scope-design`: the roadmap sets P0 to `complete` and P1 to `active`, and child issues #13 to #17 were created and linked as sub-issues of #2.
- P1.1 Verified the venue facts from the publisher and the library: impact factor 1.9, CiteScore 3.9, article processing charge USD 1,920, and handling times of 7, 43, and 98 days; the publisher requires a declaration of generative AI use before the references; and SoftwareX is on the CRKN-Elsevier eligible list in the "Core Gold APC Discount Eligible" sheet. The Clarivate master-list record could not be read, and the discount percentage and the 2027 coverage are still open.
- P1.2 Wrote `notes/section-plan.md`: the section map with sources and evidence, the statement of need, the related-work triage, the claims the paper will not make, and a word budget against the 4,000-word limit.
- P1.3 Wrote `notes/authorship.md`. The task stays open: the lab's co-authorship guidelines could not be read by the agent, and the author list, the confirmations, and the acknowledgements are the maintainer's.
- P1.4 Added `LICENSE` (MIT) and `LICENSE-paper.md` (CC BY 4.0), and recorded the choice in `notes/adr/0005-licenses.md`, which stays `proposed`. The repository is no longer in the default all-rights-reserved state.
- P1.5 Set the schedule in `ROADMAP.md` and `notes/paper-plan.md`: internal review 2027-04-16, submission window 2027-04-19 to 2027-04-30 with a target of 2027-04-23, and a two-week review cadence with the first review on 2026-12-28.
- P1.1, P1.3, and P1.4 closed out. ADR 0002 and ADR 0005 are accepted, the acknowledgements and the other-contributor check are recorded in `notes/authorship.md`, and the license files are in place. The close-out report is `notes/reports/p1-closeout.md`.
- Phase 2 launched on `feature/p2-evidence-readiness`: child issues #20 to #24 were created and linked as sub-issues of #3.
- P2.1 Recorded the venue readiness of WS4 in `notes/reference/ws4-venue-readiness.md`. Every hard requirement is met except the support email, and the licence file name `LICENSE` is accepted in published forks.
- P2.2 Recorded the impact evidence in `notes/reference/impact-evidence.md`: seven public dependent repositories, five of them model instances, against 25 downloads in a month, one star, and no forks.
- P2.3 The support email is set. The change was made in `UBC-FRESH/ws4` under that repository's own workflow: issue #1457, branch `issue-1457-support-email`, pull request #1459 squash-merged as `80bb035`, with that repository's CI green on all five jobs. `notes/reference/ws4-venue-readiness.md` records the evidence and the one consequence: the `v0.2.0` tag still carries the placeholder, and the fix ships in the next release.
- Phase 3 launched on `feature/p3-manuscript`: child issues #26 to #32 were created and linked as sub-issues of #4.
- P3.1 The related work is now verified. The systematic review's findings, 23 studies from 2005 to 2024 that are hard-coded to sites, rarely open source, and without independent validation, replace the sentence about commercial systems, which was removed for want of a record.
- P3.2 The architecture figure and a five-command listing are in the paper. The figure is produced by `paper/make_figures.py`.
- P3.3 The example figure is in the paper, and a fresh run reproduced all nine recorded account rows with no mismatches.
- P3.4 The impact section now cites the WS3 paper, which names the WS4 prototype, and records that no published study uses WS4, with the searches that established it.
- P3.5 The abstract is 86 words and the main text about 2,100 words, against limits of about 100 and 4,000.
- P3.6 The reference list cites the published WS3 paper and the published review, with DOIs confirmed through Crossref.
- P3.7 The manuscript compiles with the publisher's document class, generated from the CTAN package, in nine pages.
- P2.3 All five Phase 2 tasks are complete.
- Phase 4 launched on `feature/p4-internal-review`: child issues #34 to #37 were created and linked as sub-issues of #5.
- P4.1 Recorded the template and guide check in `notes/review/template-check.md`. Six items were not satisfied: the CRediT statement, the competing-interest declaration, the data availability statement, the commercial-use sentence, the location of the example inputs, and the single-author voice.
- P4.2 Wrote the fresh-eyes protocol and ran a documentation walkthrough in its place, recorded in `notes/review/fresh-eyes.md`. The walkthrough hit two failures, both in the paper's instructions. Two software documentation defects were filed as `UBC-FRESH/ws4#1471` and `UBC-FRESH/ws4#1472`. The human test is outstanding.
- P4.3 Assembled the review package in `notes/review/review-package.md` and recorded the internal review in `notes/review/internal-review.md`, with seven findings. The author's own review is outstanding.
- P4 review compared the draft with three published SoftwareX papers and one current submission. The record is `notes/review/benchmark-comparison.md`: 2,240 words against 3,896 to 5,037, two references against 13 to 34, and 100 percent self-citation against 18 to 23 percent.
- The review found the material to fix it in this workspace. `notes/reference/instance-inventory.md` records 34 real instances with official schedules, and one verified run: TSA02, 70,103 fragments, 100 years, 3.39 seconds, and an even-flow harvest within 0.4 percent of target.
- The rebuild plan is `notes/manuscript-rebuild-plan.md`, carried as tasks P4.5 to P4.9, issues #39 to #43, linked to the Phase 4 parent.
- P4.5 to P4.9 The manuscript was rebuilt against published SoftwareX papers. The two-fragment example is replaced by results on eight real instances, three search runs are reported with their limits, the reference list holds 25 verified works with 8 percent self-citations, and the prose leads with results. The checks were re-run on the rebuilt draft.
- The rebuild data is in `paper/instance_results.csv`, `paper/flow_series.csv`, `paper/search_results.csv`, and `paper/species_mix.csv`, and every figure is drawn from them by `paper/make_figures.py`.
- P4.4 Applied every accepted finding, re-ran the claim check, and recorded the decisions in `notes/review/review-log.md`. The manuscript now compiles in ten pages with 87 abstract words, about 2,240 main-text words, and two figures.
- All seven Phase 3 tasks are complete, and the close-out report is `notes/reports/p3-closeout.md`.
- Phase 3 is recorded as complete in this commit. The merge of pull request #33 and the close of issue #4 follow immediately.
- Phase 2 is recorded as complete in this commit. The merge of pull request #25 and the close of issue #3 follow immediately. The close-out report is `notes/reports/p2-closeout.md`.
- P2.3 Opened `UBC-FRESH/ws4#1457` for the support email, which the maintainer supplied as `gregory.paradis@ubc.ca`. The change belongs to that repository's own workflow.
- P2.4 Ran the synthetic landscape end to end from a clean environment against `v0.2.0`. The run reproduced the documented values exactly, and the record is `notes/reference/verification-run.md`. The route-event cache speedup is dropped from the paper, because it could not be re-measured here.
- P2.5 Froze the claim basis on `v0.2.0`, commit `7ec919ee`, in `notes/reference/claim-basis.md`.
- Wrote the manuscript draft at the maintainer's direction, during Phase 2: `paper/paper.tex` and `paper/README.md`. The body is about 1,900 words against the 4,000-word limit, with four open items marked in the source.
- Phase 1 is recorded as complete in this commit. The merge of pull request #18 and the close of issue #2 follow immediately.
- The decision was made during Phase 0's queued state, so it is recorded now and P1.1's checkbox stays open until its remaining subtasks are done: the metrics from the primary sources, the generative AI declaration, the article processing charge funding, and the confirmation of ADR 0002.


## 2026-12-14

- Reframed `paper/paper.tex`, documented alternative venue and experiment plan in `notes/review/scientific-redevelopment.md`, corrected the claim language and logged the review. Existing numerical evidence retained; no new simulations or source-code audit. Static citation and environment checks passed. Local dashboard and LaTeX compilation not run; CI and maintainer review pending. No phase closure or venue change.
- P4.3 Initial CI run `49423023501` failed because this changelog heading did not conform to the required date-only format. Corrected the heading without changing any quality gate; replacement CI is pending.


## 2026-12-14

- P4.3 Previous corrected manuscript CI `49423243603` completed successfully. Maintainer approved retargeting to Environmental Modelling & Software. ADR 0006 supersedes SoftwareX; updated roadmap, agent contract, manuscript heading, section plan, docs and issue #36. Added detailed E0–E6 simulation protocol with pinned public FEMIC gitlinks and explicit preflight/verification gates. No simulations, annex materialization, local compilation or local dashboard performed; new CI pending. No merge, release or submission.


## 2026-12-14

- P4.3 Prior EMS retarget CI `49425128937` passed. Maintainer excluded GBR, identified TSR-grounded TSA29/TSA23/TSA27, northeast cohort, CLEWs, native fire and public portals. Updated protocol, planning surfaces and application evidence note. Public metadata and documentation inspected; no payload retrieval, simulations or direct portal availability verification. CI pending; no merge or submission.


## 2026-12-14

- P4.3 Previous protocol CI `49428336708` passed. Audited WS4 source/docs and commit history at `884876971c3d5cf5116d8dab937063ea615500f7`; recorded native ecosystem architecture in `notes/reference/unified-architecture-evidence.md`. Reframed manuscript around deterministic/stochastic convergence and added essential E9 verification/decision experiments. No model execution or TeX compile. New CI pending; no merge or submission.


## 2026-12-14

- P4.3 Prior unified-architecture CI `49428864862` passed. Maintainer emphasized hybrid workflows enabled by the common compiled representation. Updated manuscript and E9 protocol to prioritize conventional schedule generation followed by native process ensemble evaluation/ranking, controlled interchange audit, conditional multi-fidelity refinement and adaptive restart. No new runs or local compilation; no claim of zero translation noise or implemented general adaptive optimizer. CI pending; no merge.


## 2026-12-14

- P4.3 Hybrid-workflow CI `49429257770` passed. Audited historical C5 verification notes P8–P13/P17 and performance records; recorded public-safe evidence and restricted sample boundary in `notes/reference/c5-patchworks-verification.md`. E1c now prioritizes the existing C5 differential benchmark and targeted regression, with separate public reproducibility. Updated LaTeX and planning documents. No proprietary data accessed or redistributed, no new runs or TeX compilation. CI pending; no merge.
## 2026-12-15

- P4.3 First experimental milestone: E0 partial and the first stage of the E9 hybrid workflow. The public TSA23 bundle was downloaded once, verified against its published checksum and inspected before extraction; WS4 was frozen at `884876971c3d5cf5116d8dab937063ea615500f7` and installed from an archive. A deterministic 1,000-block subset was built, three contrasting conventional schedules were optimised against it, and the schedules were transferred unchanged into the native process engine and evaluated on five common seeds in two lanes, the default fire regime and a fire-off lane. Evidence: `notes/reference/e0-e9-milestone-evidence.md`; inputs: `experiments/instances.lock.yaml`; results: `paper/results/`. Under the default regime the result is a null, because the seed spread is larger than the difference between arms; with fire off the arms separate cleanly. Five defects were filed in `UBC-FRESH/ws4` (#1481 to #1485), including a state defect that puts 24.1 percent of the reported live biomass above every species maximum at ten years. `paper/sweep_instances.py` now writes its CSV files with LF endings, which the workflow validator requires. The mypy configuration changed: `mypy_path` now includes `experiments/scripts` so the new unit tests type-check the experiment scripts, and the missing-import override covers `matplotlib` and `pyarrow`, which CI does not install; no gate was weakened and no threshold moved. Dashboard on this working tree: lint, format, types, tests, validator and docs are GREEN, with 169 tests passing at 100 percent coverage of `scripts/`. No merge, release or submission.

- P4.3 Manuscript editorial handoff: previous head `7f849a1` CI `49470519471` passed. Incorporated current corrected TSA23 E0/E9 pilot in LaTeX and planning surfaces, checked both WS4 commit trees and recomputed CSV aggregates. Documented the burned-area discrepancy and distinct area definitions in the milestone evidence note. E0 and E9 remain open; no proprietary inputs, new model runs, TeX compile, local dashboard, merge or submission. New CI pending.

## 2026-12-15

- P4.3 Made the hybrid workflow scientifically usable and re-ran the pilot on one frozen revision. In `UBC-FRESH/ws4`: five named burned-area measures with an independent conservation test, run metadata that counts fragments and cohorts separately, and a schedule error that names the conversion (#1487); harvested-volume accounting from the compiled treatment and product definitions, with exact equivalence to `ws4 simulate` on a no-disturbance fixture (#1489); documented FWI inputs for the fire-behaviour path, with the audit that the realized fuel load decides spread while the FBP parameterization does not vary with the stand (#1490); and an export that writes a realized cohort state back as a compiled dataset, preserving structure and re-deriving ecology (#1492). The pilot ran 60 process runs across three lanes at `680c2700`; in the fire-off lane the process path's harvested volume equals the conventional replay exactly, and the six protocol checks pass. Evidence in `notes/reference/e0-e9-milestone-evidence.md`, handoff in `notes/handoff-e0-e9.md`. Local dashboard green; no merge, release or submission.
>


## 2026-12-15

- P4.3 Editorial integration after Stage A/B handoff: source PR head CI and independently recalculated published summaries checked; WS4 PRs #1487, #1489, #1490, #1492 and #1494 merged in dependency order to `0274027af77a5af7682bf6a4e516ed330139b18c`. Previous paper CI `49650686135` green; combined WS4 CI and new paper CI pending. Updated the EMS draft with final 60-run verification, 16-candidate H0/H1 ranking and 30 held-out pairs; the chosen schedule is unchanged. Preserved actual execution pin `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42` (not yet retrievable from GitHub) and recorded tree-verification gate. No new model runs, no paper merge, no release or submission.

- P4.3 Paper CI `49659148412` passed after manuscript reconciliation; recorded the remote-dev reproduction and flagship handoff in `notes/handoff-e9d-merged.md`. Corrected residual overstatements in the decision evidence note. WS4 Docs failed before Sphinx at runner apt update (HTTP 403 at Microsoft package source); failed job rerun requested. New documentation-only paper CI pending.

- P4.3 Compiled revised manuscript with Tectonic 0.17.0 and the Elsevier `elsarticle` class (24 pages, exit 0); split the legacy wide instance table, shortened the new paired-results table headings, wrapped the command example, and fixed a pre-existing author citation warning. No unresolved references and only a 2.43 pt output-active overfull warning in the final compile. New paper CI pending.

- P4.3 (2026-12-15) Author-authorized editorial audit: posted TSA23 treatment-window exposure evidence on `UBC-FRESH/ws4#1439` (comment 7757569898), created `notes/handoff-e9d-treatment-eligibility.md`, reconciled the manuscript with the published source pin, archived training outcomes, expanded CRN and spatial audit, and made age-aware replay verification a prerequisite for TSA29 confirmation. Original data and execution pin unchanged. ChatGPT (GPT-6.2) prepared the editorial changes and handoff; no WS4 simulation, local LaTeX build or dashboard executed in this session. CI and remote dashboard/build verification remain required; P4.3 stays open.

## 2026-12-17

- P4.3 Published the convergence plan in `notes/convergence-plan.md` and bounded the remaining work to six tasks (#44 to #49), three decisions, and a stop rule. The roadmap's open-ended E-list is now either a task with an exit criterion or an explicit deferral with its consequence for the claims. The plan also records that expanding the TSA29 topology to the whole instance is not required for any claim in scope.
- P4.3 Closed E1: WS4 resolves a compiled treatment by pre-event age in every path, and the optimizer's per-block prediction agrees with an independent strict full replay (TSA23 residuals 0.0 for product and feature accounts and final state, areas 5.05e-06 ha; TSA29 subset residuals 0.0 and 3.6e-06 ha under the strict, legacy and whole-block policies). WS4 pull request #1495, 2,741 tests, green CI.
- P4.3 Closed the corrected TSA23 portfolio: 16 candidates, all admissible under an independent strict replay, with predicted and realized spatial rules agreeing.
- P4.3 Retrieved, verified and qualified the TSA29 instance through the local FEMIC DataLad hierarchy, resolved the manifest checksum against the revision history, and froze the confirmation protocol in `experiments/configs/tsa29_confirmation_protocol.yaml`.
- P4.3 T5 closed: ws4 pull requests #1495 and #1497 are merged into `main` as `957a256` and `3aa7c16`; the merged tree equals the tested head `6d241388`, so every reported run stands. Only T6 (author sign-off) remains.

## 2026-12-20

- P4.3 Author-directed scientific rebuild after the merged internal review. New branch `feature/p4-scientific-rebuild` starts from main `b5ffe2a9`. The author's treatment eligibility requirement on WS4 #1495 was not enforced by the historical partial-block experiment; correction tracked in WS4 #1498 and `notes/handoff-block-eligibility.md`. Reopen only the affected verification and two-landscape portfolio comparisons; do not reopen deferred experiments. Replaced the manuscript with a scientific model formulation, methods, preliminary results and discussion, 19 cited references and three reproducible figures. Existing raw evidence remains unchanged. Tectonic compile succeeded (20 pages; no undefined citations or references; minor box warnings for running header and URLs). Local figure generation succeeded; full repository dashboard not run here; PR CI is pending. T6 and author approval remain outstanding.
- P4.3 Whole-block treatment eligibility correction (WS4 #1498, PR #1499; branch `feature/p4-scientific-rebuild`). A block is now operable for a treatment only when every constituent fragment's own track offers it and its own pre-event age is inside a compiled window; a missing treatment vetoes the block. The optimizer candidate generation, the native kernel, the simulator and the process path share the intersection; the nonstandard partial-block and legacy modes remain for audit only. Evidence in `notes/reference/block-eligibility-corrected-evidence.md`: on both pinned 1,000-block subsets no block is operable for clear-cut, the 32 archived schedules treat 0 ha and harvest 0 m3, the 16 regenerated candidate slots per subset are empty and inadmissible, and the decadal harvest targets are unattainable on these partitions. Prior results are preserved as historical policy evidence.

## 2026-12-24

- P4.3 The maintainer confirmed the managed-part treatment definition in WS4 #1499: every managed constituent must qualify, no treatment is applied to unmanaged portions, and a block with no managed area is inoperable. Supersedes the December 20 empty-set interpretation. Updated the manuscript's equations, schematic, experimental audit and discussion; removed historical partial-block rank and holdout results from the article, leaving them archived. Current evidence at `b68d274d`/paper `c2e452a`: 507 and 251 initially operable blocks; 3/16 and 15/16 old schedules meet all three decadal timber bands, not proof of spatial feasibility. The independent review findings on PR #1499 and the corrected portfolio/paired evaluation remain open. Handoff updated and issue #1498 corrected. No production reruns or merge by the editor. Static citation, figure presence, and LaTeX-environment checks passed; regenerated the model schematic. A fresh PDF compile was not available: unrestricted Tectonic resource download was blocked and offline resources were missing. CI pending.

- P4.3 Final EMS editorial review: downloaded the live compiled Overleaf PDF, checked pinned WS4 source behaviour, recalculated current experimental summary values, verified bibliography metadata and re-read the journal's author guide. Corrected graph construction and interpretation, shortened the abstract, rebuilt four figures for readability and target attainment, added highlights and graphical abstract, updated availability and author-confirmed funding, and compiled the revised manuscript locally. No experiments or input pins changed. Full dashboard unavailable from partial workspace; PR CI pending. Author approval and independent usability test remain. See `notes/reports/p4-ems-final-editorial-2026-12-24.md`.

## 2026-12-25

- P4.3 Addressed both PR #52 review findings: archived pinned graph-fire source hashes, inspection ranges, executable source checks and outputs in `notes/reference/pinned-graph-fire-source-verification.md`; recorded ChatGPT/model identification, unavailable build/version identifiers and human review status in the editorial report. Python 3.12.16 source probe passed; prior PR CI run `51650570980` green; fresh CI required before the maintainer-authorized merge for Overleaf review. No change to manuscript, figures, software or experimental results; author sign-off and P4 closeout are not implied.

## 2026-12-28

- P4.3 Updated the software availability statement and licensing decision to reflect the
  maintainer-directed WS4 switch to MIT (WS4 PR #1500), preserving Apache-2.0 provenance for
  the tested revision. No change to the manuscript licence, experimental inputs, results or
  claims. Evidence: `notes/reference/ws4-license-change-2026-12-28.md`. PR CI pending.
