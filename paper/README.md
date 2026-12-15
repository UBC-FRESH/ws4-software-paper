# EMS manuscript working draft

Date: 2026-12-14
Venue: Environmental Modelling & Software (research article)
File: paper.tex

The LaTeX manuscript has been retargeted and retains the existing pilot evidence. It is not submission-ready. See notes/adr/0006-ems-venue.md, notes/section-plan.md and notes/ems-simulation-plan.md for the accepted venue, research structure and detailed experiments E0–E6. Replace preliminary evidence with independently checked new results and maps after execution. Existing figure PDFs and CSVs remain historical pilot evidence; see notes/reference/instance-inventory.md, verification-run.md, claim-basis.md and impact-evidence.md. WS4 v0.2.0 is the historical claim basis; the experiment release is frozen in E0. No new model run or local LaTeX compilation during retargeting. The current journal guide could not be retrieved; verify its precise requirements before submission. Funding, competing interests, AI disclosure, author review and code/data archival remain outstanding.


## E0/E9 pilot and E9d-hybrid incorporated

The draft reports the final 60-run TSA23 transfer pilot and the 16-candidate/20-training/30-held-out hybrid ranking experiment from `notes/reference/e0-e9-milestone-evidence.md`, `notes/reference/e9d-hybrid-evidence.md`, `experiments/instances.lock.yaml` and the current CSVs. H0 and H1 choose the same schedule; their decision is unchanged. The comparable held-out result is the ensemble winner versus runner-up. Five WS4 PRs have merged; the exact pre-merge execution commit still needs publication and tree equivalence verification. The scenario is not calibrated. No independent post-filter spatial-feasibility check for the portfolio or full ecological restart is claimed. Previous trajectory PDF references are removed pending regeneration from the latest CSV. E0 is partial; E9 pilot decision evidence is incorporated, with flagship confirmation and other protocol checks outstanding. No journal submission.
