---
name: protean-genesis
description: "Deliver a natural-language goal in the current project, from missing requirements and planning through implementation, testing and acceptance. Choose how often to pause for decisions and whether to deliver in phases, slices or toward a fixed goal."
metadata:
  type: orchestrator
---

# Goal

Get the user from a stated goal to the agreed endpoint by the shortest reliable route. A proposal, a plan and a verified change are different endpoints.

## Inputs

Start with the user's goal and current project. No saved plan, initialization or special syntax is required.
Accept existing work, exclusions, an endpoint, decision level, delivery mode and budget.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Predefined execution covers only necessary named children from verified collection sources.
Advice and planning stop before execution. For ambiguous or custom routes, show steps and effects and wait for approval.
Never infer Git writes, publication, irreversible operations, new environments, or Skill management. Preserve user work and all explicit gates.

## Workflow

Choose [decision level and delivery mode](references/modes.md) independently. Default to `balanced` and `auto`. Briefly explain the approach and endpoint. Check for required pauses before each phase, including discovery. If a hard limit cannot be enforced, agree on a measurable alternative before proceeding.

Use permitted facts about behavior, contracts, local edits and available checks. Define observable success, exclusions, protected properties, paths, effects, checkpoints and budget. Ask only about material gaps the project cannot settle. Recommend a default without inventing a product decision. Keep progress in context unless saving is authorized.

Apply [orchestration integrity](../_shared/references/orchestration.md) and [routing](references/routing.md). Before core edits, including uncertain impact, secure the route, separate implementer and independent gate owners. Only an explicit user waiver removes its specified obligation. Block if required capabilities are missing.

Carry the goal, snapshot, permissions, exclusions, route, gate owners, independence, evidence and remaining limits across planning, model changes and handoffs. Revalidate before resuming. Load and follow inline definitions. For delegated or native steps verify real binding and execution instead of preloading every child; never simulate a call.

- Unsettled requirements: use `protean-refine` only for consequential gaps.
- Breakthrough design: ask `protean-wish` for a proposal before choosing the method. Do not preload past recommendations when independent reasoning matters.
- Planning: reuse adequate current plans. For a small change outline the approach and check; otherwise use `protean-planning` for missing steps, dependencies and validation. Stop at advice or plan endpoints. Design approval never grants implementation authority.
- Delivery: assign one bounded unit to `protean-work` for known changes or `protean-alchemy` for experimental optimization. Never assign both the same change or reapply a winner. Inspect actual edits, retained effects and evidence.

In `standard` mode follow dependencies. In `agile` mode prove each usable slice before adapting the next. In `goal` mode compare progress with the starting gap and adjust the method, never the criteria. Pause for renewed approval on material plan changes.

Share [execution limits](../_shared/references/execution.md) across children and retries: default 50 stage visits, at most two extra repairs per failure branch and stop after two consecutive attempts without new evidence or meaningful progress. Stop at the endpoint, a human gate, cancellation, exhaustion or a blocker. Start nothing while waiting. Before resuming reconcile active writers, effects and proof. Timeout does not prove termination.

# Verification

For delivery, require applicable `protean-test` evidence, `protean-review` for engineering risk and `protean-check` for intent and exclusions. For core changes assign the latter two to distinct fresh read-only workers on the same snapshot. Reuse equivalent current proof, not summaries. Diagnose before authorized repair and refresh affected checks.

Use `protean-verify` once on the integrated result. For ordinary core delivery default to the eligible non-writing coordinator inline. Require a separate independent verifier for high risk or conflicts. Return gaps rather than repeating a failed route.

## Outputs

In simple Chinese state once what works and why. Include a compact receipt linking steps, methods, actors and results to versioned evidence. Distinguish reuse, skips, waivers, attempts and unverified claims from delivered changes. Identify material files, risks, stop reason and any next decision. When a `.protean/work/<summary>/` folder was used and delivery is verified, suggest a separate user-approved harvest and retirement pass rather than running cleanup automatically.
