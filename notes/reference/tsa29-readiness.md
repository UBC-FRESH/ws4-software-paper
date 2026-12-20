# TSA29 readiness

Date: 2026-12-17
Task: P4.3 (#36), parent #5, branch `feature/p4-internal-review`
Protocol: `experiments/configs/e9d_corrected_protocol.yaml`
Gate evidence: `notes/reference/e9d-treatment-eligibility-gate.md`

## Status

**The inputs are retrieved and verified, the instance is qualified, the confirmation protocol is
frozen, and the protocol has been executed (T2, #45).** The results are in
`notes/reference/tsa29-confirmation-evidence.md`: 15 of 16 candidates admissible, the two
rankings select the same schedule, and the confirmation does not demonstrate a harvested-volume
difference between the top two. No further TSA29 work is planned.

## Retrieval, through the local FEMIC DataLad hierarchy

The instance lives at `external/femic-tsa29-instance` in the local FEMIC clone. `datalad status`
reports a clean working tree; the annex holds 217 local keys and 9.56 GB.

| File | Size | Verification |
| --- | --- | --- |
| `output/patchworks_tsa29_validated/fragments/fragments.shp` | 583,443,688 bytes | MD5 `c2feb018b3823dbc03f55cd9bea7920f`, equal to its annex key `MD5E-s583443688--c2feb018b3823dbc03f55cd9bea7920f.shp` |
| `output/patchworks_tsa29_validated/fragments/fragments.dbf` | 186,078,099 bytes | MD5 `41ae99a8e48903463785420aeffa29cd`, equal to its annex key |
| `models/tsa29_patchworks_model/blocks/blocks.shp` | 583,443,688 bytes | MD5 `bba4a63735148f736d64c5ea53118c53`, equal to its annex key |

The fragments are real geometry in the working tree, not pointers; the pointers seen on GitHub are
the thin-repo representation of the same annex content. `datalad get
output/patchworks_tsa29_validated/fragments` was run and returned 0 with the content already
present and `datalad status` clean; there was no retrieval error to investigate.

## The compiled dataset is reused, not rebuilt

The existing validated build carries its own provenance record: its manifest lists
`forestmodel.xml` with SHA-256 `d70d69124864b2abf35c492d05c821e46b6b75ddf3a7c7dc76af869993d76d5a`,
which is the hash of the model the instance repository ships today, and
`fragments_tsa29_full.parquet` with SHA-256 `0a5a6a249d11b4d27d7aedb2e973e09a7b624ce92e7c006c6551a94397784085`.
No TIPSY rebuild was attempted, because the compiled output already matches the validated model.

## The checksum discrepancy, resolved against the revision history

`metadata/large_artifacts.sha256` records `b03a5568e91f9bbcbe4c555bac9200bedb2f9f0536e76e6964b28a89fb6923d1`
for the model XML. The history explains it:

| Revision | What the path held |
| --- | --- |
| `ccdb50e`, 2026-04-03, the manifest's last update | an annex pointer to `MD5E-s1632626--8bb793a91698ec97bba84e316295566b.xml`, a 1,632,626-byte model |
| `1ca285b`, 2026-05-11, "P69.2b rebuild TSA29 Patchworks package from row23 THLB" | the current inline 422,918-byte model, SHA-256 `d70d69124864b2abf35c492d05c821e46b6b75ddf3a7c7dc76af869993d76d5a` |

The model was rebuilt after the manifest was written, and the manifest was not updated. **The
manifest is stale, not the file.** The manifest was not changed here; that is the instance
maintainer's to update.

## Qualification

`experiments/scripts/qualify_instance.py` records both the full instance and the nested subset.

| Item | Full instance | Nested subset |
| --- | --- | --- |
| Fragments | 646,031 | 1,554 |
| Unique blocks | 421,945 | 1,000 |
| Total area (ha) | 3,785,992.1 | not recorded separately |
| Managed area (ha) | 1,218,310.5 | 4,355.6 |
| Managed area eligible now (ha) | 410,294.7 | 1,578.2 |
| Treatments | clear-cut only, 210 keys, one window each, ages 70 to 1,000, retention 0, no relative ages | same |
| Topology | 28,943 edges, all inside the dataset, covering 9,720 blocks, 2.3 percent of them | 2,862 induced edges, covering every block of the subset |

Two observations are recorded rather than resolved: the topology covers only 2.3 percent of the
full instance's blocks, which is why the protocol runs on a nested subset; and the managed area
computed from the tracks that offer a treatment, 1,218,310.5 ha, differs from the 1,660,053 ha the
instance inventory records, which needs the instance maintainer's definition.

## Precondition: the optimizer agrees with the strict full replay

`scripts/verify_chain_parity.py` on the nested subset, under all three policies:

| Metric | Cells | Largest difference |
| --- | --- | --- |
| Product accounts | 3 | 0.0 |
| Feature accounts | 1,254 | 0.0 |
| Treatment areas | 11 | 3.6e-06 ha |
| Final state | 1,554 fragments | 0 |

## Frozen protocol

`experiments/configs/tsa29_confirmation_protocol.yaml` freezes the software branch, the instance
and subset, the candidate-generation settings, the admissibility rule, the ranking objectives, and
the tapes: training 601 to 620 and confirmation 701 to 730, distinct from every TSA23 set.

## What was run (T2)

| Step | Result | Artefact |
| --- | --- | --- |
| Candidate generation on the nested subset | 16 candidates, 15 admissible; `L120-open-s7` misses its band and is reported as inadmissible | `experiments/portfolio_tsa29/portfolio.csv`, `paper/results/tsa29_admissibility.csv` |
| Training ensemble, tapes 601 to 620 | 300 runs; H0 and H1 both select `L120-spatial-s7` | `paper/results/tsa29_ranking.csv` |
| Confirmation, tapes 701 to 730 | harvested-volume difference 1,285.7 m3 (standard error 692.7), favouring the first on 12 of 30, so not demonstrated; biomass +1,256.2 t; attainment 60 percent against 23 percent for the second | `paper/results/tsa29_confirmation.csv` |

The disturbance scenario stays the engine's default fire regime, labelled a hypothetical stress
test; a calibrated TSA29 scenario is not claimed.

## What remains

Nothing on TSA29. The only open item of the programme is T6 (#49), the author's sign-off on the
revised manuscript.

## Immediate action (2026-12-17)

Use the existing FEMIC DataLad hierarchy in the remote development environment. Locate the TSA29 subdataset, inspect `datalad status`, `git annex info` and configured remotes, and run `datalad get` on the validated fragment shapefile components and any required model inputs. Reuse existing compiled outputs if their provenance matches. Do not rebuild TIPSY curves merely because GitHub stores annex pointers. Record actual retrieval commands and errors if any. Check the XML checksum against its revision history; coordinate with the instance maintainer before changing the manifest. Continue the existing confirmation protocol once the inputs are verified. This is an execution task, not a scientific limitation to include in the manuscript.
