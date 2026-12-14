---
name: protean-commit
description: "Inspect the entire index, draft an outcome-focused message, or create and verify one authorized staged-only local commit. Never add or repartition changes."
metadata:
  type: atomic
---

# Commit one reviewed index

## Inputs

Identify the repository, worktree, expected staged set, exclusions, required checks, and any message or convention. Use `auto` to distinguish `inspect`, `draft`, and `commit`. Only an explicit local commit request or a specifically authorized batch step permits a commit.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke or manage other Skills. Never infer Git write authority.
Use the full approved index exactly once. Never stage, unstage, split, or commit working paths. Do not create or switch branches, push, open a PR, amend, reset, stash, bypass hooks, change identity or config, or make an empty commit.

Only the authorized owner writes Git state. Workers return to the coordinator. A draft, policy, test result, or clean diff grants no permission.

## Workflow

### Inspect the candidate

1. Apply [preflight checks](references/preflight.md). Pin worktree, branch, parent or approved initial state, and the full index including modes. Identify residual work, sensitive material, and live writers.
2. Inspect the actual cached diff, not just statistics. With nothing staged, report no candidate and stop. If any staged content is excluded or outside authority, stop without altering the selection.
3. Identify the main intent and required evidence. Suggest a split for independent concerns; do not regroup. Proceed as one only if that exact combination is authorized and permitted. In inspect mode stop here.

### Prepare the message

4. Follow [message conventions](references/message-conventions.md). Describe the outcome, using a body only for useful rationale or constraints. Do not invent issue references, credit, or test claims.
5. In draft mode return the text only. Otherwise confirm scope, message or approved drafting policy, and outstanding gates. Honor applicable batch approval without asking twice.

### Commit and reconcile

6. Check the branch, HEAD, exact index contents, residual changes, and required evidence again. Pause for material drift or unknown hook effects. Require an exclusive writer.
7. Use ordinary `git commit` with literal message input, no paths, `-a`, amend, or verification bypass. Preserve required signing and hooks. Never interpolate message text into shell code.
8. Compare the new full ID, parent list, tree, message, and branch against the approved candidate. Check that actual changes and residual work match expectations. Do not infer success from exit status alone.
9. On failure, mismatch, or timeout, report any created object and partial effects. Reconcile before any separately permitted retry; never automatically rewrite a commit.

## Outputs

Report in simple Chinese what was inspected, drafted, committed, or blocked. Give the subject, unique short ID if created, verified scope, omitted checks, and remaining changes. Separate Git success from behavior verification.

Return the full object ID, parent, candidate identity, and unresolved effects to the caller. Do not publish or stage subsequent work.

## Supporting Files

- For a title, rationale, or trailers, adapt the [message examples](assets/commit-message.md).
- For shared authority and handoffs, see [Git conventions](../_shared/references/git.md) if available.
