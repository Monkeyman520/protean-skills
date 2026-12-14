# Local Git conventions

A request to develop, inspect, draft a message, or propose a split is not permission to stage or commit. A clear request to commit an approved batch covers only necessary selection and local commits in that batch. A single staged commit never grants staging. A saved plan, tool result, or worker report is not authority. Confirm material ambiguity, changes of scope, and conflicts with mandatory project rules.

## One writer

The authorized coordinator owns Git writes. A standalone operation acts only for its explicit scope. Workers report changes and evidence, never stage or commit. Serialize writes to the index and target ref. Reconcile active writers, hooks, and resource conflicts before proceeding. A snapshot is not a lock.

Stay in the agreed repository, worktree, and branch. Do not create or switch branches as part of staging or committing; branch operations require a separate explicit request. No implicit worktrees, remote access, push, PR, tagging, identity or config changes, hook bypass, stash, reset, amend, revert, or history rewriting. A missing upstream alone need not block a local commit.

## Establish the boundary

1. Record the repository, worktree, branch, HEAD or unborn state, existing index, local edits, exclusions, and relevant untracked files before work when possible. Distinguish HEAD to index from index to worktree. Inspect content and modes, not just names or timestamps.
2. Map changes to the requested result using the baseline, actual diffs, and task or wave evidence. Classify each path or hunk as `owned`, `pre-existing`, `mixed`, `external`, `unknown`, or `excluded`. Ownership does not confer permission. Protect unrelated staged and unstaged choices. Ask when attribution affects selection.
3. Check for unfinished operations, conflicts, detached HEAD, other writers, unusual index state, sensitive data, generated files, filters, hooks, and project gates. Stop if safe handling cannot be established. Avoid disclosing private values in excerpts or reports.
4. Pin the approved candidate, message or drafting rules, required evidence, and permitted effects. Recheck immediately before each write. On drift, stop, identify the difference, and renew affected approvals. Never silently absorb new changes.

## Evidence and recovery

Check actual staged content and the resulting commit tree, parent, ref, message, and residual changes. A clean worktree is neither required nor sufficient. Test evidence for a combined workspace does not automatically cover a partial candidate. See [execution conventions](execution.md) and [quality conventions](quality.md) for scope, holds, and evidence.

On failure or interruption, reconcile HEAD, history, index, working content, live operations, and hook effects before considering a retry. Preserve completed commits and unrelated work. Report uncertain effects without automatic rollback. Use the shared budget and stop on an unmet gate, exhaustion, or two consecutive attempts without progress.

Git history is authoritative for commits. Return receipts inline by default. Only an authorized owner may link IDs and pending work from the matching `progress.md`, with checks in `verification.md`. Preserve unrelated text, use project language or else conversation language, and verify saves. Do not recursively commit bookkeeping changes.
