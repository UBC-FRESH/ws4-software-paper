# Corrected E9d evidence: treatment semantics, two instances, one protocol

Date: 2026-12-17
Task: P4.3 T3 (#46), parent #5, branch `feature/p4-internal-review`
Plan: `notes/convergence-plan.md`
Protocols: `experiments/configs/e9d_corrected_protocol.yaml`, `experiments/configs/tsa29_confirmation_protocol.yaml`
Instance notes: `notes/reference/e9d-v3-ranking-evidence.md`, `notes/reference/tsa29-confirmation-evidence.md`

## 1. Software

| Item | Value |
| --- | --- |
| WS4 branch | `issue-1439-age-aware-treatments`, draft pull request #1495, not merged |
| WS4 head with green CI | `6d241388` |
| Revision the TSA23 and TSA29 runs were made at | recorded in `experiments/instances.lock.yaml` |
| Eligibility policy | `strict`; the `legacy` policy reproduces the archived permissive runs exactly, and the `block` policy exists and is unused |
| Tests | 2,741 pass; `ruff`, `mypy --strict` over 538 files, the notebook check and the repository dashboard are green |

## 2. What changed in the software

A compiled treatment is resolved against the age a fragment or cohort has before the event, in the
conventional simulator, its chain helpers, the native kernel, the optimizer's factorized and
Model II paths, and the process path. The chain helpers now agree with the replay on same-year
ordering, post-treatment ages and the partial-block product denominator. A whole-block policy is
available as a named option.

## 3. Verification residuals

`scripts/verify_chain_parity.py` compares the optimizer's per-block prediction and a block-isolated
walk with an independent full replay.

| Instance | Policy | Products | Features | Treatment areas | Final state |
| --- | --- | --- | --- | --- | --- |
| TSA23 subset, archived schedule | strict | 0.0 over 453 cells | 0.0 over 2,449 cells | 5.05e-06 ha | 0 over 1,797 fragments |
| TSA23 subset, corrected optimizer output | strict | 0.0 over 1,154 cells | 0.0 over 2,449 cells | 3.68e-06 ha | 0 over 1,797 fragments |
| TSA29 nested subset | strict | 0.0 | 0.0 over 1,254 cells | 3.55e-06 ha | 0 over 1,554 fragments |
| TSA29 nested subset | legacy | 0.0 | 0.0 | 3.55e-06 ha | 0 |
| TSA29 nested subset | block | 0.0 | 0.0 | 3.55e-06 ha | 0 |

The legacy policy reproduces the archived permissive runs exactly: 315 account cells across 10
process runs and every product and feature account of the 16 conventional replays, largest
difference 0.0.

## 4. Feasibility, by independent strict replay

| Instance | Candidates | Admissible | Refused |
| --- | --- | --- | --- |
| TSA23 | 16 | 16 | none |
| TSA29 nested subset | 16 | 15 | `L120-open-s7`, first decade above its band |

Every constrained candidate has zero opening and zero green-up violations on the blocks the replay
actually treated, on both instances. The predicted and realized spatial rules agree, with the
realized never worse than the predicted. Refused targets are reported, never retargeted.

## 5. Comparative rankings

### TSA23, 1,000-block subset

H0 and H1 select **different** schedules: H0 `L120-open-s7` (109,251 m3), H1 `L120-spatial-s42`
(49,930 m3 mean). All 16 candidates change rank. On 30 fresh tapes, 501 to 530, the ensemble
selection harvests 16,921.9 m3 more (standard error 1,002.0), on 30 of 30 tapes. The biomass
difference is inside its standard error and is reported as null; the burned-footprint difference
favours the deterministic selection slightly and is inside two standard errors.

### TSA29, nested 1,000-block subset

H0 and H1 select the **same** schedule, `L120-spatial-s7`, so the frozen rule compared the top two
H1 schedules on 30 fresh tapes, 701 to 730. The harvested-volume difference of 1,285.7 m3 has a
standard error of 692.7 and favours the first schedule on 12 of 30 tapes, so it is not a
demonstrated difference. The biomass difference of 1,256.2 t is about five standard errors. Target
attainment favours the second schedule, 60 percent of tapes against 23 percent.

**The two instances do not agree on whether the ensemble ranking changes the decision.** That is
the result, and it is reported as such.

## 6. Computational cost

| Stage | Runs | Summed wall clock | Mean per run |
| --- | --- | --- | --- |
| TSA23 training, original tapes | 320 | 14,591 s | 45.6 s |
| TSA23 fresh tapes | 60 | 2,196 s | 36.6 s |
| TSA29 training | 300 | 1,498 s | 5.0 s |
| TSA29 confirmation | 60 | 277 s | 4.6 s |

Candidate generation ran 16 optimizer searches per instance at a 20,000-iteration and five-minute
budget, four threads each. The summed wall clock is compute, not elapsed time, and the machine was
shared with other jobs.

## 7. Limitations

- Both instances are 1,000-block subsets. No result here is an estate-level claim.
- The disturbance regime is the engine's default fire regime, a hypothetical stress test. The
  public bundles ship no historical fire-size sample.
- The TSA29 topology covers 9,720 of 421,945 blocks, so the nested subset is drawn from that
  coverage. Expanding the topology to the whole instance is not required for the claims in scope
  and is not planned.
- The TSA29 managed area computed from the tracks that offer a treatment, 1,218,310.5 ha, differs
  from the 1,660,053 ha the instance inventory records; the definition needs the instance
  maintainer's answer.
- The large-artifact manifest of the TSA29 instance is stale: it records the hash of the model that
  was replaced in `1ca285b`. The manifest was not changed here.
- Retention is unread by both engines and every compiled value is 0.
- The deferred experiments of `notes/convergence-plan.md` are not reported: alternative partitions,
  paired spatial trade-offs, search-quality and scaling benchmarks, raster fire growth, the portal
  audit, lanes L1 and L2, and the additional instances.

## 8. Claim boundary

The manuscript may say:

- treatment semantics are age-aware and identical in optimization and simulation, verified against
  an independent strict full replay on both instances;
- on TSA23 the deterministic and ensemble rankings select different schedules, and the ensemble
  selection harvests about 16,900 m3 more on 30 of 30 fresh tapes;
- on TSA29 the two rankings select the same schedule, and the confirmation does not demonstrate a
  harvested-volume difference between the top two;
- refused targets are reported, not retargeted.

The manuscript may not say that the ensemble ranking improves the decision in general, that the
scenario is calibrated, that the conventional band is attainable on the process path, or that any
result covers a whole estate.
