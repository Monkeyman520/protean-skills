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

Choose one operation: `generate` (default), `validate` supplied waves as-is, `reschedule` only outstanding work after reconciling progress, or `explain` constraints and trade-offs. Validation and explanation are read-only.

Inspect real prerequisites, contracts, migrations, generated files, write targets, services, test data and integration cost. Separate start dependencies, final checks and writer conflicts. Prefer distinct owners or isolated resources; worktrees alone do not isolate contracts or services. Ask before changing boundaries.

Encode conflicts, hard order, priorities, checkpoints and capacity. Use `barrier` (default, finish the group), `ready` (refill slots), `serial` or `auto` (capacity and gates). Disclose conservative serialization. Stop if mandatory parallelism is impossible.

Follow the [scheduler protocol](references/scheduling.md). Reject duplicate keys before normalizing Markdown or YAML to JSON. Use the [Python calculator](scripts/schedule.py) first or [Node.js calculator](scripts/schedule.mjs) on request or if Python is unavailable. Calculators check declared constraints only. If neither works, mark manual analysis unverified. Never switch engines to bypass errors.

# Verification

Check coverage, order, conflicts, limits, fingerprints, live locks, warnings and blocked branches. Preserve user limits, IDs and valid results. Recheck affected evidence on drift. Never drop a constraint. If input is invalid or cyclic, withhold executable waves, explain the blocker and request a correction.

Check that consumers can finish: allow compatible same-wave verification providers; otherwise place providers first. Flag verification stalls. Hold new starts on a live stall and propose reordering, capacity changes or a separate integration task for approval. Require the execution coordinator to recheck state, permissions and verification before dispatch.

## Outputs

In simple Chinese answer the requested operation once. For a schedule show strategy, groups, next eligible tasks, logical and effective capacity, critical path, checkpoints, blockers and uncertainty. Never invent durations or claim optimality.

Default to chat. Reserve time for required checks or stop. Save only an authorized, valid generated or revised schedule to `.protean/work/<summary>/waves.md`. Preserve unrelated text and project language. Read back and validate saved groups against the same inputs. For ownership or handoffs see [planning conventions](../_shared/references/planning.md).
