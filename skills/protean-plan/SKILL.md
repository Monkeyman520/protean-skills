---
name: protean-plan
description: "Plan or revise how to achieve an agreed outcome, including affected areas, dependencies, risks, and verification. Not for changing requirements or starting work."
metadata:
  type: atomic
---

# Design an implementation approach

## Inputs

A goal from conversation, a brief, spec, issue, selected tasks, or an existing plan. Accept non-code work. Ask if the intended result or material constraints are unclear.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Plan only. Do not implement, execute proposed checks, assign workers, or change upstream requirements. A plan, even if saved, is not permission to execute it.

## Workflow

1. Recover the source intent, exclusions, and acceptance criteria. Compare any prior plan to current sources; keep what still applies.
2. Inspect relevant code, interfaces, documents, and prior decisions. Cite actual locations when known. Label proposed paths as tentative and say how to resolve unknowns.
3. Choose a proportionate approach. Prefer reuse. For consequential boundaries, compare alternatives, ownership, compatibility, and cost. Ask before settling a material unresolved choice.
4. Order coherent changes by real dependencies. Describe the outcome of each and the interfaces it consumes or changes. Avoid a file-by-file checklist or premature worker assignments.
5. Address credible edge cases and, when relevant, migration, reversibility, and rollback. Pair each material criterion with an owning step and observable check. Flag unavailable evidence and unanswered questions.
6. For revisions, explain what changed and why. Identify affected tasks and schedules for rechecking; do not silently replace an approved approach.

## Outputs

Lead in simple Chinese with the recommended approach, checks, and blockers. For a small change, a few sentences suffice.

Only when authorized, update `plan.md` in the matching `.protean/work/<summary>/`. Use the project language or else the conversation language. Preserve unrelated material and verify the saved plan against its sources.

## Supporting Files

- When a structured plan helps, adapt the [plan template](assets/plan-template.md).
- For artifact ownership and handoffs, see [planning conventions](../_shared/references/planning.md) if available.
