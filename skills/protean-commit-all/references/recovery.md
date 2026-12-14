# Reconcile before retrying

Freeze new writes. Preserve all prior work. Identify the actual repository, worktree, branch, approved group, expected parent, candidate, message, and any live Git or hook processes. Read current history, index, working files, and remaining groups. A timeout does not prove the operation stopped.

| Observation | Response |
| --- | --- |
| No new commit and selection unchanged | Identify the rejection. Retry only after the cause is understood, the operation has ended, and authority and budget still apply. |
| No new commit but changed files or index | Inspect hook and concurrent effects. Preserve the changes. Rebuild the proposal and renew affected approval before staging. |
| Matching new commit with missing receipt | Reconcile the actual object, parent, tree, message, required checks, and protected work. Record it once if confirmed; do not recommit. |
| Unexpected commit, branch, or residual state | Report actual IDs and differences. Stop the batch. Do not amend, reset, revert, stash, or force an earlier state. |
| Unresolved lock, operation, or ownership | Return blocked or unverified as applicable. Never remove a lock or cancel another writer by assumption. |

A hook may alter files or the message even when the command appears successful. Do not bypass the hook, change configuration, or repair product code to force a pass. Reconfirm affected evidence after any adjustment.

Across sessions recheck permission, version, scope, receipts, gates, and remaining budget. Keep completed commits. Resume at the first proven unmet obligation, not the first missing log line. If local history has moved beyond a candidate, inspect the actual chain rather than treating the current tip as that candidate.
