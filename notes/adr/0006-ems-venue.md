# ADR 0006: Environmental Modelling & Software as primary venue

Status: accepted
Date: 2026-12-14
Issue: #36 (P4.3)
Supersedes: notes/adr/0004-softwarex-venue.md

## Decision

The maintainer explicitly approved retargeting to Environmental Modelling & Software (EMS) on 2026-12-14. Prepare a full research article on the WS4 modelling architecture and its independently evaluated application to spatial forest estate planning. Reuse public FEMIC instance library artifacts at pinned revisions. No automatic companion SoftwareX publication; avoid overlapping papers.

## Rationale

EMS welcomes framework development, integration, decision support, model evaluation, and comparisons with alternatives (publisher scope, https://shop.elsevier.com/journals/environmental-modelling-and-software/1364-8152, accessed 2026-12-14). A short SoftwareX announcement cannot carry the verification, spatial trade-offs and controlled scaling that support this contribution.

## Consequences

- Use an introduction, conceptual/model formulation, computational architecture, experimental methods, results, discussion and conclusions. Code/data availability and disclosures remain essential. Retire SoftwareX-specific page/word limits and metadata format as active requirements; keep version and license information.
- E0–E6 in notes/ems-simulation-plan.md replace the short-note evidentiary standard. Prior work remains historical/pilot evidence. Do not assert planned findings.
- Use existing review branch and P4.3 rather than reopen merged phases; P5 cannot start until the new evidence gates and author review pass.
- Manuscript repository stays separate from WS4 and FEMIC; preserve their workflows and public-data boundaries. No release, merge, settings change or journal submission authorized.
- The EMS author guide URL https://www.sciencedirect.com/journal/environmental-modelling-and-software/publish/guide-for-authors was inaccessible in the browser lookup. Exact format, data policy, APC, OA and institutional agreement must be rechecked before submission. No inherited SoftwareX cost or deadline assumptions.
