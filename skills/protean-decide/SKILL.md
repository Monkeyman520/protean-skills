---
name: protean-decide
description: "Compare alternatives against evidence and user priorities when asked to choose, adopt, defer, or keep the current approach."
metadata:
  type: atomic
---

# Goal

Help the user make a defensible choice, including keeping the current approach or waiting.

## Inputs

Use the decision, options, priorities, constraints and evidence. Clarify an unclear owner, objective or trade-off that could reverse the advice.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Advise only. Never approve or implement. Recommendations and unapproved drafts stay `proposed`. Use `accepted`, `rejected` or `deferred` only for an explicit decision by the authorized owner.

## Workflow

Check decisive claims against current needs, evidence and relevant prior decisions. Explain exclusions for hard constraints. Compare remaining choices on the same priorities, including delay, migration cost, risk and reversibility. Include doing nothing when viable. Use meaningful supplied weights, not invented scores.

Stop once the evidence settles the choice or the budget runs out. If options remain tied, name the smallest missing fact, test or user choice instead of forcing a winner.

# Verification

Test the recommendation against its strongest alternative. State what would reverse it. Reopen deferred advice only with fresh evidence meeting the original condition. Check that the reported status matches the owner's decision.

## Outputs

Lead in simple Chinese with the recommendation or blocker, status, decisive evidence, trade-offs, uncertainty and reconsideration conditions. Offer an ADR draft for durable choices; keep discussion drafts inline.

Save only on explicit request. Confirm the exact destination and text of consequential changes unless already specified. Follow [requirements conventions](../_shared/references/requirements.md) for saves or handoffs. Preserve history and verify the saved result.
