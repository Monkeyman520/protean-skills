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

Check intent, acceptance, exclusions, ownership and current evidence. Ask about material gaps. Default to an approach, checkable work, order, concurrency and verification. Honor narrower requests: for an approach alone, stop before defining tasks. When scheduling existing tasks, check coverage and conflicts, then schedule directly if sufficient. Never force subdivisions or files.

Choose depth with `auto` unless specified: `light` for a small reversible change and checks, `standard` for outcomes, dependencies, safe groups and acceptance, `complex` for explicit contracts, shared resources, checkpoints and recovery.

Use only the steps needed for missing results, in dependency order:

- Read known sources directly. For missing project facts use `protean-context`; for a material technical evidence gap use `protean-research`.
- Use `protean-clarify` for a local user choice or `protean-decide` to compare consequential options. A proposal is not a decision.
- Use `protean-plan` for the approach, `protean-slice` for task definitions and `protean-schedule` for ordering or validation. Confirm coverage first. Default to `barrier`.
- Use `protean-record` only for separately authorized durable knowledge, never to duplicate an artifact.

Pass each step only needed sources, outcomes, constraints, checks, open choices, permitted paths and write limits. Require results back here. Follow [routing guidance](references/routing.md) for alternate starting points, recovery or specialist handoffs.

For broad investigation choose one dispatch owner: this coordinator or research. As owner use authorized read-only subagents on distinct questions, then equivalent independent workers if needed. No shared writes or further delegation. Disclose sequential fallback; stop if required parallelism is unavailable. One coordinator reconciles evidence.

Disclose missing children. Substitute only reliable permitted methods. Stop if required evidence or capability is missing. Retry a failed step at most once after a material change.

# Verification

Within the requested scope trace each material criterion to an approach, owner and proposed check or blocker. Preserve user limits and stable IDs. Never present cycles, stale schedules or unresolved conflicts as ready. If the problem changes, stop the affected branch and return it for requirements discussion.

Default to chat. Save only named approved artifacts in the matching `.protean/work/<summary>/`. Assign one writer per file. Preserve project language and unrelated text, exclude runtime state and read back saved results. For ownership questions see [planning conventions](../_shared/references/planning.md).

## Outputs

Lead in simple Chinese with readiness and the requested result. Give relevant order, parallel limits, checks and blockers once. Distinguish proposals from observations. Identify reuse, changes, saves, pending decisions and affected downstream artifacts without repeating child reports.
