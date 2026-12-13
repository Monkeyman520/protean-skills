---
name: protean-decide
description: "Compare alternatives against evidence and user priorities when asked to choose, adopt, defer, or keep the current approach."
metadata:
  type: atomic
---

# Recommend a choice

## Inputs

Decision, options or proposed change, user priorities, constraints, and evidence. Ask if the decision owner, objective, or a trade-off that could reverse the recommendation is unclear.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Advise, do not approve or implement. A recommendation remains `proposed`. Mark a choice `accepted`, `rejected`, or `deferred` only when the authorized decision maker actually says so.

## Workflow

1. Frame the choice and the cost of delaying it. Include doing nothing when viable. Separate hard constraints from preferences and identify irreversible consequences.
2. Check the project's actual needs, prior decisions, and material claims against relevant evidence. Distinguish missing facts from choices only the user can make.
3. Exclude options that break hard constraints, explaining why. Compare viable options on the same criteria, including migration cost, risk, and reversibility. Use supplied weights when meaningful; avoid false precision.
4. Challenge the leading option with its strongest alternative. State which assumption or change in priorities would reverse the recommendation.
5. If evidence cannot distinguish viable options, name the smallest fact, test, or decision needed. Do not manufacture a winner.

## Outputs

Lead in simple Chinese with the recommendation or why it is blocked. Give decisive evidence, trade-offs, uncertainty, reconsideration conditions, and actual decision status.

Offer an ADR draft for a durable choice. Save only on explicit request; never turn a proposal into an accepted record. Confirm the exact destination and text for consequential updates unless already specified. Preserve history, follow the project language or else the conversation language, and verify the saved result.

## Supporting Files

- For evidence and handoffs, see [requirements conventions](../_shared/references/requirements.md) if available.
