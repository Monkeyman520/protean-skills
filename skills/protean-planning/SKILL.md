---
name: protean-planning
description: "Coordinate implementation planning, task decomposition, and scheduling from a clear goal or existing artifacts. Stop before execution."
metadata:
  type: orchestrator
---

# Goal

Deliver the requested planning result without rebuilding valid work or starting execution.

## Inputs

Use the goal or current spec, plan, tasks or schedule. Honor the requested endpoint, depth, save limits and scheduling preferences. No setup or preset artifact is required.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Advice is not authorization to run a workflow. A clear request to run this predefined flow delegates only relevant steps below. For an ambiguous or custom flow, show steps and wait for approval.

Use only the named Skills under this repository's `skills/`. No implementation, execution workers, registration, Skill management, commits, or publication. Approval of a plan is not execution authority.
Children and retries share the remaining budget. Stop at the requested result, a permission gate or the effort limit.

## Workflow

Check intent, exclusions, acceptance, ownership and evidence. Ask about material gaps. Fill only what is missing up to the requested endpoint:

- Approach only: no tasks or waves.
- Existing plan: reuse it. Define only missing tasks; never force subdivision.
- Existing tasks: for scheduling, check boundaries, coverage, prerequisites and conflicts, then schedule directly. Validate supplied waves without replanning.

Default to approach, tasks, order, concurrency and checks. No forced files. Depth defaults to `auto`: `light` for a small reversible change and check, `standard` for dependencies, safe groups and acceptance, `complex` for contracts, shared resources, checkpoints and recovery.

Use only necessary steps in dependency order:

- Read known sources directly only within scope. Use `protean-context` for missing project facts, `protean-research` for material technical uncertainty.
- Use `protean-clarify` for a user choice or `protean-decide` for consequential comparisons. Proposals are not decisions.
- Use `protean-plan` for the approach, `protean-slice` for tasks and `protean-schedule` for ordering or validation after coverage checks. Default to `barrier`.
- Use `protean-record` only for separately authorized durable knowledge, never to duplicate an artifact.

Pass only needed sources, outcomes, constraints, checks, open choices, permitted paths and write limits. Require results back here. Follow [routing guidance](references/routing.md) for alternate starts, recovery or specialist handoffs.

For broad investigation choose one dispatch owner: this coordinator or research. As owner use authorized read-only subagents on distinct questions, then equivalent independent workers if needed. No shared writes or further delegation. Disclose sequential fallback; stop if required parallelism is unavailable. One coordinator reconciles evidence.

Disclose missing children. Substitute only reliable permitted methods. Stop if required evidence or capability is missing. Retry a failed step at most once after a material change.

# Verification

Within scope match each material criterion to an approach, owner and proposed check or blocker. Preserve IDs and user limits. Never mark cycles, stale schedules or unresolved conflicts ready. If the problem changes, stop that branch and return to requirements discussion.

Default to chat. Save only named approved artifacts in the matching `.protean/work/<summary>/`. One writer per file. Preserve project language and unrelated text, exclude runtime state and read back saves. For unresolved ownership see [planning conventions](../_shared/references/planning.md).

## Outputs

Give the requested result once in simple Chinese. Use a sufficient child answer as the reply. Add readiness, order, parallel limits, checks or blockers only where relevant and missing. Separate proposals from observations. Note relevant reuse, changes, saves, pending decisions and downstream impact without a recap.
