---
name: protean-ideate
description: "Generate and screen distinct ideas when asked what to explore, improve, simplify, or try next."
metadata:
  type: atomic
---

# Explore possible directions

## Inputs

Problem or opportunity, intended users, known evidence, constraints, and optional focus. Ask if the subject or desired outcome is unclear.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Explore alternatives, not a unilateral decision or a specification. Treat expected benefits as hypotheses unless supported by evidence. Do not expand the user's scope to make an idea sound better.

## Workflow

1. Restate the user problem separately from any proposed solution. Identify the current baseline, known friction, and constraints that rule ideas out.
2. Generate distinct approaches before ranking. Consider simplifying or removing a step, reusing something that works, and changing the workflow rather than adding a feature.
3. Merge cosmetic variants. Challenge each candidate: who benefits, what must be true, what could go wrong, and why not keep the baseline?
4. Retain options with different trade-offs. Explain likely value, cost, and uncertainty without invented scores. If none fit, explain which constraint rules them out.
5. Give each survivor a small experiment or observation that could disprove its central assumption. Stop before choosing or building it.

## Outputs

In simple Chinese, present the strongest directions first, with the need, trade-off, and cheapest useful check for each. Distinguish evidence from hypotheses.

Reply in chat unless explicitly asked to save. Confirm a project-local destination if none is clear. Preserve existing text, use the project language or else the conversation language, and verify any saved changes.

## Supporting Files

- For evidence and handoffs, see [requirements conventions](../_shared/references/requirements.md) if available.
