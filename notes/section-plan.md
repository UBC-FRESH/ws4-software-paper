# Section plan and claim list

Status: draft, for maintainer review
Date: 2026-12-14
Related: `notes/paper-plan.md`, `notes/reference/softwarex-requirements.md`,
`notes/adr/0004-softwarex-venue.md`, `ROADMAP.md` (P1.2, P3)

This note is the P1.2 deliverable. It fixes what each of the five mandatory sections has to contain,
where the content comes from, and what evidence it depends on, so that P3 writes to a structure
rather than discovering one.

The requirements are in `notes/reference/softwarex-requirements.md`. The template requires the five
sections below, and states that the paper is returned or rejected if they are missing.

## 1. Section map

| Section | What the template asks for | Our source | Evidence it depends on | Task | Budget |
| --- | --- | --- | --- | --- | --- |
| Motivation and significance | The scientific background and why the software was built; the exact problems it solves; how it contributes to discovery, with a cited paper that uses it; the experimental setting; the related work | The WS4 problem statement and architecture notes in `UBC-FRESH/ws4`; the statement of need in section 2 below | A citable publication or artifact that uses WS4, from the P2.2 evidence set | P3.1 | 900 words |
| Software description | The architecture with a pictorial overview; the major functionalities; optional sample code snippets | The WS4 architecture decision records and documentation | A diagram that matches the released architecture, checked against the named release in P2.5 | P3.2 | 1000 words |
| Illustrative examples | At least one example that demonstrates the major functions | The clean-environment run that P2.4 records | The recorded command, output, and figures for that run | P3.3 | 600 words |
| Impact | The new research questions the software enables; how it improves existing ones; how it changes daily practice; how widespread its use is inside and outside the user group; any commercial use | The P2.2 evidence set | Citable artifacts, with a DOI, a URL, or a repository reference for each | P3.4 | 1100 words |
| Conclusions | A mandatory summary of the software, based on the sections above | The sections above | None of its own | P3.5 | 250 words |

The budget is a proposal that totals 3,850 words of main text against the 4,000-word limit. The
abstract, the keywords, the metadata table, the acknowledgements, and the references sit outside that
count, and the template asks for an abstract of about 100 words.

Around the five sections the template also requires:

- the mandatory code metadata table, which P3.6 fills from the named release in P2.5;
- CRediT author contribution roles, which P1.3 records;
- the declaration of generative AI use, which the publisher requires before the references and which
  P3 writes from the running record of agent assistance in `notes/`.

## 2. Statement of need

This is the draft for the opening of the motivation and significance section. It is written to be
short, because the section has a 900-word budget and the template asks for the exact problem, not a
history of the field.

> Forest planning decisions are spatial. Which stands to harvest, in what order, and how the
> resulting openings relate to one another, to water, to viewsheds, and to the road network all
> depend on where things are. Most estate models answer the "how much" question well and treat the
> "where" question as a post-processing step: solve an aspatial problem, then scatter the result
> across a map.
>
> WS4 is a forest estate model that makes space part of the problem. Fragments are the decision
> units, blocks aggregate them at runtime, and adjacency, patch structure, and road access are
> enforced inside simulation and optimization rather than allocated afterwards. The model is
> CLI-first and built for multi-core Linux hosts, so it can run large landscapes, many scenarios,
> and long horizons without a desktop environment.
>
> It is for analysts who build a model from a landscape inventory and a management recipe, planners
> who set objectives and need a defensible schedule, researchers who extend the model with new
> treatments, growth behaviour, spatial constraints, or solvers, and agents that operate the CLI and
> report results with evidence.

The source is the WS4 scope note in the software repository. P3.1 turns this into the section, adds
the experimental setting, and adds the citation to a publication that uses WS4.

## 3. Related-work triage

Each candidate has a decision. Nothing here is a citation yet; a comparator is cited only after P2
verifies it.

| Candidate | Decision | Reason |
| --- | --- | --- |
| WS3, the lab's aspatial estate model | Include | The paper's claim is defined against the aspatial-then-allocate workflow, and WS3 is the lab's own reference for it |
| The lab's 2026 systematic review of forest harvesting operational planning tools | Include as the map of the field | It is the natural anchor for a reader who wants the landscape; cite it, and do not restate its results |
| Woodstock and Patchworks, established commercial practice in British Columbia | Include, after verification | A reader in the field will ask how WS4 relates to them. Verify the description from the review paper and from vendor documentation before citing |
| Open-source spatial harvest-scheduling tools in the literature | Include only those a reader can install | Seen in a search on 2026-12-14, including a 2024 multi-objective harvest-scheduling package and a 2015 GIS harvest-scheduling tool. P2 checks which are software packages and what they claim |
| SoftwareX papers on land use, deforestation, and river wood | Exclude as related work | They are precedent for the venue, not comparators for the model |
| Machine-learning and general planning literature | Exclude | The comparison the paper makes is architectural, against estate models, not against solvers in general |

## 4. Claims the paper will not make

- No results from the lab's other WS4 manuscripts. The impact section cites publications that use the
  software; it does not restate their findings.
- No performance number that P2.4 has not re-measured, with hardware, versions, and the exact
  command.
- No adoption claim without a citable artifact: a public instance, a published paper, a preprint, or
  a public portal.
- No optimality or allowable-cut guarantee. WS4's own release notes state that it makes no
  optimality and no allowable-annual-cut guarantee.
- No hydrology claim beyond screening. WS4's release notes describe the hydrology response work as
  screening-only, with no hydrologist review and no operational flood claim.
- No claim that the optional web surface is the reviewed core. The paper reviews the command-line
  interface and the library, and mentions the web surface as optional.
- No claim of universal superiority over other estate models. The claim is that spatial structure is
  part of the model rather than a post-processing step.

## 5. What this note does not decide

- The author list and the CRediT roles. That is P1.3.
- The calendar dates. That is P1.5.
- Which evidence is strong enough to appear in the impact section. That is P2.2.
