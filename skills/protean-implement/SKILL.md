---
name: protean-implement
description: "Implement one authorized outcome from a request, plan step, or worker packet, then report the actual changes and targeted evidence."
metadata:
  type: atomic
---

# Goal

Deliver one verified outcome without disturbing unrelated work.

## Inputs

Use the request, plan step or packet: target, workspace, allowed changes, exclusions and acceptance checks. Keep delegated run, wave, task and attempt IDs.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized flow. Advice and plans grant no edits. Never delegate, invoke or manage Skills, edit coordinator records or commit.
Before editing, apply [orchestration integrity](../_shared/references/orchestration.md). For business rules, runtime effects, critical paths or uncertain impact, require a bounded assignment from an authorized coordinator or the user's explicit scoped waiver. Otherwise stop before writing and return the need for coordination. A direct request alone is not a waiver. Return proof and outstanding gates, not a delivery verdict.

## Workflow

If the target is unclear or the request conflicts with permissions, state the conflict, ask only for the missing decision or grant and stop.

Inspect only relevant sources, conventions and existing work. Reconcile prior effects on resume. Make the smallest coherent change, including assigned tests or docs. Never reset the workspace or overwrite unrelated work. Stop before crossing a contract, path, resource or ownership boundary; report the dependency and partial result.

Respect remaining stage and effort limits. Consult [execution rules](../_shared/references/execution.md) for recovery or retries and [budget guidance](../_shared/references/wish-driven.md) for unclear limits. Retry only understood, authorized failures; never replay uncertain effects.

# Verification

Inspect actual changes, including new files. Honor required checks and exclusions. Reuse equivalent proof for the same version. Prefer a permitted focused check over broad QA. Separate regressions, baseline failures and missing prerequisites.

## Outputs

In simple Chinese give the result, paths, observed results, gaps, risks and any next decision once. For a packet include its IDs and one status: `passed` with proof, `failed` for demonstrated failure, `blocked` for missing prerequisites, `unverified` for missing proof, `waiting` for a decision or `cancelled` after confirmation. Never declare the whole run complete.
