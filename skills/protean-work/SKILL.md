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

Run only on explicit user request or as a named step in an authorized parent flow. Predefined execution covers only necessary named children from verified collection sources. Advice, artifacts and prior grants are not authority. Present custom or unclear routes and material plan changes for approval first.

One coordinator owns identity, authority, dispatch, budget, evidence and progress. Never infer commits, publication, Skill management, worktrees or shared configuration changes. Stop before irreversible or out-of-scope effects.

## Workflow

If an interrupted writer may be live, retain its handle and locks. Check permitted evidence of liveness and effects first. If unresolved, report the blocker and stop without redispatch. Follow [recovery](references/recovery.md) before resuming writes. Recheck deferred conditions and authority.

Inspect relevant files, untracked work and environment. Pin the actual pre-write state even without Git. Where permitted capture worktree, branch, HEAD, index and local changes. Protect existing selections; paths do not prove ownership.

Apply [orchestration integrity](../_shared/references/orchestration.md) before dispatch. For even one core change or uncertain impact, confirm the route, separate writer, independent checks and verdict owner before edits. A brief approach suffices for clear work. Assign one bounded unit to `protean-implement` unless covered by a selected workflow or wave. Direct execution is only for confirmed non-core edits or explicit scoped waivers; retain unwaived gates.

Pass each child the goal, version, sources, allowed effects, exclusions, gates and remaining limits. Load and follow inline steps; verify actual native or delegated work without duplicating the worker's reading by default. Block on missing required capabilities; disclose permitted optional substitutions. Use [routing](references/routing.md) for combined flows or unclear ownership.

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

Inspect changes and proof, not claims. Give both independent reviewers the original scope, baseline or exact diff, integrated result and test evidence via accessible read-only bindings. Refresh affected proof after edits. Release dependents only after required gates and scope checks pass. Run requested final checks on the integrated version.

For core delivery use `protean-test` for applicable testing, then `protean-review` for risk and `protean-check` for intent by distinct fresh read-only workers. A fixed command cannot replace a named stage. Default to inline `protean-verify` by the eligible non-writing coordinator; require a separate independent verifier for high risk or conflicts. Reuse equivalent current proof once; return parent-owned obligations without claiming whole delivery.

For approval or verification gates follow [checkpoint rules](references/checkpoints.md). Reconcile writers and proof before learning or serial Git operations. Hold unsafe boundaries. When `protean-loop` already ran a stage on this version, reuse its result instead of repeating its effects. Only the coordinator saves explicitly authorized lessons. If a lesson save is explicitly included in a commit group, save it before that group's checks and recheck scope. Later saves never trigger commits.

At final Git checkpoints process only outstanding approved groups. Verify commit IDs and residual work separately from scheduler status. Never automatically commit progress records or publish.

## Outputs

Lead in simple Chinese with completed, failed, blocked, unverified, waiting or cancelled. Give one receipt linking verified changes, gate outcomes, methods and actors to snapshot evidence. Flag waivers, attempts without proof, live workers and the next safe action. A pause is not completion. When a `.protean/work/<summary>/` folder was used and delivery is verified, suggest a separate user-approved harvest and retirement pass rather than running cleanup automatically.
