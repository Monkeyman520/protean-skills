---
name: protean-commit
description: "Inspect the entire index, draft an outcome-focused message, or create and verify one authorized staged-only local commit. Never add or repartition changes."
metadata:
  type: atomic
---

# Goal

Give the owner a local commit that contains exactly the reviewed index, or a clear reason none was created. Exactness beats speed.

## Inputs

Identify the repository, worktree, expected staged set, exclusions, required checks, and any message or convention. Use `auto` to distinguish `inspect`, `draft`, and `commit`. Only an explicit local commit request or a specifically authorized batch step permits a commit.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke or manage other Skills. Never infer Git write authority.
Use the full approved index exactly once. Never stage, unstage, split, or commit working paths. Do not create or switch branches, push, open a PR, amend, reset, stash, bypass hooks, change identity or config, or make an empty commit.

Only the authorized owner writes Git state. Workers return to the coordinator. A draft, policy, test result, or clean diff grants no permission.

## Workflow

Apply [preflight checks](references/preflight.md). Pin worktree, branch, parent or approved initial state and complete index including modes. Identify residual work, sensitive material and live writers. Inspect actual cached content. Stop without changing anything for an empty, excluded or unauthorized candidate.

Identify purpose and required evidence. Suggest splitting independent concerns without regrouping. Keep them together only when explicitly approved and permitted. Stop here for `inspect`.

Follow [message conventions](references/message-conventions.md). Describe the outcome; add rationale only when useful. Consult [examples](assets/commit-message.md) for unfamiliar formats. Never invent references, credit or test claims. For `draft`, return just the text.

Before committing require exclusive control. Recheck authority, scope, message or drafting policy, gates, evidence, branch, HEAD, exact index and residual work. Reuse applicable approval; pause on material drift, unknown hook effects or exhausted budget. Use ordinary `git commit` with literal message input, signing and hooks intact. No path arguments, `-a` or shell interpolation of message text.

# Verification

Check the resulting full ID, parents, tree, message, branch, actual changes, index and residual work against the candidate. Exit status alone is insufficient. On failure, timeout or mismatch reconcile any created object and partial effects before a separately permitted retry. Never rewrite automatically.

## Outputs

Except for a text-only draft, report in simple Chinese the result or blocker, subject, unique short ID if created, verified scope, omitted checks and remaining changes once. Return the full ID, parent, candidate identity and unresolved effects per [Git conventions](../_shared/references/git.md). Git success does not prove behavior or authorize publication or subsequent staging.
