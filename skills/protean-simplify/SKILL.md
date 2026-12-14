---
name: protean-simplify
description: "Audit or simplify code within an agreed boundary while preserving observable behavior and contracts. Reduce the work needed to understand it, not just the line count."
metadata:
  type: atomic
---

# Simplify without changing behavior

## Inputs

Use a named change, file, module, project, or snippet. Identify the current version, requested benefit, allowed paths, preserved behavior, exclusions, and available baseline evidence. Clarify whether a numeric target is mandatory or aspirational.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Use `auto` by default: choose `audit` for advice, inspection, or proposals, and `apply` only for an explicit request to make changes within a known write boundary. Resolve material ambiguity before editing. A request to simplify a pasted snippet does not grant repository access.

Do not fix bugs, change public contracts, redesign ownership, introduce dependencies, migrate data, or weaken tests to make a change look safe. Report these needs separately. No implicit execution or shared record writes.

## Workflow

### Understand before editing

1. Pin the baseline, including local modifications. Inspect relevant callers, tests, history when useful, and the reason for each non-obvious branch. Preserve other contributors' work.
2. Identify the observable contract: outputs, errors, ordering, side effects, compatibility, cleanup, and relevant operational constraints. Prefer existing evidence from a passing baseline. If preservation cannot be assessed safely, return proposals only.
3. Evaluate [simplification candidates](references/simplification-patterns.md). Explain the concept, duplicate state, or caller obligation that would disappear and why the remaining code is clearer.
4. In audit mode, report candidates, retained safeguards, risks, and checks needed. Stop without edits or claims that proposed changes were verified.

### Apply only authorized changes

5. Make one small coherent transformation at a time. Do not relocate complexity or replace clear code with clever shorthand. Skip a candidate if its purpose or reach is uncertain.
6. Compare the actual change and [check behavior preservation](references/behavior-preservation.md) using permitted direct checks. Honor the caller's exclusions and budget. Return missing specialist checks to the owner.
7. On a regression, stop and report the affected paths and last known good result. Undo only your own isolated edit when safe and authorized; never reset the workspace. After further edits, invalidate affected evidence.
8. Stop when the requested benefit is achieved, no safe improvement remains, a gate is unmet, or two attempts make no progress. Do not force deletions to meet a quota.

## Outputs

Lead in simple Chinese with the mode, proposed or actual changes, and concrete reduction in understanding cost. State affected paths, preserved contracts, checks actually performed, skipped candidates, and remaining risks.

For applied changes require both the requested benefit and current behavior evidence before passing. Report an unmet mandatory threshold or unverified preservation explicitly. A useful audit or a shorter file is not proof of a safe edit.

## Supporting Files

- For finding status and handoffs, see [quality conventions](../_shared/references/quality.md) if available.
