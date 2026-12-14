---
name: protean-stage
description: "Inspect, plan, or stage an authorized set of files or hunks while preserving unrelated staged and unstaged choices. Never create a commit."
metadata:
  type: atomic
---

# Stage exactly the selected changes

## Inputs

Identify the repository, worktree, target paths or behavior, exclusions, and any baseline or task evidence. Accept a change list, approved group, or plain request. Default to `auto`: `inspect` for current state, `plan` for proposed selection, `stage` only for a clear staging request.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke or manage other Skills. Never infer Git write authority.
Write only the permitted index entries. No working file edits, commits, branch operations, remote actions, history changes, or automatic unstaging. Workers return selections to the owner. Preserve pre-existing choices by default; `include` requires explicit scope.

Use existing Git tools. If a method cannot preserve both staged and unstaged work, stop and explain. Do not substitute a broader operation.

## Workflow

### Establish selection

1. Confirm the worktree, branch, HEAD or initial state, and exclusive writer. Stop on conflicts, unfinished operations, detached HEAD, unknown locks, or missing authority.
2. Inspect HEAD to index, index to working tree, and relevant untracked content separately. Include mode changes, both sides of renames, and deletions. In inspect mode report and stop.
3. Establish [change ownership](references/change-ownership.md) per file or hunk. Check ignored files, secrets, generated outputs, filters, submodules, and exclusions. Clarify uncertain boundaries.
4. Propose exact paths or hunks, protected changes, and expected index result. In plan mode stop here. A proposed selection is not approval.

### Change the index

5. Apply [index protection](references/index-protection.md). Check the current baseline and allowed effects again. If the target is already staged exactly, report no change.
6. For fully owned files, use literal named paths only. Never use blanket add, force, or directory-wide selection. Keep both authorized halves of a rename together.
7. For mixed files use [partial staging](references/partial-staging.md) against the current index. Stop if content overlaps, separation changes meaning, or exact selection is unavailable.
8. Re-read the complete staged delta and residual work. Compare the before and after entries, not merely the command status. Check that protected hunks, unrelated paths, working files, and HEAD were preserved.
9. On unexpected effects or interruption, stop without clearing the index. Report the actual state and missing proof. Do not retry blindly.

## Outputs

Lead in simple Chinese with what was inspected, proposed, or staged. Give selected paths or hunk descriptions, verified index changes, preserved or ambiguous content, and exclusions. Redact sensitive material.

Return the candidate identity and any remaining blocker to the caller. Stage success is not approval to commit the whole index.

## Supporting Files

- For shared authority and handoffs, see [Git conventions](../_shared/references/git.md) if available.
