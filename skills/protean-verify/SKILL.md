---
name: protean-verify
description: "Decide whether a specific completion claim is supported by current evidence. Reconcile required checks, integrated results, and approvals without starting a new QA workflow."
metadata:
  type: atomic
---

# Verify a completion claim

## Inputs

Identify the claim, task, wave, or run scope, actual version including local edits, agreed criteria, exclusions, required methods and approvals. Use available observations, test results, review findings, acceptance comparisons, and worker reports. Clarify material gaps in the claim itself.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Assess evidence, not implementation quality from scratch. Do not launch a test suite, repair code, waive obligations, grant approval, or change scheduler state. No implicit file writes, delegation, publication, or deployment.

Use only permitted direct observations needed to settle the claim, such as reading the current artifact or checking a recorded result against its source. Return missing specialist work to the caller. Never restore excluded checks.

## Workflow

### Identify what must be proven

1. State the exact outcome and version. Separate mandatory checks, human decisions, and optional improvements. Do not require every possible quality step.
2. Map each required claim to an observable result and its source. Check actual outputs and relevant assertions, not just labels, exit codes, or worker summaries. A plan is not a result.

### Establish applicability

3. Compare target content, acceptance rules, dependencies, data, environment, and integration state. Apply [evidence validity](references/evidence-validity.md): `current`, `stale`, `missing`, `conflicting`, `inapplicable`, or `waived`. Only current supporting evidence proves an active obligation.
4. Preserve unaffected proof. Recheck affected claims after edits, integration, fixes, or changed inputs. If impact is unclear, widen the evidence review, not execution authority.
5. Reconcile open findings, original failure triggers, and required independence. An attempted fix, a skipped case, or an unexplained successful retry does not resolve a required concern.
6. Match each required approval to its owner, scope, and current version. Material changes invalidate affected approvals. A valid waiver changes the obligation; it does not establish a pass for the omitted check.

### Decide and stop

7. Apply the [completion gates](references/completion-gates.md) to the scoped claim. Do not infer integrated success from separate worker results or global completion from a task.
8. Stop at the requested boundary, missing authority, or exhausted budget. Return a decision and the smallest remaining action; never dispatch it yourself.

## Outputs

Lead in simple Chinese with one worker result: `passed` only with sufficient current proof, `failed` for demonstrated failure, `blocked` for missing prerequisites, `unverified` for inadequate proof, `waiting` for a required decision, or `cancelled` after confirmed cancellation.

State scope, version, decisive observations, limitations, unresolved obligations, and any waivers. Report other relevant failures even during a hold. Send the result to the owner; it does not authorize acceptance, commit, merge, or release.

## Supporting Files

- For a multi-gate decision, adapt the [verification template](assets/verification-template.md).
- For finding status and handoffs, see [quality conventions](../_shared/references/quality.md) if available.
