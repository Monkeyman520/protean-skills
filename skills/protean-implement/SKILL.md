---
name: protean-implement
description: "Implement one authorized outcome from a request, plan step, or worker packet, then report the actual changes and targeted evidence."
metadata:
  type: atomic
---

# Complete one work unit

## Inputs

One bounded goal, source or task ID, allowed changes, exclusions, acceptance conditions, and applicable checks. A conversation is enough. For delegated work, keep the run, wave, task, and attempt identity.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Act as a single worker. Do not dispatch workers, edit coordinator records, or expand the assignment. Respect the caller's stage limits. A request for a plan or advice alone does not authorize changes.

## Workflow

1. Establish the intended result, workspace, allowed effects, and evidence needed. Ask or return a blocker for conflicting requirements, missing authority, or an unclear target.
2. Inspect only necessary sources, current state, existing changes, and local conventions. On resumption, distinguish completed effects from remaining work. Preserve unrelated edits and never reset a workspace to get a clean start.
3. Make the smallest coherent change. Include tests or documentation when part of the assignment. For non-code work, create the requested deliverable, not a new process around it.
4. If the work needs a different contract, new write target, shared resource, or another owner's area, stop before crossing the boundary. Report the dependency and any partial result.
5. Inspect the actual change, including new files. When permitted, run focused verification against the acceptance conditions, such as relevant unit tests, compilation, or a direct artifact check. Do not start a full QA cycle or run excluded checks.
6. Distinguish a new defect from a baseline failure or unavailable prerequisite. Retry only within the caller's budget and authority, never repeat uncertain side effects. Return control after this unit.

## Outputs

Lead in simple Chinese with what changed or what stopped progress. Include scope, paths, actual checks and outcomes, omitted checks, risks, and the next decision.

For a worker packet, return its identity and one result: `passed` with sufficient evidence, `failed` for a demonstrated failure, `blocked` for an unmet prerequisite, `unverified` for missing proof, `waiting` for a decision, or `cancelled` after confirmed cancellation. Do not declare the overall run complete.

## Supporting Files

- For authority, state, and handoffs, see [execution conventions](../_shared/references/execution.md) if available.
