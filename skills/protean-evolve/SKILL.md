---
name: protean-evolve
description: "Analyze evidence of recurring or consequential workflow problems, propose the smallest useful improvement, or assess an existing change. Never apply proposals or start another cycle."
metadata:
  type: orchestrator
---

# Goal

Help the owner decide whether a workflow problem deserves a change, and which smallest change. "No change" is a valid outcome.

## Inputs

Identify the decision, expected vs. actual behavior, impact, exclusions and evidence. Clarify competing targets. In `auto`, choose one endpoint: `analyze`, `propose` or `evaluate`.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Apply [orchestration integrity](../_shared/references/orchestration.md) to necessary named children only. Advice, prior grants and saved policies confer no authority. Confirm custom or ambiguous routes first.

Default to inline analysis. Never implement proposals, edit policy, code or configuration, install, commit, publish or manage Skills. Skill changes require a separate explicit user request to use `skill-manager`. No workers, live trials, target workflow execution, recursion, parent calls or further cycles. Check [authorization](references/authorization.md) before delegation or for unclear grants.

## Workflow

Use supplied or explicitly authorized history only. Distinguish independent incidents from retries. Use sufficient evidence directly. For evaluation without outcome data, state what was implemented, why impact is unverified and the smallest missing observation. Stop without trials or templates.

For remaining needs, follow actual authorized child definitions serially, once each. Bind each method and result to observed evidence in a brief receipt; distinguish reuse and proposals from execution. Share remaining limits without widening permissions. Consult [effort guidance](../_shared/references/wish-driven.md) only for unclear budgets.

- `protean-reflect`: bounded question and evidence for redacted, read-only findings and limitations.
- `protean-learn`: scoped findings for candidates, evidence and conflicts. Capture lessons only when the authorized owner explicitly grants it, and only confirmed lessons at the named destination. Never save the proposal itself as a lesson.
- `protean-optimize-loop`: only for explicit workflow optimization. Supply loop, evidence and protected gates for a read-only alternative, risks and retained checks.

Stop on exhaustion, missing required capabilities, unsafe writes, unmet gates or unresolved child results. No retries or expanded fallbacks. Reopen deferred proposals only with fresh evidence meeting the original condition.

# Verification

Check only the requested mode. Skip optional references unless a decision is unclear or a format was requested.

- **Analyze:** explain the gap with evidence and uncertainty. Stop before proposing changes.
- **Propose:** compare the [smallest intervention](references/improvement-routing.md) with doing nothing. Give owner, trade-offs, decision and priority (`high`, `medium`, `low`, `defer`, `no-change`). For deferral, give reason and reopening condition. Include checks for success, failure, adjacent valid behavior and forbidden effects. Use the [proposal](assets/evolution-proposal.md) or [case template](assets/evaluation-case.md) for structured drafts.
- **Evaluate:** compare the implementation to the proposal, then [actual outcomes](references/effectiveness.md) under the original trigger and protected conditions. Distinguish missing evidence from mixed results.

## Outputs

In simple Chinese give the verdict and decisive evidence once. Include scope, confidence, relevant risks, skipped steps, actual effects and any missing proof. Verify requested lesson saves. Use [learning conventions](../_shared/references/learning.md) for handoffs. Separate implementation from impact; never declare the underlying task complete.
