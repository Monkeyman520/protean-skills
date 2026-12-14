---
name: protean-review
description: "Review a change, snapshot, or code area for concrete defects and engineering risks. Return evidence, actionable findings, and coverage limits without editing the subject."
metadata:
  type: atomic
---

# Review implementation quality

## Inputs

Accept a diff, commit, range, branch, working copy, files, module, or project. Identify the target, comparison baseline when relevant, project standards, required perspectives, independence, and limits. Default to `auto` for scope, depth, and review strategy.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Read-only review. Do not repair, publish comments, accept risk, or decide overall requirements compliance. Inspect only relevant context beyond the target. Respect exclusions and confirm authority before executing checks or sharing material.

Independent workers may contribute read-only observations to this one review only with delegation authority. Never start workers from a worker or send private material to an unapproved provider.

## Workflow

### Pin the subject

1. Resolve `working-tree` (including relevant untracked files), `staged` (index only), `commit`, `range`, `branch`, `files`, `module`, `project`, or `custom`. In `auto` use the requested change or assigned packet. Ask if different targets or baselines would change the verdict.
2. Capture the actual snapshot, comparison point, local edits, and treatment of generated or third-party files. Do not assume an unavailable upstream or mix later edits into the same review.
3. Choose `quick` for direct risks, `focused` for ordinary changes and affected callers, `deep` for high-impact interactions, or `custom` for agreed coverage. Select applicable [review lenses](references/review-lenses.md) rather than running a fixed checklist.

### Investigate and reconcile

4. Use `self`, `independent`, `parallel`, or `cross-model` according to risk and authority. Apply [independent review rules](references/independent-review.md) for separate contexts. Disclose serial fallback; stop if required parallelism or independence is unavailable.
5. Compare changed behavior with contracts, callers, tests, and applicable standards. Trace a concrete trigger through the implementation to an observable impact. Look for guards or contrary evidence before retaining a concern.
6. Distinguish introduced defects from pre-existing issues and uncertain attribution. Separate confirmed findings from hypotheses, preferences, and automated formatting. Never infer coverage of unread code.
7. Recheck worker claims against the same snapshot. Merge shared causes, preserve disagreements and distinct effects, and assess [severity, confidence, and disposition](references/finding-assessment.md) separately.
8. Stop at the agreed boundary, an unmet gate, exhausted budget, or two attempts without progress. On drift, recheck affected findings or mark them stale. A completed report does not clear unresolved blockers.

## Outputs

Lead in simple Chinese with confirmed blockers and required follow-up. For each material finding give location, evidence, impact, suggested action, and verification. Include baseline, target, actual strategy, checks performed, partial or unread scope, and residual uncertainty.

Return a passing gate only for the required coverage and independence with no outstanding blockers or missing required proof. With no findings, qualify the conclusion by what was inspected. Return results to the owner; do not update shared records.

## Supporting Files

- For tracked findings, adapt the [finding template](assets/finding-template.md).
- For finding status and handoffs, see [quality conventions](../_shared/references/quality.md) if available.
