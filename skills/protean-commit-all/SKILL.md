---
name: protean-commit-all
description: "Plan or execute one or more coherent local commits for all authorized changes. Protect other work, order dependencies, and reconcile each result before continuing."
metadata:
  type: orchestrator
---

# Organize a bounded batch of local commits

## Inputs

Use the requested outcome, repository and worktree, included changes, exclusions, and any prior baseline, task IDs, approvals, or required checks. A conversation is sufficient. "All" means all authorized changes, not everything in the working directory.

Resolve timing, grouping, approval, verification, and staged-content policy independently. Defaults after authorization: `final`, `logical`, `auto`, `auto`, and `preserve`. Ask if constraints conflict.

## Scope

Run only on explicit request or as a named step in an authorized parent flow. Planning is read-only. An explicit request to execute this predefined local batch authorizes only the necessary `protean-stage` and `protean-commit` steps under this repository's `skills/` within the stated scope. Present custom or ambiguous routes and obtain approval unless already approved.

Never infer writes from code ownership, a saved plan, task completion, or verification. No implicit branch operations, remotes, push, PR, history changes, hook bypass, installs, config edits, Skill management, or product fixes.

Remain under one coordinator. Workers return their changes without Git writes. Do not start workers, invoke an enclosing flow, or race another index or ref writer. An isolated worktree does not grant permission to integrate or commit.

## Workflow

### Identify the candidate

1. Pin worktree, branch, HEAD or agreed initial state, index, working changes, untracked files, and active writers. Compare with the pre-work baseline, relevant task returns, and current exclusions.
2. Attribute changes per path or hunk. Preserve pre-existing selections unless explicitly included. Inspect sensitive content, generated artifacts, mode changes, hooks, conflicts, and unfinished operations. Stop if ownership or safe isolation is unclear.
3. Use native Git observations or, after reading the [snapshot contract](references/snapshot-contract.md), pipe a UTF-8 JSON request to its stdin-only helper (no CLI flags) for deterministic state checks. A tool cannot infer ownership, grant authority, or prove behavior.

### Plan and approve

4. Follow [grouping rules](references/grouping.md). Assign each selected change once. Keep necessary tests and contracts with their behavior. Order groups by real dependencies. Explain any unavoidable coupling or unsafe intermediate state.
5. Apply [timing and gates](references/scheduling.md). Use the caller's eligible task, wave, checkpoint, or final boundary. Never schedule future work or register a background action.
6. Present objectives, path or hunk selections, dependencies, proposed messages, exclusions, and validation limits as needed. Return here for `plan-only` or `manual`. Resolve actual approval before any write.
7. Check required evidence for each candidate. Never attribute tests of the combined workspace to an isolated commit. Return missing required checks to the owner rather than starting a QA workflow.

### Execute serially

8. At each approved boundary confirm authority, exclusive ownership, remaining budget, expected parent, current index, protected work, and gates. Pause on drift. Do not clear unrelated staged content to make a group fit.
9. If needed, pass the exact selection and exclusions to `protean-stage`. Collect the resulting index and residual state. Skip staging only when the entire index already matches the approved group.
10. Inspect the actual cached content including hunks and modes. Require the complete candidate to match this group. Reconfirm any material change. If protected staged content prevents an exact whole-index commit, stop before committing.
11. Pass the approved candidate, message constraints, and verification requirements to `protean-commit` for exactly one staged-only local commit. Do not substitute a working-path commit.
12. Reconcile the actual ID, parent, branch, tree, message, index, and remaining work. Check the child receipt against Git, not its success label. Stop on any unexpected effect.
13. Advance the expected parent only after a verified result. Recompute remaining selections against the new baseline without broadening scope. Do not repeat satisfied groups.

### Stop or resume

14. On a failure, timeout, or interruption follow [recovery](references/recovery.md). Preserve successful commits. No blind retry, automatic rollback, or recursive bookkeeping commit.
15. Charge child visits and retries to the shared budget (default 50 stage visits). Stop at an approval gate, exhaustion, or two attempts without progress. Retry only a reconciled, authorized unmet step.
16. Finish when every due group is accounted for and protected work is preserved. A clean working tree is not required. Distinguish a checkpoint result from completion of the entire run.

## Outputs

Lead in simple Chinese with planned, committed, blocked, and remaining groups. Give short IDs, messages, exclusions, actual checks, and unresolved effects. Return full commit IDs and group evidence to the owner.

Keep plans and receipts inline by default. Git history is authoritative. Only an authorized owner may record progress or verification; never add those records back into this batch automatically.

## Supporting Files

- For larger batches, adapt the [commit plan](assets/commit-plan.md) and [result](assets/commit-result.md).
- For tool regression checks in disposable repositories, use the [Python tests](tests/test_git_snapshot.py) or [Node tests](tests/test_git_snapshot.mjs) with the [shared fixtures](tests/cases.json).
- For shared authority and handoffs, see [Git conventions](../_shared/references/git.md) if available.
