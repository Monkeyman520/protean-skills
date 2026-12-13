---
name: protean-slice
description: "Break a clear goal, specification, or implementation plan into independently checkable tasks with stable IDs and justified dependencies."
metadata:
  type: atomic
---

# Define verifiable tasks

## Inputs

Confirmed outcomes, acceptance criteria, constraints, and any plan or existing tasks. No plan file is required. Ask about missing decisions that would change the boundaries.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Define work, not its execution status or final schedule. Do not implement, dispatch workers, publish tickets, or change requirements. Preserve upstream permissions.

## Workflow

1. Map each outcome to affected surfaces using current evidence. Reuse existing definitions where possible. Flag conflicts with the source before revising scope.
2. Prefer vertical slices: one observable result with its own checks. Keep coupled changes together. Split enabling work only when independently verifiable and useful. For broad migrations use expand, migrate, then contract.
3. Give each task a stable ID starting at `T0001`. Allocate above the highest known ID including retired IDs. Never renumber to match execution order or recycle a canceled ID.
4. Include the source, goal, boundaries, inputs, output, anticipated write targets, shared resources, acceptance conditions, and verification. Provide enough context for a fresh worker without copying the entire conversation.
5. Add a blocking dependency only when a task cannot start without another result. Separate final verification needs and potential coordination conflicts. Explain each edge.
6. Check for duplicate IDs, missing prerequisites, cycles, unsafe intermediate states, and uncovered criteria. Revisit boundaries rather than dropping a blocker. Report what a revision invalidates.

## Outputs

In simple Chinese, summarize deliverables, dependencies, risks, and unresolved gaps. Keep drafts in chat unless saving is authorized.

Use `.protean/work/<summary>/tasks.md` for ordinary work or `tasks/README.md` plus one `T0001-title.md` per substantial handoff. Maintain only one authoritative set. Preserve existing layout and project language, verify all links and modified content.

## Supporting Files

- For boundaries or revisions, see [decomposition](references/decomposition.md).
- For structured tasks, adapt the [task template](assets/task-template.md).
- For artifact ownership and handoffs, see [planning conventions](../_shared/references/planning.md) if available.
