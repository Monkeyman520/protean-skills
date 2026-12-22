---
name: protean-stage
description: "Inspect, plan, or stage an authorized set of files or hunks while preserving unrelated staged and unstaged choices. Never create a commit."
metadata:
  type: atomic
---

# Goal

Leave the index holding exactly the authorized selection, with every unrelated staged and unstaged choice intact. Preserving others' work beats completing the selection.

## Inputs

Identify the repository, worktree, target paths or behavior, exclusions, and any baseline or task evidence. Accept a change list, approved group, or plain request. Default to `auto`: `inspect` for current state, `plan` for proposed selection, `stage` only for a clear staging request.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke or manage other Skills. Never infer Git write authority.
Write only the permitted index entries. No working file edits, commits, branch operations, remote actions, history changes, or automatic unstaging. Workers return selections to the owner. Preserve pre-existing choices by default; `include` requires explicit scope.

Use existing Git tools. If a method cannot preserve both staged and unstaged work, stop and explain. Do not substitute a broader operation.

## Workflow

Confirm the worktree, branch, HEAD or initial state and writer status. Stop on conflicts, unfinished operations, detached HEAD, unknown locks or missing authority. Inspect HEAD to index, index to worktree and relevant untracked content separately, including modes, deletions and both sides of renames. For `inspect`, stop here.

Establish [ownership](references/change-ownership.md) for each selected file or mixed hunk. Check ignored files, secrets, generated outputs, filters, submodules and exclusions. Resolve uncertainty. For `plan`, return exact selections, protected work and expected index without writing.

Before a write require exclusive ownership, recheck authority and baseline, and apply [index protection](references/index-protection.md). Skip already exact selections.

- Whole files: use literal names only, keeping both authorized rename halves together. Never use blanket, directory-wide or forced adds.
- Mixed files: use [partial staging](references/partial-staging.md) against the current index. Stop if hunks overlap, separation alters meaning or selection cannot be exact.

# Verification

Reread the complete staged delta and residual work. Compare entries before and after, including protected hunks and unrelated paths. Confirm working files and HEAD stayed unchanged. On interruption, unexpected effects or exhausted budget, stop and account for actual state. Never clear the index or retry blindly.

## Outputs

In simple Chinese report the inspected, proposed or verified selection once. Identify paths or hunks, index changes, protected or ambiguous content, exclusions and blockers. Redact sensitive details. Return the candidate identity per [Git conventions](../_shared/references/git.md). Staging does not authorize a commit.
