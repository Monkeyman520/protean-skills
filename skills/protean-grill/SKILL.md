---
name: protean-grill
description: "Challenge hidden assumptions, weak decisions, and failure scenarios when asked to stress-test an idea, requirement, or plan."
metadata:
  type: atomic
---

# Stress-test a proposal

## Inputs

Proposal, desired outcome, known constraints, optional question mode, and intensity: `light`, `standard` (default), or `deep`.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Challenge the proposal, not the person. Do not impose a solution, assume acceptance, or turn hypothetical failures into findings. Respect explicitly accepted risks unless material evidence changes.

## Workflow

1. Find the key claim and what must be true for it to hold. Check available facts first. Map related decisions, prerequisites, and evidence that could disprove a premise.
2. Choose coverage:
   - `light`: test the most consequential premise.
   - `standard`: cover main assumptions, failure paths, boundaries, alternatives, and success measures.
   - `deep`: follow each consequential branch within scope, including incentives, reversibility, and second-order effects.
3. Ask only questions whose prerequisites are settled. Use `adaptive` by default: group independent choices by topic, usually 3–7 when helpful, but isolate a question that could redirect the discussion. In `single` ask one; in `batch` ask all currently answerable relevant questions.
4. Present numbered challenges using concrete counterexamples. Explain the consequence, recommend a response or test when justified, and wait for answers. For example: if the only sign-in provider fails, is a total lockout acceptable?
5. Rebuild the questions after each reply. Track resolved choices, accepted risks, and unknowns separately. Drop irrelevant branches. Do not treat a skipped question as agreement.
6. Stop when the selected risks are addressed, explicitly accepted, or deferred; also stop on user request or stalled progress. Report unresolved exposure instead of looping.

## Outputs

In simple Chinese, lead with the most consequential issue. Summarize what changed, accepted trade-offs, unresolved risks, and the smallest useful validation step.

Reply in chat unless explicitly asked to save. Use the matching work folder, normally `.protean/work/<summary>/requirement.md`. Preserve existing text, use the project language or else the conversation language, and verify any saved changes.

## Supporting Files

- For evidence and handoffs, see [requirements conventions](../_shared/references/requirements.md) if available.
