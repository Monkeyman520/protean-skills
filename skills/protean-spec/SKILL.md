---
name: protean-spec
description: "Write or revise a testable requirements specification from confirmed goals and decisions, without planning implementation."
metadata:
  type: atomic
---

# Goal

Give readers a specification they can test against confirmed needs, without prescribing an implementation.

## Inputs

Use the request, decisions, constraints, relevant sources, existing spec and any destination. Clarify which work item applies if several fit.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Specify what must happen. Include technical choices only as confirmed constraints. Never invent behavior, thresholds or acceptance criteria. Stop at the spec; even approval does not authorize implementation.

## Workflow

Separate confirmed outcomes and exclusions from assumptions and suggestions. For conflicting sources, draft only agreed behavior, name the conflict and ask for the blocking decision. Do not silently pick a rule.

Describe actors, scope, observable behavior, relevant interfaces, supported failures and boundaries. Preserve stable IDs and unrelated content on revision. For a short inline spec, give rules and acceptance examples directly. Consult the [template](assets/spec-template.md) only when a structured document is needed.

# Verification

Pair each requirement with an observable pass condition and trace every criterion back to an agreed need or constraint. Flag missing criteria rather than guessing. Report this version’s status even if the budget runs out:
- `draft`: unresolved gaps or conflicts change the requested scope, correctness or ability to verify it. Name those blockers; optional refinements do not block readiness.
- `ready`: coherent, verifiable and sufficient for planning, not yet approved.
- `approved`: ready and explicitly accepted by the user in this form. Reassess after substantive edits.

## Outputs

In simple Chinese, lead with status and any blockers. Give the spec or a concise account of verified changes, not both by default.

Reply inline unless explicitly asked to save. Work-scoped specs default to `.protean/work/<summary>/spec.md`; explicitly requested living capability specs update `.protean/spec/<capability>.md` in place. For saves or handoffs, follow [requirements conventions](../_shared/references/requirements.md). Preserve existing text and verify edits.
