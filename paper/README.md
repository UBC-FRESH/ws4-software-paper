# Manuscript draft

Status: first draft, 2026-12-14
File: `paper.tex`
Venue: SoftwareX, Original Software Publication

This is the working draft of the paper. It is written against the release named in
`notes/reference/claim-basis.md`, and every factual statement in it traces to a record in
`notes/reference/`.

## State

- The manuscript was rebuilt against published SoftwareX papers. The comparison is
  `notes/review/benchmark-comparison.md` and the plan is `notes/manuscript-rebuild-plan.md`.
- The five mandatory sections are present: Motivation and significance, Software description,
  Results, Impact, and Conclusions. The illustrative example is now a results section on real
  forest estates.
- The main text is about 3,300 words against the 4,000-word limit, with an abstract of exactly 100
  words, five figures against the limit of six, and two tables.
- The reference list holds 25 works, every one cited, with 2 self-citations (8 percent).
- The CRediT statement, the competing-interest declaration, the data availability statement, and the
  generative AI declaration are present.
- One item remains marked in the source: the funders in the acknowledgements.

## Compilation

The manuscript compiles with the publisher's document class. `elsarticle.cls` is not installed in
this environment, so it was generated from the CTAN package with `latex elsarticle.ins` and used
through `TEXINPUTS`. Two passes produce a fifteen-page PDF: the front matter and the metadata table,
the main text with five figures and two tables, and the declarations and references.

The publisher's own template is applied at submission, in P5.1, because the submission template may
differ from the class used here.

## Figures and data

Every figure is drawn by `paper/make_figures.py` from a CSV file in `paper/`:

| Figure | Data |
| --- | --- |
| `fig_architecture.pdf` | drawn in the script |
| `fig_instances.pdf` | `instance_results.csv` |
| `fig_flow.pdf` | `flow_series.csv` |
| `fig_search.pdf` | `search_results.csv` |
| `fig_scaling.pdf` | `instance_results.csv` |

`instance_results.csv` and `flow_series.csv` are written by `paper/sweep_instances.py`.
`species_mix.csv` and `search_results.csv` are written from the run directories the sweep and the
search produced.

## Claim to evidence

| Claim in the draft | Record |
| --- | --- |
| The command line exposes fourteen commands | `notes/reference/verification-run.md` |
| A dataset compiles to a manifest and Parquet tables, and validates | The same record |
| Eight instances, their compiled fragments, source polygons, dataset area, managed area, even-flow results, and run times | `paper/instance_results.csv`, `paper/flow_series.csv`, and `notes/reference/instance-inventory.md` |
| A compiled dataset can hold more fragments than its source inventory | The same records; the source counts are read from each instance's own fragment file |
| TSA02's harvest by species group, 62.0 million m$^3$ over the century | `paper/species_mix.csv` |
| TSA27's search: 20,000 iterations, 10.3 s, penalty 3.27 down to 1.52 million m$^3$, worst decade 5.39 down to 3.89, blocks 1,449 up to 2,074 | `paper/search_results.csv` and `notes/reference/instance-inventory.md` |
| The from-scratch search reaches 91 blocks in 200 iterations | `notes/reference/instance-inventory.md` |
| The exact lane returns a proven optimum of 21,374,583 on a 1,012-block subproblem, and simulated annealing reaches 21,374,450 on the same dataset | The exact-lane record in `notes/reference/instance-inventory.md`, and `paper/subset_dataset.py` |
| The exact lane does not finish on the full instance within fifteen minutes | The same record |
| The workflow is seed, then search | The optimiser documentation; the runs reported here warm-start from the instance schedules |
| The spatial rules are priced in the objective over a block topology | `notes/reference/instance-inventory.md`, `paper/build_topology.py`, and the optimiser documentation |
| The TSA27 topology has 8,144 blocks and 5,355 touching edges | The build script and the instance geometry |
| The spatial run cuts violations from 109 to 54, removes every green-up violation, and reduces violating area by 26 percent | The spatial run record in `notes/reference/instance-inventory.md` |
| The topology-aware operators ship at weight zero | The optimiser documentation and `ws4 optimize --help` |
| WS3's spatial representation is a post-hoc allocation, and the WS3 paper names the WS4 prototype | The WS3 paper, DOI `10.1016/j.ecoinf.2026.103688`, read in its preprint |
| The review's 23 studies, their site-specificity, and the absence of independent validation | The review, DOI `10.1080/14942119.2026.2662184`, read in its preprint |
| The 2024 review's method mix, its three drawbacks of exact techniques, its heuristic challenges, and its silence on software | `notes/reference/baskent2024-positioning.md`, read from the publisher PDF supplied by the maintainer |
| WS4's design answers re-stratification, resolution loss, and compilation burden | The same note, with the WS4 scope note |
| Seven public repositories depend on WS4, five of them model instances | `notes/reference/impact-evidence.md` |
| 25 downloads in the preceding month, one star, no forks | The same record |
| No published study uses WS4 | The search record in the same file |
| The release describes no optimality and no allowable-annual-cut guarantee | `notes/reference/claim-basis.md` |

## What the draft does not claim

- No performance number. The route-event cache speedup in the release notes was not re-measured, so
  it is dropped rather than cited.
- No published research result from the group's other manuscripts.
- No external adoption beyond the four numbers in the impact section.

## Open items in the draft

One item is marked `\todo{}` in the source: the funders and the grants in the acknowledgements. No
funding statement exists in the software repository, so there is nothing to carry forward.

## What the author has to confirm

- The corresponding-author email in the front matter.
- The CRediT roles in the contribution statement.
- The declaration that there are no competing interests.
- The statement that no commercial use and no spin-off company are known.
- The wording of the generative AI declaration.

## Review state

The Phase 4 review records are `notes/review/template-check.md`, `notes/review/internal-review.md`,
`notes/review/fresh-eyes.md`, `notes/review/benchmark-comparison.md`, and
`notes/review/review-log.md`. The human fresh-eyes test and the author's own review are outstanding.


## Scientific redevelopment (P4.3)

The revised draft is a review-stage manuscript, retaining the SoftwareX format pending a venue decision. See `notes/review/scientific-redevelopment.md` for the proposed full methods paper, experiment backlog, claim sources and verification status. The earlier counts and compilation report above describe the preceding draft, not this revision. The redundant `fig_flow.pdf` is no longer included. No new benchmarks have been run.
