---
name: protean-wave
description: "Execute a named wave or bounded group of eligible tasks with independent workers, check their combined effects, and report the result."
metadata:
  type: orchestrator
---

# Dispatch one eligible group

## Inputs

A named wave, explicit tasks, or a coordinator-approved set of starts. Accept current progress, write scopes, required checks, active workers, and limits. No saved plan is mandatory.

## Scope

Run only on explicit request or as an authorized parent step. Advice is not execution. A clear request to run this flow covers relevant named steps only. For custom or unclear dispatch, show the route and wait for approval.

Use only `protean-schedule` for eligibility and `protean-implement` for ordinary task work under this repository's `skills/`. A parent retains ownership of any custom task policy. Never grant new authority, manage Skills, commit, publish, or start a later wave.

## Workflow

### Check admission

1. Establish one coordinator and a bounded task set. Review the original barrier, current progress, active worker handles, pending approvals, version, and actual workspace including untracked files.
2. Use `protean-schedule` when ordering or freshness needs calculation. Reconcile its `next` with the requested group. A preview is not a launch list. If unavailable, disclose manual checks; block when safety cannot be established.
3. Recheck prerequisites, write targets, public contracts, generated files, services, test data, and capacity. Resolve ambiguous ownership first. Do not assume isolated files make a shared runtime safe.
4. Default to `shared` with disjoint ownership. Use `isolated` when approved, `auto` to choose safely, or `serial` when requested. Do not create Git worktrees or integrate branches without explicit permission.

### Dispatch and collect

5. Give each task a fresh, self-contained packet with its own limits. Reserve slots and budget before launch. For independent authorized work, launch parallel subagents together, then equivalent independent workers if necessary. Disclose sequential fallback; stop if parallel execution was required.
6. Assign each ordinary worker one `protean-implement` task. Do not let workers delegate or edit shared records. Bind each handle to its task and attempt. Reuse a context only for a safe repair of that same task.
7. Track accepted starts separately from rejected launches. If a launch is known not to have started, correct its arguments at most once. If uncertain, reconcile the handle and effects before any replacement.
8. Under `barrier` let safe peers finish, then hold a failed group. Under `ready` return each result to the coordinator as available so it can reconsider independent starts. Preserve outstanding handles; never count them as completed.

### Integrate

9. Inspect actual changes against each packet. Resolve conflicts only within authority. Verify the combined result, not just individual reports. Stop on unexpected shared writes, stale evidence, unresolved gates, or exhausted limits.
10. Return the group result. Never release a dependent on a worker claim alone. The outer coordinator owns subsequent scheduling, repairs, and global records.

## Outputs

In simple Chinese, give the actual dispatch mode, task outcomes, outstanding handles, integrated changes, checks, skipped work, and blockers. Distinguish completed work from pending integration. Never describe sequential fallback as parallel.

## Supporting Files

- Before dispatch or recovery, use [dispatch rules](references/dispatch.md).
- Adapt the [task packet](assets/task-packet.md) and [task result](assets/task-result.md) in memory.
- For authority, state, and handoffs, see [execution conventions](../_shared/references/execution.md) if available.
