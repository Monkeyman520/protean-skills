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

Reuse valid tasks. Map clear outcomes directly to deliverables. Keep coupled work together. Split only where a fresh worker can deliver and verify a useful result independently.

Keep continuing IDs and retired history. Start at `T0001` if none exist. Allocate new and replacement IDs above the highest ever used. Never recycle or renumber for execution order.

State shared context once. Preserve each task’s source, goal, limits, inputs, output, write targets, shared resources, acceptance and check without requiring separate fields. Justify each edge: `depends_on` gates starting; `verification_requires` gates acceptance. Treat shared writers and resources as conflicts, not automatic dependencies.

For routine inline tasks, use compact rows or bullets and skip optional reading. Omit empty fields and never invent paths. Use the [task template](assets/task-template.md) only for formal handoffs. Consult [decomposition](references/decomposition.md) only for boundary conflicts, material revisions or complex migrations (expand, migrate, then contract).

# Verification

Check ID uniqueness and preservation of existing identities, criterion coverage, missing prerequisites, cycles and safe intermediate states. Revisit boundaries rather than dropping blockers. Flag invalidated work and schedules. At the effort limit report gaps.

## Outputs

Give the tasks once in simple Chinese, noting dependencies, risks and unresolved gaps. Save only with permission. Keep one source under `.protean/work/<summary>/`: `tasks.md` or, for substantial handoffs, `tasks/README.md` plus files like `T0001-title.md`. Preserve layout, language and unrelated text. Verify edits and links. For unclear ownership see [planning conventions](../_shared/references/planning.md).
