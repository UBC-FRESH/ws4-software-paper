# Comparison with published SoftwareX papers

Status: P4 review finding
Date: 2026-12-14
Related: `notes/reference/instance-inventory.md`, `notes/manuscript-rebuild-plan.md`

The draft was compared against published SoftwareX papers that are well cited, and against one
current submission in the publisher's own organisation. The comparison is unflattering, and it is
recorded here in full.

## What was downloaded

| Paper | Year | Citations | How it was obtained |
| --- | --- | --- | --- |
| MOOSE: Enabling massively parallel multiphysics simulation | 2020 | 909 | arXiv preprint of the published article, `arxiv.org/pdf/1911.04488` |
| ADIOS 2: The Adaptable Input Output System | 2020 | 322 | eScholarship copy, `escholarship.org/content/qt4zn3r3d6/qt4zn3r3d6.pdf` |
| TSFEL: Time Series Feature Extraction Library | 2020 | 536 | Repository copy from RUN Universidade Nova de Lisboa, through its DSpace API |
| PFA: Potential forest area | 2025 | submitted | The manuscript source in the publisher's `ElsevierSoftwareX` organisation, `SOFTX-D-26-00954/paper/paper.md` |

Citation counts were read from the OpenAlex API on 2026-12-14. The publisher's own site blocks
automated downloads, so repository copies were used.

## The measured difference

| Measure | MOOSE | ADIOS 2 | TSFEL | Our draft |
| --- | --- | --- | --- | --- |
| Words | 3,896 | 5,037 | 4,076 | 2,240 |
| References | 30 | 34 | 13 | **2** |
| Self-citations | 7 (23 percent) | 6 (18 percent) | 3 (23 percent) | **2 (100 percent)** |
| Figures | 2 | 6 | 4 | 2 |
| Tables | 1 | 2 | 0 | 3 |
| Example | A coupled engineering and micro-structure problem, with a numbered solve protocol and a results figure | Parallel I/O on real hardware | Feature extraction on real datasets | **Two fragments on two blocks** |
| Optimiser or performance evidence | Yes | Yes | Yes | **None** |

## What the good papers do that ours does not

### 1. The example shows the software doing its job

MOOSE's example is a coupled thermo-mechanical problem with feedback from a micro-structure
calculation. The section gives the physics, a five-step protocol a reader can follow, and a figure
of the results after 58 seconds of simulation. It shows the software solving the class of problem it
exists for.

Our example is two fragments totalling five hectares, with an expected value that the release
already documents. It proves that the simulator adds up areas and curves. It says nothing about
scale, about spatial constraints, about roads, or about the optimiser, which are the reasons the
software exists. The paper's central claim is never exercised.

This is fixable from material already in this workspace: 34 real instances, one of which simulates a
century of harvest on 70,103 fragments in 3.4 seconds and lands within 0.4 percent of its annual
target. See `notes/reference/instance-inventory.md`.

### 2. The references are the field, not the authors

The benchmark papers cite 13 to 34 works, and about a fifth of them are their own. The rest are
methods, comparators, data sources, and dependencies. Our draft cites two works, both written by the
same author as the paper. A reader cannot tell from our reference list where WS4 sits, what it
builds on, what it competes with, or what data it consumes.

### 3. The claims are quantitative and comparative

The benchmark papers state problem sizes, hardware, timings, and comparisons against alternatives.
Our draft states that the software exists and describes its design. The Impact section reports our
own download counts, while MOOSE's Impact section opens with a cited statistic about how much time
scientists spend writing code, and frames the software against that.

### 4. The writing argues a contribution

Our draft describes the paper. The abstract says "The paper describes the design, demonstrates it,
and reports its use", which is a sentence about the paper rather than about the software. The
benchmark papers open with what the software does and why it matters, and every section carries
evidence.

### 5. The length is a symptom

Our draft is 2,240 words against 3,900 to 5,000. The missing words are exactly the two things above:
results from real problems, and the field context that makes the results mean something.

## What the current submission shows

The PFA manuscript, a forestry software paper submitted to the same journal, is 904 words with five
references and the same five headings. It is a reminder that the template does not make a paper
good. The difference between a thin SoftwareX paper and a good one is the evidence, not the
structure.

## The finding

The draft is a competent description of a design with a toy demonstration. It is not yet a paper
that a reader outside the lab would cite. The gap is not in the structure, which follows the
template. It is in the example, the references, the claims, and the prose.
