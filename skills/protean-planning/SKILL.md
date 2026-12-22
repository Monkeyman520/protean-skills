---
name: protean-planning
description: "Coordinate implementation planning, task decomposition, and scheduling from a clear goal or existing artifacts. Stop before execution."
metadata:
  type: orchestrator
---

# Goal

Give the team a plan they can execute and check (approach, tasks or order, whichever is missing) without redoing valid work. Stop before execution.

## Inputs

Use the goal or current spec, plan, tasks or schedule. Honor the requested endpoint, depth, save limits and scheduling preferences. No setup or preset artifact is required.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Advice is not authorization to run a workflow. A clear request to run this predefined flow delegates only relevant steps below. For an ambiguous or custom flow, show steps and wait for approval.

Apply [orchestration integrity](../_shared/references/orchestration.md) to named steps only. No implementation, execution workers, registration, Skill management, commits, or publication. Approval of a plan is not execution authority.
Children and retries share the remaining budget. Stop at the requested result, a permission gate or the effort limit.

## Workflow

Check intent, exclusions, acceptance, ownership and evidence. Ask about material gaps. For one requested result, go straight to the relevant step and verify its answer. Do not plan later stages.

- Approach: reuse a valid plan or use `protean-plan`. For an approach alone, stop before defining tasks.
- Tasks: use `protean-slice` only for missing or affected definitions. Keep adequate tasks and never force subdivision.
- Order or validation: check task coverage, boundaries, prerequisites and conflicts. Pass ready definitions directly to `protean-schedule` without replanning. Default to `barrier`. Validate supplied waves as given.

Unless a narrower endpoint is requested, fill gaps in that order, including concurrency and checks. Planning detail (distinct from effort) defaults to `auto`: `light` for a reversible change and check, `standard` for dependencies, safe groups and acceptance, `complex` for contracts, shared resources, checkpoints and recovery.

Read known permitted sources directly. For gaps only, use `protean-context` for project facts, `protean-research` for technical evidence, `protean-clarify` for user choices or `protean-decide` for consequential comparisons. Proposals are not decisions. Use `protean-record` only for separately authorized knowledge, never to duplicate artifacts.

Pass the requested format and depth to each step with only needed sources, outcomes, constraints, checks, open choices, permitted paths and write limits. Require results back here. Follow [routing guidance](references/routing.md) for alternate starts, recovery or specialist handoffs.

For broad investigation choose one dispatch owner: this coordinator or `protean-research`. As owner use authorized read-only subagents on distinct questions, then equivalent independent workers if needed. No shared writes or further delegation. Disclose sequential fallback; stop if required parallelism is unavailable. One coordinator reconciles evidence.

Follow actual definitions or verify authorized native or delegated execution. Substitute only for optional methods; block on missing required children, evidence or capability. Retry a failed step at most once after a material change.

# Verification

For execution handoffs preserve the route, owners, exclusions, independence, gates, evidence, limits and stops without starting them. Give a brief receipt: step, method or disposition, outcome and evidence pointer. One line can suffice. Distinguish reuse and proposals from work performed.

Verify the result against the request without repeating the work. Trace each in-scope criterion to an approach, owner and proposed check or blocker. Preserve IDs and user limits. Never mark cycles, stale schedules or unresolved conflicts ready. If the problem changes, stop that branch and return to requirements discussion.

## Outputs

Reply once in simple Chinese. Return a sufficient child result directly; do not repeat it in a table, matrix or recap. Add only relevant missing readiness, order, parallel limits, checks or blockers. Separate proposals from observations. Note material reuse, changes, saves, pending decisions and downstream impact.

Default to chat. Save only named approved artifacts in the matching `.protean/work/<summary>/`. One writer per file. Preserve project language and unrelated text, exclude runtime state and read back saves. For unresolved ownership see [planning conventions](../_shared/references/planning.md).
