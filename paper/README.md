# EMS manuscript working draft

Date: 2026-12-14
Venue: Environmental Modelling & Software (research article)
File: paper.tex

The LaTeX manuscript has been retargeted and retains the existing pilot evidence. It is not submission-ready. See notes/adr/0006-ems-venue.md, notes/section-plan.md and notes/ems-simulation-plan.md for the accepted venue, research structure and detailed experiments E0–E6. Replace preliminary evidence with independently checked new results and maps after execution. Existing figure PDFs and CSVs remain historical pilot evidence; see notes/reference/instance-inventory.md, verification-run.md, claim-basis.md and impact-evidence.md. WS4 v0.2.0 is the historical claim basis; the experiment release is frozen in E0. No new model run or local LaTeX compilation during retargeting. The current journal guide could not be retrieved; verify its precise requirements before submission. Funding, competing interests, AI disclosure, author review and code/data archival remain outstanding.


## E0/E9 pilot and E9d-hybrid incorporated

The draft reports the final 60-run TSA23 transfer pilot and the 16-candidate/20-training/30-held-out hybrid ranking experiment from `notes/reference/e0-e9-milestone-evidence.md`, `notes/reference/e9d-hybrid-evidence.md`, `experiments/instances.lock.yaml` and the current CSVs. H0 and H1 choose the same schedule; their decision is unchanged. The comparable held-out result is the ensemble winner versus runner-up. Five WS4 PRs have merged; the exact execution commit is published and the recorded tree hashes match. The scenario is not calibrated. The independent post-filter opening/green-up audit passes for the eight constrained schedules; trajectory PDFs have been regenerated. The treatment-age window audit identifies a separate unresolved replay correctness gate (WS4 #1439): 58.42% of reported harvested exposure was outside the last selected definition's window, not necessarily outside all eligible windows. Treat the existing results as permissive replay, not operational feasibility. Full ecological restart is not claimed. See `notes/handoff-e9d-treatment-eligibility.md` before TSA29 confirmation. E0 is partial; E9 pilot decision evidence is incorporated, with flagship confirmation and other protocol checks outstanding. No journal submission.
