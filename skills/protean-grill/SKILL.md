---
name: protean-grill
description: "Challenge hidden assumptions, weak decisions, and failure scenarios when asked to stress-test an idea, requirement, or plan."
metadata:
  type: atomic
---

# Goal

Expose the premise most likely to change the user's decision and show how to test it.

## Inputs

Use the proposal, intended outcome, fixed constraints, known risks, question mode and requested depth.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Challenge the proposal, not the person. Keep fixed choices intact. Revisit accepted risks only with material new evidence. Never impose a solution or report a hypothetical failure as observed.

## Workflow

Check facts before challenging assumptions. Choose challenge coverage (distinct from effort): in `light` mode test the most consequential premise. In `standard` (default), cover main assumptions, failure paths, boundaries, alternatives and success measures. In `deep`, follow consequential branches including incentives, reversibility and indirect effects. Stay within scope and budget.

Ask numbered questions only when prerequisites are settled. Default `adaptive` groups independent challenges but isolates pivotal ones. Use `single` for one or `batch` for all currently answerable challenges. For each challenge, give a concrete counterexample, its consequence and a test or response when justified. Wait for answers.

# Verification

Keep only questions that could change the decision or risk response. Drop irrelevant branches after each reply. Silence is not agreement. Stop when risks are addressed, explicitly accepted or deferred, on request, or when progress or budget runs out.

## Outputs

In simple Chinese lead with the biggest exposure. Distinguish changed decisions, accepted trade-offs, deferred and unresolved risks. Give the smallest useful check.

Reply inline unless explicitly asked to save. Use the matching work folder, normally `.protean/work/<summary>/requirement.md`. For saves or handoffs, follow [requirements conventions](../_shared/references/requirements.md). Preserve existing text and verify edits.
