---
name: protean-commit-all
description: "Plan or execute one or more coherent local commits for all authorized changes. Protect other work, order dependencies, and reconcile each result before continuing."
metadata:
  type: orchestrator
---

# Goal

Organize authorized changes into independently understandable local commits. Stop at the requested plan or verified commit boundary, not at a clean worktree.

## Inputs

Use the requested outcome, repository and worktree, included changes, exclusions, and any prior baseline, task IDs, approvals, or required checks. A conversation is sufficient. "All" means all authorized changes, not everything in the working directory.

Resolve timing, grouping, approval, verification, and staged-content policy independently. Defaults after authorization: `final`, `logical`, `auto`, `auto`, and `preserve`. Ask if constraints conflict.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized parent flow. Planning is read-only. Apply [orchestration integrity](../_shared/references/orchestration.md): an explicit batch authorizes only necessary `protean-stage` and `protean-commit` steps within scope. Follow actual definitions or verify native execution. Present custom or ambiguous routes and obtain approval unless already approved.

Never infer writes from code ownership, a saved plan, task completion, or verification. No implicit branch operations, remotes, push, PR, history changes, hook bypass, installs, config edits, Skill management, or product fixes.

Remain under one coordinator. Workers return their changes without Git writes. Do not start workers, invoke an enclosing flow, or race another index or ref writer. An isolated worktree does not grant permission to integrate or commit.

## Workflow

Pin worktree, branch, HEAD or agreed initial state, index, local edits, untracked files and active writers. Attribute paths or hunks against the baseline, task returns and exclusions. Preserve existing selections unless explicitly included. Inspect sensitive content, generated artifacts, modes, hooks, conflicts and unfinished operations. Stop on uncertain ownership or isolation.

Use native observations or read the [snapshot contract](references/snapshot-contract.md) before supplying its helper a UTF-8 JSON request on stdin only, without flags. Snapshots prove neither ownership, permission, exclusivity nor behavior.

For one coherent change use one group. Otherwise apply [grouping rules](references/grouping.md): assign changes once, keep required tests and contracts together, order by real dependencies and flag unsafe intermediate states. Honor [timing and gates](references/scheduling.md) at the eligible task, wave, checkpoint or final boundary. Never schedule background work.

Present objectives, selections, dependencies, messages, exclusions and validation limits as needed. Stop for `plan-only` or `manual`. Reuse applicable approval. Return missing checks to the owner; combined workspace results do not prove an isolated commit.

For each due group, serially:

1. Confirm approval, exclusive control, budget, expected parent, index, protected work and required evidence. Pause on drift. Never clear unrelated staging.
2. Stop before writing if protected selections prevent an exact commit. Unless the whole index already matches, give `protean-stage` the exact selection and exclusions. Reconcile its index and residual state.
3. Inspect the entire cached diff including hunks and modes. Require an exact match; reconfirm material changes. Give `protean-commit` the approved candidate, message constraints and verification requirements for one staged-only commit, never a working-path commit.
4. Verify against Git before advancing the parent. Recompute remaining selections without widening scope or repeating satisfied groups.

Charge children and retries to one budget (default 50 stage visits). Stop at a gate, exhaustion or two attempts without progress. On failure, timeout or interruption follow [recovery](references/recovery.md). Keep successful commits; retry only reconciled, authorized unmet steps. No automatic rollback or recursive bookkeeping commits.

# Verification

Compare each receipt with actual ID, parents, branch, tree, message, index and remaining work. Stop on unexpected effects. Account for every due group and verify protected work survived. A completed checkpoint need not finish the batch.

## Outputs

In simple Chinese summarize planned, committed, blocked and remaining groups once. Include short IDs, messages, exclusions, actual checks and unresolved effects. Link each step and method to the selection, snapshot and actual result. Return full IDs and evidence per [Git conventions](../_shared/references/git.md). Keep receipts inline unless the owner has recording authority. Never automatically commit records.

For larger batches adapt the [plan](assets/commit-plan.md) and [result](assets/commit-result.md). Separate helper regression tests use disposable repositories and [Python](tests/test_git_snapshot.py) or [Node](tests/test_git_snapshot.mjs) with [shared fixtures](tests/cases.json).
