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

Reuse confirmed facts and valid prior work. For missing decisions identify the responsible role, ask and plan only unaffected work. Do not search for policy the user says is undecided.

Inspect only permitted sources needed to choose or check the approach. Cite real paths, label proposed ones and state how to resolve evidence gaps. Stop at sufficient evidence or the effort limit.

Order changes by prerequisite, naming affected interfaces and results. Compare alternatives, ownership, compatibility and cost only for consequential choices. Explain revisions and downstream tasks or schedules to recheck. Never silently replace an approved approach.

Use the [template](assets/plan-template.md) only for complex plans or on request. See [planning conventions](../_shared/references/planning.md) only for unclear ownership or handoffs.

# Verification

Pair each material criterion with a step and observable check or blocker. Consider credible failures, safe intermediate states and relevant migration, reversibility and rollback needs.

## Outputs

Give the approach directly in simple Chinese. Pair risks and checks with their steps. For a small change, give one brief explanation including any blockers.

Save only with permission to the matching `.protean/work/<summary>/plan.md`. Preserve unrelated text. Use the project language or else the conversation language. Read back and check saved content against sources.
