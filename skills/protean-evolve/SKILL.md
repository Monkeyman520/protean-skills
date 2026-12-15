---
name: protean-evolve
description: "Analyze evidence of recurring or consequential workflow problems, propose the smallest useful improvement, or assess an existing change. Never apply proposals or start another cycle."
metadata:
  type: orchestrator
---

# Goal

Find the smallest change likely to improve future work, or determine whether a previous change actually helped. Doing nothing is a valid recommendation.

## Inputs

Identify the affected decision, expected and actual behavior, impact, exclusions and available evidence. Clarify competing targets. In `auto`, select `analyze` to explain a gap, `propose` to recommend a change, or `evaluate` to assess a prior change. Stop at that endpoint.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized parent flow. Advice, old permissions and saved policies grant no execution. An explicit request for this predefined flow covers only necessary named children under this repository's `skills/`. Confirm custom or ambiguous routes before acting.

Follow [authority boundaries](references/authorization.md). Default to inline analysis. Never implement proposals, edit policy, code or configuration, install, commit, publish or manage Skills. Skill changes require a separate explicit user request to use `skill-manager`. Do not start workers, run the subject workflow, conduct live trials, recurse, call a parent or schedule another cycle.

## Workflow

Use supplied or explicitly authorized history only. Distinguish one incident from independent recurrence. Reuse adequate evidence. For gaps, select only necessary, permitted steps in this order, serially, once each, sharing the remaining [effort budget](../_shared/references/wish-driven.md) without expanding permissions:

- `protean-reflect`: send the question and bounded evidence for redacted, read-only findings and limitations.
- `protean-learn`: send findings and scope for candidates, evidence and conflicts. Only the authorized owner may request explicitly granted capture of confirmed project lessons at the specified destination, never capture of the proposal itself.
- `protean-optimize-loop`: only on explicit request for workflow optimization. Pass the loop, observations and protected gates for a read-only alternative, risks and retained checks.

Stop on exhausted limits, missing required capability, unsafe writes, unmet gates or unresolved child results. No retries or expanded fallbacks. For a deferred proposal, require fresh evidence meeting the original reconsideration condition before recommending again. Otherwise keep it deferred without repeating the pitch.

# Verification

- **Analyze:** explain the gap with observations and uncertainty. Do not turn diagnosis into a change program.
- **Propose:** compare the [smallest adequate intervention](references/improvement-routing.md) with no change. Use the [proposal](assets/evolution-proposal.md) to identify owner, trade-offs, decision, evidence and priority (`high`, `medium`, `low`, `defer`, `no-change`). Include [evaluation cases](assets/evaluation-case.md) for success, failure, protected behavior and forbidden effects. For deferral, give the reason and reopening condition.
- **Evaluate:** check the actual implementation against the proposal, then [compare behavior](references/effectiveness.md) under the original trigger and protected cases. Report missing proof or inconclusive comparisons rather than claiming success. Never infer improvement from the edit alone.

## Outputs

Lead in simple Chinese with the finding, recommendation or verdict. Give scope, sources, confidence, risks, skipped work, actual effects including verified lesson writes, and the smallest missing observation. Follow [learning conventions](../_shared/references/learning.md) for handoffs. Report implementation separately from effectiveness. Do not declare the underlying work complete.
