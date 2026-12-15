---
name: protean-genesis
description: "Deliver a natural-language goal in the current project, from missing requirements and planning through implementation, testing and acceptance. Choose supervised, agile or sustained goal-driven delivery as requested."
metadata:
  type: orchestrator
---

# Genesis: deliver a goal from one request

## Inputs

Start with the user's goal and current project. No saved plan, initialization or special syntax is required.
Accept existing work, exclusions, an endpoint, decision level, delivery mode and budget.

## Scope

Run only on explicit request or as a named step in an authorized flow. A clear request to execute this predefined flow covers only necessary named children under this repository's `skills/`.
Advice and planning stop before execution. For ambiguous or custom routes, show steps and effects and wait for approval.
Never infer Git writes, publication, irreversible operations, new environments, or Skill management. Preserve user work and all explicit gates.

## Workflow

### Define done

1. Select [decision level and delivery mode](references/modes.md) independently. Default to `balanced` and `auto`. State the chosen approach and endpoint briefly. Check for a required pause before each phase, including discovery.
2. Inspect current behavior, contracts, local changes and available checks. Resolve facts before asking. Use `protean-refine` only for missing requirements that affect the outcome.
3. Express success as observable results, required checks and exclusions. Recommend a default for each material gap and ask only what the project cannot answer. Never invent a product decision.
4. Set allowed effects, paths, checkpoints and remaining budget. Keep progress in context unless saving is authorized.

### Choose the shortest route

5. For a breakthrough design question use `protean-wish` in proposal mode before settling the approach. When independent reasoning matters, do not preload past recommendations into that step.
6. Follow [routing](references/routing.md). Reuse adequate current plans. For a small change give a short approach and check; otherwise use `protean-planning` for missing steps, dependencies and validation.
7. Respect the selected approval point. A plan-only request ends here. Do not confuse design approval with authorization to implement.
8. Hand one bounded unit to `protean-work` for delivery or `protean-alchemy` for measured optimization. Never assign the same change to both. Reconcile actual edits and evidence before continuing.

### Verify and adapt

9. Use `protean-test` for missing coverage and checks, `protean-review` for engineering risks and `protean-check` for intent and exclusions. Reuse current equivalent results, not unsupported summaries.
10. On failure identify the cause and route only a justified repair within existing permissions. Recheck affected behavior after every change.
11. In agile or goal mode, compare the result with the remaining criteria. Adapt the next unit or method within the agreed limits. Never move the goalposts.
12. Use `protean-verify` on the integrated version and required evidence before claiming completion. Return unresolved gaps rather than repeating a failed route blindly.

### Stop safely

Share [execution limits](../_shared/references/execution.md) across nested calls: by default 50 stage visits, at most two extra repairs per failure branch, and stop after two consecutive attempts without new evidence or meaningful progress.
Stop at the requested endpoint, a human gate, cancellation, exhausted budget, or a blocker. Do not start more work while waiting.
Reconcile active writers, outstanding effects and current proof before resuming. Never treat a timeout as proof a worker stopped.

## Outputs

In simple Chinese, say what works now, why, and how it was checked. Distinguish delivered changes from plans, attempts and unverified claims.
Report material files, remaining risks, stop reason and the next action or decision, if any.
