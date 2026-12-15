# EMS manuscript working draft

Date: 2026-12-14
Venue: Environmental Modelling & Software (research article)
File: paper.tex

The LaTeX manuscript has been retargeted and retains the existing pilot evidence. It is not submission-ready. See notes/adr/0006-ems-venue.md, notes/section-plan.md and notes/ems-simulation-plan.md for the accepted venue, research structure and detailed experiments E0–E6. Replace preliminary evidence with independently checked new results and maps after execution. Existing figure PDFs and CSVs remain historical pilot evidence; see notes/reference/instance-inventory.md, verification-run.md, claim-basis.md and impact-evidence.md. WS4 v0.2.0 is the historical claim basis; the experiment release is frozen in E0. No new model run or local LaTeX compilation during retargeting. The current journal guide could not be retrieved; verify its precise requirements before submission. Funding, competing interests, AI disclosure, author review and code/data archival remain outstanding.


## E0/E9 pilot incorporated

The manuscript now reports the corrected TSA23 hybrid-workflow pilot from `notes/reference/e0-e9-milestone-evidence.md`, `experiments/instances.lock.yaml` and the current `paper/results/` CSVs/figures. Conventional optimization used `88487697`; corrected process runs used `a1a65cfa`, tree-identical to `07054c10`. E0 is partial and E9d-hybrid has not been executed. The editorial reconciliation in the evidence note distinguishes annual-deduplicated and whole-horizon burned area; do not cite superseded outputs. No new simulation or LaTeX compile in this editorial revision.
