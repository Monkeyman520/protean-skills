---
name: protean-genesis
description: "Deliver a natural-language goal in the current project, from missing requirements and planning through implementation, testing and acceptance. Choose supervised, agile or sustained goal-driven delivery as requested."
metadata:
  type: orchestrator
---

# Goal

Deliver the requested outcome by the shortest reliable route. A proposal, a plan and a verified change are different endpoints.

## Inputs

Start with the user's goal and current project. No saved plan, initialization or special syntax is required.
Accept existing work, exclusions, an endpoint, decision level, delivery mode and budget.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized flow. A clear request to execute this predefined flow covers only necessary named children under this repository's `skills/`.
Advice and planning stop before execution. For ambiguous or custom routes, show steps and effects and wait for approval.
Never infer Git writes, publication, irreversible operations, new environments, or Skill management. Preserve user work and all explicit gates.

## Workflow

Choose [decision level and delivery mode](references/modes.md) independently. Default to `balanced` and `auto`. Briefly explain the approach and endpoint. Check for required pauses before each phase, including discovery. If a hard limit cannot be enforced, agree on a measurable alternative before proceeding.

Use permitted facts about behavior, contracts, local edits and available checks. Define observable success, exclusions, protected properties, paths, effects, checkpoints and budget. Ask only about material gaps the project cannot settle. Recommend a default without inventing a product decision. Keep progress in context unless saving is authorized.

Follow [routing](references/routing.md) by missing result, not a fixed pipeline. Give each child the bounded goal, current version, permissions, exclusions, required checks and remaining limits. Reconcile its actual result before continuing.

- Unsettled requirements: use `protean-refine` only for consequential gaps.
- Breakthrough design: ask `protean-wish` for a proposal before choosing the method. Do not preload past recommendations when independent reasoning matters.
- Planning: reuse adequate current plans. For a small change outline the approach and check; otherwise use `protean-planning` for missing steps, dependencies and validation. Stop at advice or plan endpoints. Design approval never grants implementation authority.
- Delivery: assign one bounded unit to `protean-work` for known changes or `protean-alchemy` for experimental optimization. Never assign both the same change or reapply a winner. Inspect actual edits, retained effects and evidence.

In `standard` mode follow dependencies. In `agile` mode prove each usable slice before adapting the next. In `goal` mode compare progress with the starting gap and adjust the method, never the criteria. Pause for renewed approval on material plan changes.

Share [execution limits](../_shared/references/execution.md) across children and retries: default 50 stage visits, at most two extra repairs per failure branch and stop after two consecutive attempts without new evidence or meaningful progress. Stop at the endpoint, a human gate, cancellation, exhaustion or a blocker. Start nothing while waiting. Before resuming reconcile active writers, effects and proof. Timeout does not prove termination.

# Verification

For delivery reuse current equivalent proof, not summaries. Use `protean-test` for missing coverage and checks, `protean-review` for engineering risks and `protean-check` for intent and exclusions. Diagnose failures before any justified, authorized repair. Refresh affected evidence after each change. Use `protean-verify` on the integrated version and required evidence before claiming completion. Return gaps rather than repeating a failed route.

## Outputs

In simple Chinese state once what works, why and how it was checked. Distinguish delivered changes from plans, attempts and unverified claims. Identify material files, risks, stop reason and any next action or decision.
