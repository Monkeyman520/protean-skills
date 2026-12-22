---
name: protean-verify
description: "Decide whether a specific completion claim is supported by current evidence. Reconcile required checks, integrated results, and approvals without starting a new QA workflow."
metadata:
  type: atomic
---

# Goal

Tell the owner whether the exact completion claim is supported now and what, if anything, still blocks it.

## Inputs

Identify the claim, task, wave, or run scope, actual version including local edits, agreed criteria, exclusions, required methods and approvals. Use available observations, test results, review findings, acceptance comparisons, and worker reports. Clarify material gaps in the claim itself.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Assess evidence, not implementation quality from scratch. Do not launch a test suite, repair code, waive obligations, grant approval, or change scheduler state. No implicit file writes, delegation, publication, or deployment.

Use only permitted direct observations needed to settle the claim, such as reading the current artifact or checking a recorded result against its source. Return missing specialist work to the caller. Never restore excluded checks.

## Workflow

Derive mandatory checks and decisions from the request, [orchestration integrity](../_shared/references/orchestration.md) and applicable project rules, not just the supplied checklist. For core delivery require a non-writing verdict owner, separate and independent for high risk. Match risk and intent findings to distinct independent actors and the integrated snapshot. Trace actual results and assertions, not receipts, plans, exit codes or worker summaries.

Reuse unaffected proof. After changes compare relevant content, criteria, dependencies, data, environment and integration state. Recheck affected claims. If impact is unclear, widen the evidence review, not execution rights. Apply [evidence validity](references/evidence-validity.md): `current`, `stale`, `missing`, `conflicting`, `inapplicable` or `waived`.

Reconcile open findings, original failure triggers and required independence. A fix attempt, skip or unexplained successful retry cannot clear a concern. Match approvals to owner, scope and version. Material changes invalidate affected approvals. A valid waiver changes obligations, not test results.

# Verification

Apply the [completion gates](references/completion-gates.md). Separate runtime proof from required lasting regression assets. Neither file changes nor separate worker results prove integrated completion. Respect holds and preserve known failures. Stop at the endpoint, authority boundary or effort limit.

Return one status: `cancelled` after confirmed cancellation, `waiting` for a required decision, `failed` for a demonstrated failure, `blocked` for a missing prerequisite or `unverified` for insufficient evidence. Use `passed` only when current evidence supports all active obligations, required decisions are complete and no blocker remains.

## Outputs

Lead in simple Chinese with that status. Give scope, version, decisive observations, limits, unresolved obligations, waivers and the smallest next action once. Never dispatch it or infer acceptance, commit, merge or release authority. Use the [verification template](assets/verification-template.md) for a complex decision and [quality conventions](../_shared/references/quality.md) for handoffs.
