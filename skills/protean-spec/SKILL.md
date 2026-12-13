---
name: protean-spec
description: "Write or revise a testable requirements specification from confirmed goals and decisions, without planning implementation."
metadata:
  type: atomic
---

# Define observable requirements

## Inputs

User request, settled decisions, constraints, relevant sources or existing spec, and optional output destination. Ask which work item applies if several fit.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Define what must happen, not how to implement it. Include technical choices only as confirmed constraints. Never invent behavior, thresholds, architecture, or acceptance criteria to make the document look complete.

## Workflow

1. Check existing sources against current intent. Separate confirmed outcomes and exclusions from suggestions, assumptions, and unanswered questions. Ask before resolving contradictory requirements.
2. Describe actors, scope, expected behavior, and relevant interfaces. Include boundary and failure scenarios only where supported. Preserve stable identifiers and unrelated content when revising.
3. Pair each material requirement with an observable pass condition. Use a short checklist for simple behavior or Given/When/Then for conditional behavior. Flag missing criteria instead of guessing.
4. Check both directions: every requirement is verifiable and every criterion traces to an agreed need or constraint. Return missing decisions to the user or coordinator before finalizing.
5. Set the status for this version:
   - `draft`: material gaps or conflicting decisions remain.
   - `ready`: coherent, verifiable, and sufficient for planning, not yet approved.
   - `approved`: ready and explicitly accepted by the user in this form. Reassess after substantive edits.
6. Stop at the specification. Neither readiness nor approval grants permission to implement.

## Outputs

In simple Chinese, lead with status and gaps, then supply the specification or a concise account of the saved changes.

Reply in chat unless explicitly asked to save. Use the matching work folder, normally `.protean/work/<summary>/spec.md`. Preserve existing text, use the project language or else the conversation language, and verify any saved changes.

## Supporting Files

- Adapt the [specification template](assets/spec-template.md) to the work. Keep only useful sections.
- For evidence and handoffs, see [requirements conventions](../_shared/references/requirements.md) if available.
