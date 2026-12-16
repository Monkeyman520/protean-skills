---
name: protean-schedule
description: "Generate, validate, revise, or explain a safe task schedule when dependencies, parallelism, checkpoints, or recovery matter."
metadata:
  type: atomic
---

# Goal

Show which tasks can safely overlap, start and finish, or why no feasible order exists. A preview is not dispatch authority.

## Inputs

Use tasks, conversation or existing waves, constraints and any progress. No prerequisite Skill or file. Clarify uncertain boundaries or conflicting limits before claiming feasibility.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Plan only. Do not start workers, run business tasks, pass checkpoints, or write execution state. Code, plans, and prior runs are evidence, not new permissions.

## Workflow

Perform one operation: `generate` (default), `reschedule` only outstanding work after reconciling progress, `validate` supplied waves as-is or `explain` constraints. The last two are read-only.

Check relevant contracts, migrations, writes, generated files, services, test data and integration cost using permitted evidence. Distinguish start gates, final checks and writer conflicts. Prefer separate owners or isolated resources; worktrees alone do not isolate services or contracts. Ask before changing boundaries.

Encode hard order, conflicts, priorities, capacity and checkpoints. Use `barrier` (default), `ready`, `serial` or `auto`. Disclose conservative serialization. Stop if required parallelism is impossible.

Follow the [scheduler protocol](references/scheduling.md). Reject duplicate keys before normalizing Markdown or YAML to JSON. Use the [Python calculator](scripts/schedule.py) first or [Node.js calculator](scripts/schedule.mjs) on request or when Python is unavailable. Never switch to bypass errors. If neither works, mark manual analysis unverified.

# Verification

Calculators cover declared inputs only. Check coverage, order, conflicts, limits, fingerprints, locks, warnings and blocked branches. Preserve IDs, all constraints and valid results. Never drop an edge to force a solution. Recheck affected evidence on drift. For invalid input or a cycle, stop with the conflict and correction needed, not executable waves.

Ensure final checks can finish: allow compatible same-wave verification; otherwise put providers first. Flag stalls. On a live stall hold new starts and seek approval for reordering, capacity changes or a separate integration task. The execution coordinator must recheck state, permission and verification before dispatch.

## Outputs

In simple Chinese give the verdict and reason for validation, or the binding trade-offs for explanation. For schedules show ordered groups once, with strategy, next eligible tasks, logical and effective capacity, critical path, checkpoints, blockers and gaps. Explain simple orders in one place. No calculator dump, invented durations or optimality claims.

Default to chat. Save only valid generated or revised schedules with permission to `.protean/work/<summary>/waves.md`. Read back saved groups and validate against the same inputs. Do not write without time to verify. Preserve unrelated text and project language. For unresolved ownership or handoffs see [planning conventions](../_shared/references/planning.md).
