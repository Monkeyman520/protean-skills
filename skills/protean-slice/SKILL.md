---
name: protean-slice
description: "Break a clear goal, specification, or implementation plan into independently checkable tasks with stable IDs and justified dependencies."
metadata:
  type: atomic
---

# Goal

Give each deliverable a stable identity, a clear boundary and an independent check. One task is enough when nothing useful can be split off.

## Inputs

Use confirmed outcomes, constraints, acceptance criteria and any plan or existing tasks. No plan file is required. Ask about missing decisions or source conflicts that change boundaries.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Define work, not its execution status or final schedule. Do not implement, dispatch workers, publish tickets, or change requirements. Preserve upstream permissions.

## Workflow

Prefer end-to-end outcomes grounded in actual surfaces. Reuse valid tasks. Keep coupled work together; split enabling work only if useful and independently verifiable. For broad migrations expand, migrate, then contract. Use [decomposition](references/decomposition.md) for difficult boundaries or revisions.

Keep IDs for continuing outcomes and retain retired IDs. Start at `T0001` if none exist. Allocate new and replacement IDs above the highest ever used. Never recycle or renumber for execution order.

Give each task its source, goal, limits, inputs, output, write targets, shared resources, acceptance and verification. Include only context a fresh worker needs. Use the [task template](assets/task-template.md) for structured handoffs.
Justify each edge. Use `depends_on` only when work cannot start without a result; `verification_requires` gates final acceptance. Record writer and resource conflicts separately.

# Verification

Check unique IDs, criterion coverage, missing prerequisites, cycles and safe intermediate states. Revisit boundaries rather than dropping blockers. Flag invalidated work or schedules. At the effort limit mark gaps rather than claiming completeness.

## Outputs

In simple Chinese give the tasks once, with dependencies, risks and unresolved gaps. Keep drafts inline unless saving is authorized.

Keep one source under `.protean/work/<summary>/`: `tasks.md` or, for substantial handoffs, `tasks/README.md` plus files like `T0001-title.md`. Preserve layout, language and unrelated text. Verify edits and links. For ownership questions see [planning conventions](../_shared/references/planning.md).
