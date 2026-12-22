---
name: protean-review
description: "Review a change, snapshot, or code area for concrete defects and engineering risks. Return evidence, actionable findings, and coverage limits without editing the subject."
metadata:
  type: atomic
---

# Goal

Help the owner prevent consequential defects. Prioritize concrete failure paths over preferences, formatting or finding counts.

## Inputs

Pin target and baseline: `working-tree` including relevant untracked files, `staged` (index only), `commit`, `range`, `branch`, `files`, `module`, `project` or `custom`. In `auto` use the requested change or packet. Clarify material ambiguity. Account for edits, generated and third-party files, standards, required perspectives and independence. Do not assume a remote upstream branch exists; ask for the baseline if none is available.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Read-only: no other Skill calls, Skill management, fixes, commits, publication, shared writes, risk acceptance or overall requirements verdict. Confirm authority before running checks or sharing material. Never send private data to an unapproved provider.

## Workflow

Scope by risk: `quick` for direct risks, `focused` for affected callers, `deep` for high-impact interactions or `custom` as agreed. Consult [review lenses](references/review-lenses.md) only for coverage gaps and [effort guidance](../_shared/references/wish-driven.md) only for unclear limits. Stop at scope, a gate, exhaustion or two attempts without progress.

For a core delivery gate follow [orchestration integrity](../_shared/references/orchestration.md): require a fresh read-only reviewer distinct from writer and intent checker. Bind observations to the reviewer and snapshot. Otherwise self-review is allowed unless risk or assurance calls for [independent, parallel or cross-model review](references/independent-review.md). Only an authorized owner may delegate observations. Workers never delegate. Disclose serial fallback; block if required independence, model diversity or concurrency is unavailable.

# Verification

Trace trigger to impact against contracts, callers, tests and standards. Check guards and counterevidence. Verify worker claims on the same snapshot; recheck or flag stale claims. Separate new, existing and uncertain origins. Merge shared causes, preserving distinct effects and dissent.

Assess severity, confidence and disposition separately. Use [assessment rules](references/finding-assessment.md) for unclear ratings. Check deferrals against fresh evidence and reopening conditions; they never prove a fix or waive a gate.

Pass a gate only with required coverage, independence, current proof and no open blockers. No findings in inspected code says nothing about unread code.

## Outputs

Lead in simple Chinese with blockers and next action. Report each finding once: location, trigger, expected vs. actual behavior, evidence, impact, remedy and check. Summarize target, baseline, strategy, checks, gaps and remaining risks once. Omit process logs unless requested.

Return to the owner. For tracked findings only, use the [template](assets/finding-template.md) and [quality conventions](../_shared/references/quality.md).
