---
name: protean-simplify
description: "Audit or simplify code within an agreed boundary while preserving observable behavior and contracts. Reduce the work needed to understand it, not just the line count."
metadata:
  type: atomic
---

# Goal

Make the code easier to understand without changing its observable contract. Fewer lines alone are not an improvement.

## Inputs

Use a named change, file, module, project, or snippet. Identify the current version, requested benefit, allowed paths, preserved behavior, exclusions, and available baseline evidence. Clarify whether a numeric target is mandatory or aspirational.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Use `auto` by default: choose `audit` for advice, inspection, or proposals, and `apply` only for an explicit request to make changes within a known write boundary. Resolve material ambiguity before editing. A request to simplify a pasted snippet does not grant repository access.

Do not fix bugs, change public contracts, redesign ownership, introduce dependencies, migrate data, or weaken tests to make a change look safe. Report these needs separately. No implicit execution or shared record writes.
Before applying a change, follow [orchestration integrity](../_shared/references/orchestration.md). Preserving behavior does not make a critical path non-core. For core or uncertain edits require an authorized coordinated assignment or explicit scoped user waiver; otherwise stop before edits. Return outstanding gates to the owner.

## Workflow

Pin the baseline including local edits and existing failures. Inspect relevant callers, tests and non-obvious branches; consult history only when useful and authorized. Prefer a passing baseline. Identify what an observer could notice: outputs, errors, order, side effects, compatibility, cleanup and operational constraints.

Select [simplifications](references/simplification-patterns.md) by what readers or callers no longer need to track. Skip uncertain candidates. In audit mode or without a safe basis for comparison, propose changes and checks only.

When authorized, apply one coherent transformation at a time. Preserve others' work. Do not move complexity elsewhere, obscure intent with shorthand or force deletions to meet a quota.

# Verification

Inspect the actual diff and [compare behavior](references/behavior-preservation.md) with equivalent permitted checks, including relevant failure paths. Invalidate affected proof after further edits. Return missing specialist work to the owner.

On regression stop and report affected paths and the last known good result. Undo only your isolated edit when safe and authorized. Never reset the workspace. Stop at the requested benefit, a gate or budget limit, when no safe improvement remains or after two attempts without progress.

## Outputs

In simple Chinese give the mode, proposed or actual change, concrete benefit and retained safeguards once. Identify paths, checks performed, skipped candidates and risks. An audit is not proof of a safe edit. Pass an applied change only with the requested benefit and current behavior evidence. Flag unmet mandatory thresholds and missing proof. See [quality conventions](../_shared/references/quality.md) for handoffs.
