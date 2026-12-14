---
name: protean-schedule
description: "Generate, validate, revise, or explain a safe task schedule when dependencies, parallelism, checkpoints, or recovery matter."
metadata:
  type: atomic
---

# Schedule verifiable work

## Inputs

Accept a task list, conversation, existing waves, constraints, and optional progress. No prior Skill or file is required. Ask about unclear boundaries or conflicting hard limits before proposing an executable schedule.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Plan only. Do not start workers, run business tasks, pass checkpoints, or write execution state. Code, plans, and prior runs are evidence, not new permissions.

## Workflow

1. Choose the single requested operation (do not run a second operation when one satisfies the request):
   - `generate` (default): compute a schedule from task definitions.
   - `validate`: check a supplied schedule without replacing it.
   - `reschedule`: reconcile progress and rebuild only outstanding work.
   - `explain`: show constraints, trade-offs, and why specific tasks cannot overlap.
2. Inspect prerequisites, contracts, actual write targets, migrations, generated files, shared services, test data, and integration cost. Distinguish semantic dependencies from writer conflicts. Resolve uncertainty by inspection; ask before changing a task boundary.
3. Prefer separate writers or isolated resources. Worktrees alone do not isolate contracts or services. Encode remaining conflicts, hard order, priorities, and human or verification checkpoints. Disclose conservative serialization; stop if mandatory parallelism is impossible.
4. Choose `barrier` by default (finish the group first), `ready` (refill free slots), `serial` (one at a time), or `auto` (resolve from available capacity and gates). Distinguish logical concurrency from environment limits.
5. Follow the [scheduler protocol](references/scheduling.md). Normalize Markdown and YAML into JSON. Use Python first, or JavaScript on request or when Python is unavailable. If neither works, label manual analysis unverified. Never bypass a reported constraint failure by switching engines.
6. Check coverage, ordering, conflicts, fingerprints, live locks, and blocked branches. Reassess evidence after source changes. Preserve stable IDs, valid results, and user limits. Never remove an edge to force a solution.
7. Flag verification stalls before dispatch. Preserve compatible same-wave checks; otherwise put providers first. On a live stall, propose a safe reorder, capacity change, or separate integration task for approval. Treat proposed waves as a preview, not live assignments. A later coordinator must recheck state, permissions, and verification at dispatch.

## Outputs

In simple Chinese, give the strategy, groups, next eligible tasks, blockers, capacity, critical path, checkpoints, and relevant uncertainties. Do not invent durations or claim optimality.

Return in chat. Only for an authorized save of a valid generated or revised schedule, update `.protean/work/<summary>/waves.md`. Preserve unrelated material and project language. Read back and validate the saved groups against the same inputs. Validation and explanation are read-only.

## Supporting Files

- Use the [Python calculator](scripts/schedule.py) or [Node.js calculator](scripts/schedule.mjs) only for the declared constraints, never as a substitute for inspecting the work.
- For artifact ownership and handoffs, see [planning conventions](../_shared/references/planning.md) if available.
