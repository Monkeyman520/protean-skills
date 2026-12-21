---
name: protean-wave
description: "Execute a named wave or bounded group of eligible tasks with independent workers, check their combined effects, and report the result."
metadata:
  type: orchestrator
---

# Goal

Complete one authorized group of compatible tasks without losing track of a writer, a lock or an integration obligation.

## Inputs

A named wave, explicit tasks, or a coordinator-approved set of starts. Accept current progress, write scopes, required checks, active workers, and limits. No saved plan is mandatory.

# Constraints

## Scope

Run only on explicit request or as an authorized parent step. Advice is not execution. A clear request to run this flow covers relevant named steps only. For custom or unclear dispatch, show the route and wait for approval.

Apply [orchestration integrity](../_shared/references/orchestration.md). Use only `protean-schedule` for eligibility and `protean-implement` for ordinary task work. A parent retains any custom task policy. Never grant new authority, manage Skills, commit, publish, or start a later wave.

## Workflow

Before dispatch or recovery apply [dispatch rules](references/dispatch.md). Establish one coordinator, original barrier membership, version, progress, approvals, handles and actual workspace including untracked files. Before core writes confirm the separate writer and who owns independent delivery gates. For ordering or freshness calculations give `protean-schedule` the tasks and current status mapping. Reconcile its actual `next` with the requested group. A preview grants no starts. Disclose manual alternatives only for optional methods; block on missing required capabilities.

Check prerequisites, write scopes, contracts, generated files, services, test data, locks and capacity. Resolve unclear ownership first. Default to `shared` with disjoint writes. Use approved `isolated`, requested `serial` or choose safely for `auto`. Isolation does not resolve runtime conflicts or authorize Git worktrees or branch integration.

Reserve slots, locks and shared budget before launch. Adapt the [task packet](assets/task-packet.md) in memory with only the necessary facts, version, scope, limits and required proof. Give each ordinary worker one `protean-implement` task. No worker delegation or shared record edits. Use fresh independent contexts; reuse only for safe repair of that same task.

For authorized parallel work launch eligible subagents together, or equivalent independent workers if needed. Respect requested serial execution. Disclose sequential fallback; stop if parallelism was required. Bind accepted handles to tasks and attempts. Correct a confirmed rejected launch at most once. On timeout or uncertainty reconcile handles and effects; keep locks and do not replace a possible live writer until termination is confirmed.

- `barrier`: let safe peers finish; hold the original group on failure.
- `ready`: return results as available with outstanding ownership. Only the outer coordinator may reconsider independent starts, authorize repairs or update global records.

# Verification

Reconcile each [task result](assets/task-result.md) in memory against actual changes and its packet. Resolve conflicts only within authority. Verify combined behavior before reporting integration. Never count pending handles as complete or release dependents on worker claims alone. Stop new starts on unexpected shared writes, stale proof, unresolved gates, cancellation or exhausted limits.

## Outputs

In simple Chinese give one receipt linking dispatch modes, tasks, worker identities and actual definition execution to versioned results, checks, omissions and blockers. Distinguish outstanding handles, pending integration and serial fallback from completion or concurrency. Return open delivery gates per [execution conventions](../_shared/references/execution.md).
