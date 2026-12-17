# TSA29 readiness

Date: 2026-12-17
Task: P4.3 (#36), parent #5, branch `feature/p4-internal-review`
Protocol: `experiments/configs/e9d_corrected_protocol.yaml`
Gate evidence: `notes/reference/e9d-treatment-eligibility-gate.md`

## Status

**TSA29 confirmation has not started.** The instance is a DataLad-managed dataset. Git-annex pointers are normal; their presence does not establish that data are unavailable. The required files have not yet been shown to be retrieved and verified in this environment. One recorded checksum differs from the current XML. No TSA29 run, schedule,
or tape is claimed anywhere in this project.

## Instance

| Item | Value |
| --- | --- |
| Repository | `UBC-FRESH/femic-tsa29-instance`, public, default branch `main` |
| Release | `v1.0.0-alpha1`, published 2026-06-07, no release assets |
| Provenance, from its README | FEMIC source repo `https://github.com/UBC-FRESH/femic`; published snapshot source commit `b072025`; snapshot date 2026-04-03 |
| TSR material | `config/tsr/` carries the source-layer recipe, the net-down recipe and audit, the reconstructed audit, and the locked THLB chain ledger |
| Model | `output/patchworks_tsa29_validated/forestmodel.xml`, 422,918 bytes, a Patchworks `ForestModel` export with `horizon="300"` |
| Inputs present in git | `data/03_input-tsa29.csv`, `data/04_output-tsa29.csv`, `data/tipsy_curves_tsa29.csv`, `data/vdyp_lyr-tsa29.feather`, `data/vdyp_ply-tsa29.feather`, `data/model_input_bundle/` |

## What blocks qualification

1. **The fragment and block geometry is externalized.** `output/patchworks_tsa29_validated/fragments/fragments.{shp,dbf,shx}` and `data/shp/tsa29.shp/stands.*` are git-annex pointers of 65 to 69 bytes. The fragments README says to retrieve the validated bundle "through the shared FEMIC data access workflow" and records a reference hash in `metadata/large_artifacts.sha256`. No attempted DataLad retrieval or actual retrieval error is documented here; investigate the existing local FEMIC datasets and configured annex remotes before declaring a blocker.
2. **The supported rebuild path needs a Windows executable.** The README's active rebuild path is `data/03_input-tsa29.csv` through unattended BTC (`TIPSYbtc.exe /TSR`) to `data/04_output-tsa29.csv`. No compiled runtime bundle is published, unlike the TSA23 release the E9 experiments used.
3. **A provenance record does not match its file.** `metadata/large_artifacts.sha256` records `b03a5568e91f9bbcbe4c555bac9200bedb2f9f0536e76e6964b28a89fb6923d1` for `output/patchworks_tsa29_validated/forestmodel.xml`. The committed file hashes to `d70d69124864b2abf35c492d05c821e46b6b75ddf3a7c7dc76af869993d76d5a`. The manifest was last updated in `ccdb50e` on 2026-04-03; the XML was last changed in `1ca285b` on 2026-05-11. Either the manifest is stale or the file changed after it was written; the instance owner has to say which.

## Preconditions for confirmation

| Precondition | State |
| --- | --- |
| Optimizer prediction agrees with an independent strict full replay | **Verified on TSA23**: product accounts 0.0 over 453 cells, feature accounts 0.0 over 2,449 cells, treatment areas 5.1e-06 ha, final state 0 over 1,797 fragments, for an archived schedule and for the corrected optimizer's own output (`scripts/verify_chain_parity.py` in WS4) |
| Instance qualified: public provenance, compiled dataset, accounts and geometry checked | **Not met**: retrieval and compilation not yet verified; one hash mismatch |
| Justified, documented disturbance scenario | **Not started**: the TSA23 scenario is the engine's default and is labelled a hypothetical stress test; a TSA29 scenario would need its own justification |
| Software revision, candidate-generation protocol, ranking rules and confirmation seeds frozen | Protocol frozen in `experiments/configs/e9d_corrected_protocol.yaml`; the TSA29 revision and confirmation seeds are frozen when the instance is qualified, and must be distinct from the TSA23 sets 301-320, 401-430 and 501-530 |

## What to do when the data becomes available

1. Retrieve the fragment and block geometry through the documented data access workflow and verify it against `metadata/large_artifacts.sha256`, after the instance owner resolves the hash mismatch on the model XML.
2. Compile the dataset, and record fragments, unique blocks, edges, treatments, eligible options, periods, managed area and enabled accounts.
3. Check the area denominators, the topology and the time windows independently.
4. Re-run `scripts/verify_chain_parity.py` on the compiled instance under the strict policy; confirmation starts only when the residuals are zero.
5. Freeze the revision, the protocol, the ranking rules and the confirmation seeds, then run the candidate generation and the confirmation.


## Immediate action (2026-12-17)

Use the existing FEMIC DataLad hierarchy in the remote development environment. Locate the TSA29 subdataset, inspect `datalad status`, `git annex info` and configured remotes, and run `datalad get` on the validated fragment shapefile components and any required model inputs. Reuse existing compiled outputs if their provenance matches. Do not rebuild TIPSY curves merely because GitHub stores annex pointers. Record actual retrieval commands and errors if any. Check the XML checksum against its revision history; coordinate with the instance maintainer before changing the manifest. Continue the existing confirmation protocol once the inputs are verified. This is an execution task, not a scientific limitation to include in the manuscript.
