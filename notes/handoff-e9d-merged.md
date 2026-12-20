# Handoff: merged WS4 stack and E9d manuscript reconciliation

Date: 2026-12-15
Task: P4.3 (#36), PR #38, branch `feature/p4-internal-review`.

## Landed

All five WS4 PRs (#1487, #1489, #1490, #1492 and #1494) were merged with their reviewed heads and green individual CI. Final main is `0274027af77a5af7682bf6a4e516ed330139b18c`.
Paper commit `df42213072543c2d6169ab2d431d982d43580456` updates the LaTeX and evidence against the final 60-run and 380-run decision records. Paper CI run 49659148412 passed. Do not merge paper PR #38; author review and confirmatory evidence are outstanding.

The H0 and H1 rules select the same L120-open-s42 schedule. Fourteen of sixteen ranks change.
The frozen fallback evaluates the H1 first and second candidates, not two different H0/H1 choices.
Paired held-out harvest difference: 9,412.644 m3, SE 850.269, 29/30 positive. No improvement in the selected H0/H1 decision is demonstrated.

## Reproducibility gate: complete this first in remote dev

The exact local WS4 execution revision `b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42` returned GitHub 422 at the editorial audit.
Preserve it; do not overwrite the execution pin with the merge revision. In the remote WS4 clone:

```bash
git fetch origin main
git show --no-patch --format='%H %T %s' b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42
git push origin b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42:refs/heads/e9d-hybrid-tested-20261215
git rev-parse 'b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42^{tree}' '0274027af77a5af7682bf6a4e516ed330139b18c^{tree}'
git diff --stat b590aec3fbf8b2b3f9a80d59cbb9ddbedfbcde42 0274027af77a5af7682bf6a4e516ed330139b18c
```

If tree hashes match, record both commits and their common tree in the lock/evidence and do not repeat the 440 runs solely because commit history differs. If trees differ, inspect the diff and rerun any affected experiment at the frozen merged revision (or retain the publicly accessible exact execution revision for the reported data). Do not force-push, tag or release without approval.

## Archive and checks

- Publish the per-candidate, per-tape training outcomes (320 records including harvested volume, relevant ecological outcomes, and run/tape/config identifiers), not only aggregate ranking and execution digests. Record configuration freeze provenance.
- Regenerate all current lane figures from `paper/results/milestone_trajectories.csv`; the final fuel-cache rerun updated S3 default-fire biomass and the older figure PDFs were not updated. Current manuscript uses the corrected tables instead.
- Correct the stale fragment-label sentence in the generated verification report and its generator (now 1,797 fragments, not cohort rows). Test metadata fragment count directly.
- Quantify treatment area applied outside the compiled age windows, skipped treatment area, and independent post-filter spatial-rule compliance in the portfolio. The portfolio manifest currently proves timber-band acceptance and uniqueness, not spatial feasibility.
- Strengthen CRN diagnostics where necessary beyond shared-fragment severity at seed 301.
- Check integrated WS4 CI 49658489832 and Docs 49658489968; the first Docs attempt failed at apt update (Microsoft package mirror HTTP 403 before Sphinx) and was retried. No change to CI gates is warranted on that evidence.

## Next scientific milestone

Materialize and qualify the TSA29 flagship input (public TSR crosswalk, target provenance, geometry/topology, treatment eligibility and independent account checks) before freezing a confirmatory portfolio and scenario policy. Use predeclared objective/decision rules, separate training/held-out sets, and a justified disturbance-regime design; do not tune to force ranking reversal. L1/L2 remain open, raster pathway is not supported by the TSA23 inputs, and adaptive reoptimization is optional. E0 and E9 are still open.

Evidence: `notes/reference/e9d-hybrid-evidence.md`, `notes/reference/e0-e9-milestone-evidence.md`, `experiments/instances.lock.yaml`, `paper/results/`. No new simulations by the editor.
