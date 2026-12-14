# AGENTS.md

This file is the working contract for coding agents in the WS4 Software Paper project.

This project plans, writes, and submits the software paper that announces WS4, the spatially
explicit forest estate model from the UBC FRESH Lab. The paper's plan, evidence base, and working
manuscript live here; the software lives in the UBC-FRESH/ws4 repository.

Keep this file short. Each rule below either checks itself or points to the page that explains it.
The workflow rules come from the UBC-FRESH dev workflow, which this project was seeded from. Project-
specific rules go at the end, each with its reason.

## Session start

Before you change anything, read in this order:

1. This file.
2. `ROADMAP.md`: the active phase and its "Detailed Next Steps Notes".
3. The latest entries in `CHANGE_LOG.md`.
4. The notes your task names, in `notes/`.
5. The docs pages that govern your task, in `docs/`.

Cite the pages you relied on in your report.

## Working principles

- **Evidence over trust.** Cite command output, diffs, commit hashes, and URLs.
- **One bounded move at a time.** Stop and report after each one.
- **No oracle, no capability.** A new agent-facing capability needs a validator that can fail.
- **Workflow as scaffold.** Create the parent issue, the branch, and the roadmap entry before the work.
- **Structured handoff.** Issues, the roadmap, notes, and the changelog carry the state.
- **Preserve uncertainty.** Say what you did not verify, and why.
- **Scope discipline.** Stay inside the active phase and task.
- **Sanitized output.** Keep private data, credentials, raw transcripts, and machine-specific paths out of
  tracked files.

## The green dashboard rule

`python scripts/dashboard.py` runs every quality gate: lint, format, strict types, tests with a coverage
gate, the workflow validator, and the docs build with warnings as errors.

- Every commit leaves the dashboard green.
- Any change from green is investigated and fixed immediately. There are no exceptions.
- A failure you did not cause is still yours to fix, or to report with evidence before you continue.
- Do not weaken a gate to make it pass. A gate changes only with a changelog entry that explains why.
- Record the dashboard result in the changelog entry for each task that you close.

## Typing and docstrings

- Every function, method, and test has complete type annotations. `mypy --strict` must pass.
- Every public function has a numpy-style docstring. Its parameters and return value match its annotations.
- Do not use `Any`, `# type: ignore`, or `cast` without a comment that says why. A suppression names its error code.

## Testing policy

- Every function you write or change gets unit tests in the same change set. Tests must be able to
  fail, and each one asserts a specific behavior.
- Keep the layers: unit tests for each function, contract tests for public interfaces, integration
  tests that run the command-line tools, property tests for invariants, and the self-check.
- The coverage gate is 95 percent branch coverage of `scripts/`. Aim near 100 percent, with tests that
  assert something.

## Embedded agent capabilities

If this project ships complicated software, it may offer agents validated capabilities instead of
documentation alone. A capability is a prompt, a validator over real state, and a bounded retry
budget. No oracle, no capability. Each capability needs offline tests with a fake provider, and it
must say what its validator checks and what it does not.

## CI and merges

- CI runs every gate on every pull request, and on every push to `main`.
- No pull request merges while CI is red.
- A merge happens only as part of an approved phase close-out. Queue the pull request, write the report
  in `notes/reports/`, and wait for the maintainer's approval.

## Planning workflow

- One phase is one GitHub parent issue and one feature branch, `feature/p<n>-<slug>`.
- One task is one child issue, linked to the parent as a sub-issue.
- A subtask is a checklist item in the child issue body. Three levels at most.
- Keep `ROADMAP.md`, `CHANGE_LOG.md`, `notes/`, issue bodies, and PR descriptions in step.

## Approval gates

You may, within the active phase: create and commit to its branch, push that branch, open and update
its issues and pull requests, and run local checks.

After the maintainer approves a phase close-out, carry out what the report recommends: squash-merge the
pull request, delete its branch, close the parent issue, and launch the next phase. Name every settings
change, tag, release, or external account in the report, with its exact command, and wait for approval
of each one.

You must wait for an explicit approval before you: create a tag or a release; change repository
visibility, settings, or branch protection; create an external account, repository, or server; touch
private data or credentials; submit anything to a journal; or delete anything beyond the branch that an
approved report names.

## GitHub hygiene

- Audit read-only first: `gh issue list`, `gh issue view <n>`, `gh pr list`.
- Write bodies and comments to files, and post them with `--body-file`. Never build them from escaped strings.
- Read back every comment or edit with `gh issue view` before you report it as posted.
- Post a progress comment when a task or phase milestone completes, and a closeout comment before you close an issue.

## Formatting

- Put section labels on their own lines, such as `Phase identifier: P0`.
- Use real task-list syntax, one item per line.
- Wrap branch names, paths, commands, and commit hashes in backticks.
- Start commit messages with the task ID, for example `P0.1 add license`.

## Verification

Run the dashboard before you report a change as done:

```bash
python scripts/dashboard.py
```

Record the result in the changelog entry for the milestone.

## Public safety

- No private data, credentials, raw transcripts, unpublished documents, or machine-specific paths in
  tracked files.
- Use placeholders, repository-relative paths, or environment variables in examples.

## Project-specific rules

- **A claim without a record is cut, not softened.** Every sentence in the manuscript that asserts
  behaviour, performance, or adoption traces to a record in `notes/reference/`, with the command, the
  date, and the output. Reason: the venue's impact section is the one reviewers weight most, so an
  unverified adoption or performance claim is the most expensive kind of error.
- **This paper announces software; it does not report the lab's other results.** The venue's impact
  section asks for citable publications that use the software: cite them, and do not describe, quote,
  or summarise their results, and do not import their figures or text. Reason: those manuscripts are
  separate work, and this paper is an accompanying note to the software.
- **The manuscript is drafted here and submitted from here.** The venue requires the software to be on
  GitHub, because it forks the repository, and the paper's metadata table must point at the WS4
  repository and the named code version. See `notes/adr/0002-manuscript-location.md`. Reason: the paper
  and the software stay linked through the metadata table rather than through a second copy.
- **Work inside `UBC-FRESH/ws4` follows that repository's contract.** Read its `AGENTS.md` first, and
  open an issue there for anything this project needs changed in the software. Do not edit the software
  repository from a task in this project unless the task says so and the maintainer has approved it.
  Reason: the software has its own phases, gates, and release policy.
- **Keep an accurate record of agent assistance.** Record the tools and versions, where they were
  used, the nature of the assistance, and the human review of the output, as the work happens, in
  `notes/`. Whether the publisher requires a declaration of generative AI use is confirmed in P1.1.
  Reason: a declaration written from memory at the end is inaccurate, and the record is cheap to keep.
- **Paraphrase third-party material and cite it.** Do not copy text from the venue's documentation, from
  other software's documentation, or from other papers into tracked files. Reason: the repository must
  be clean to publish, and the paper must be original work.
- **Dates and venue rules expire.** `notes/reference/softwarex-requirements.md` and
  `notes/reference/venue-comparison.md` were read on 2026-12-12. Re-read the source before relying on
  them, and record the new date. Reason: venue policy changes, and a stale rule produces a wrong plan.
