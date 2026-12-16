---
name: protean-work
description: "Execute or resume a bounded goal, plan, or task set across workers and workflows, reconcile actual results, and stop at the requested endpoint."
metadata:
  type: orchestrator
---

# Goal

Close the gap between current evidence and the agreed outcome. Stop at the requested checkpoint without changing the criteria.

## Inputs

Accept a goal, plan, tasks, waves or custom policy. No setup required. Establish exclusions, required checks, tools, writes, concurrency, failure policy and human gates. Clarify material gaps.

# Constraints

## Scope

Run only on explicit request or as an authorized parent step. A predefined execution request covers only relevant named children under this repository's `skills/`. Advice, artifacts and prior grants are not authority. Present custom or unclear routes and material plan changes for approval first.

One coordinator owns identity, authority, dispatch, budget, evidence and progress. Never infer commits, publication, Skill management, worktrees or shared configuration changes. Stop before irreversible or out-of-scope effects.

## Workflow

If an interrupted writer may be live, retain its handle and locks. Check permitted evidence of liveness and effects first. If unresolved, report the blocker and stop without redispatch. Follow [recovery](references/recovery.md) before resuming writes. Recheck deferred conditions and authority.

Inspect relevant files including untracked work and the environment. Before writing, capture Git worktree, branch, HEAD, index and local changes where permitted. Protect existing selections; paths do not prove ownership.

For one clear change, use `protean-implement` directly unless a task loop was requested. Skip unrequested planning and scheduling. Verify the result and stop at the agreed endpoint.

Pass each child the goal, sources, limits, allowed effects and proof needed. Reuse valid results. For missing capabilities disclose a reliable authorized fallback or report blocked. Use [routing](references/routing.md) only for combined flows or unclear ownership.

| Need | Allowed response |
| --- | --- |
| Missing facts or structure | `protean-context` for facts, `protean-resume` for read-only reconstruction, `protean-planning` for missing steps, not product decisions. |
| Order | `protean-schedule` for eligibility or rescheduling. Check fingerprints, state, boundaries and gates. A preview never authorizes dispatch. |
| Selected workflow | `protean-loop` validates and coordinates task, wave or run stages. Only on explicit request use `protean-optimize-loop` for advice, never silent changes. |
| Eligible group | Give `protean-wave` tasks, locks, policies, budget and checks. Prefer authorized parallel subagents for independent work. Disclose serial fallback; stop if mandatory parallelism is unavailable. |
| Explicit Git grant | `protean-stage` for selection, `protean-commit` for one staged-only commit, `protean-commit-all` for approved groups. Set timing and ownership once; workers never write Git. |
| Explicit learning request | `protean-reflect` for findings, `protean-learn` for reusable guidance or `protean-evolve` for one analysis, proposal or evaluation. Never apply recommendations. |
| Requested transfer | `protean-handoff` within output and save limits. |

Share remaining limits across children and retries. Default: 50 stage visits, two extra authorized repairs per failure branch. Classify failures before retrying. Never replay uncertain effects. Stop on a hold, cancellation, exhaustion, two consecutive attempts without progress or no safe next action. Do not poll. See [effort guidance](../_shared/references/wish-driven.md) only for unclear limits.

Use [execution rules](../_shared/references/execution.md) for concurrent or nested flows. With `barrier` (default), finish safe peers then pause on partial failure. With `ready`, refill only after fresh eligibility and policy checks. Global holds stop new starts. Keep live handles and ownership until settled.

Keep progress in context. Only the coordinator updates shared records. When authorized, update [progress.md](assets/progress-template.md) at meaningful changes, preserve prior evidence and verify writes.

# Verification

Inspect actual changes and evidence, not claims. Recheck affected integration after edits. Release dependents only after verified in-scope results and required gates pass. Run requested final checks on the integrated version.

For approval or verification gates follow [checkpoint rules](references/checkpoints.md). Reconcile writers and proof before learning or serial Git operations. Hold unsafe boundaries. Reuse Loop stages; never duplicate effects. Only the coordinator saves explicitly authorized lessons. If explicitly included in a group, save before checks and recheck scope. Later saves never trigger commits.

At final Git checkpoints process only outstanding approved groups. Verify commit IDs and residual work separately from scheduler status. Never automatically commit progress records or publish.

## Outputs

Lead in simple Chinese with completed, failed, blocked, unverified, waiting or cancelled. Report verified changes and checks once. Flag attempts without proof, live workers and the next safe action. A pause is not completion.
