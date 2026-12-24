# WS4 research article

Target journal: Environmental Modelling & Software. The manuscript is `paper.tex`; references are in `references.bib`. Compile from this directory with the Elsevier `elsarticle` class, BibTeX and `elsarticle-harv` bibliography style. `python make_scientific_figures.py` regenerates the model schematic and archived preliminary-result figures; the latter are no longer included in the article.

The December 24 manuscript states the maintainer-confirmed managed-part treatment rule and reports the initial operability audit and conventional volume checks using the unchanged datasets. Historical partial-block stochastic results have been removed from the article; they remain archived in the repository. The replacement portfolios and stochastic evaluation have not yet run. The current conventional audit does not establish spatial feasibility. See UBC-FRESH/ws4#1498, PR #1499 and `../notes/handoff-block-eligibility.md` for the remaining correctness checks and bounded experimental work.

Data remain in the versioned FEMIC DataLad repositories. See `../notes/reference/scientific-rebuild-evidence.md` and `../notes/reference/block-eligibility-corrected-evidence.md`. No calibration, full-TSA inference, independent install, funding confirmation or author approval is claimed. Do not submit until corrected results, maps and author review are complete.
