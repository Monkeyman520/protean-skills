---
name: protean-plan
description: "Plan or revise how to achieve an agreed outcome, including affected areas, dependencies, risks, and verification. Not for changing requirements or starting work."
metadata:
  type: atomic
---

# Goal

Give the team the simplest credible way to deliver the agreed outcome while protecting existing behavior.

## Inputs

Use the conversation, brief, spec, issue, selected tasks or prior plan. Accept code or non-code goals. Identify success criteria, constraints and exclusions. Ask if the intended outcome is unclear.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Plan only. Do not implement, execute proposed checks, assign workers, or change upstream requirements. A plan, even if saved, is not permission to execute it.

## Workflow

Check relevant sources, interfaces and decisions. Keep valid parts of the existing plan. Cite actual locations; mark proposed paths and explain how to settle unknowns.

Prefer reuse. Order changes by real prerequisites, showing each result and the interfaces it consumes or changes. For consequential choices compare alternatives, ownership, compatibility and cost. If a material choice is unresolved, ask the responsible owner for a decision and plan only unaffected work.

Use the [plan template](assets/plan-template.md) only when structure helps. For revisions explain what changed and why. Never silently replace an approved approach.

# Verification

Trace each material criterion to an owning step and observable check or blocker. Check intermediate states, credible failures and relevant migration, reversibility and rollback needs. Flag affected tasks and schedules for review. Stop at a supported approach or the effort limit; disclose missing evidence.

## Outputs

Lead in simple Chinese with the approach, proposed checks and blockers. For small changes give the change, boundary and check once.

Save only when authorized to the matching `.protean/work/<summary>/plan.md`. Preserve unrelated text and project language, otherwise use the conversation language. Read back against sources. For ownership or handoff questions see [planning conventions](../_shared/references/planning.md).
