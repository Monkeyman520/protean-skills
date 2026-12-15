---
name: protean-review
description: "Review a change, snapshot, or code area for concrete defects and engineering risks. Return evidence, actionable findings, and coverage limits without editing the subject."
metadata:
  type: atomic
---

# Goal

Help the owner prevent consequential defects. Prioritize concrete failure paths over preferences, formatting or finding counts.

## Inputs

Pin the requested snapshot and comparison point: `working-tree` including relevant untracked files, `staged` (index only), `commit`, `range`, `branch`, `files`, `module`, `project` or `custom`. In `auto` use the requested change or assigned packet. Clarify material ambiguity. Account for local edits, generated files, third-party code, standards, required perspectives and independence. Never assume an unavailable upstream.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized flow. Read-only: no other Skill calls, Skill management, fixes, commits, publication, shared writes, risk acceptance or overall requirements verdict. Confirm authority before running checks or sharing material. Never send private data to an unapproved provider.

## Workflow

Select [review lenses](references/review-lenses.md) by likely harm within the [effort limit](../_shared/references/wish-driven.md): `quick` for direct risks, `focused` for affected callers, `deep` for high-impact interactions or `custom` for agreed coverage. Inspect only relevant context. Stop at scope, a gate, exhaustion or two attempts without progress. If a prior finding was deferred, check its reopening condition against fresh evidence. Do not count a deferral as a fix or waived gate.

Use self-review unless risk or required assurance warrants [independent, parallel or cross-model review](references/independent-review.md). Only an authorized owner may delegate read-only observations. Workers never delegate. Disclose serial fallback; stop if required independence, model diversity or concurrency is unavailable.

# Verification

Trace trigger to impact against contracts, callers, tests and standards. Check guards and counterevidence. Verify worker claims on the same snapshot; on drift recheck or mark stale. Separate new defects, pre-existing issues and uncertain attribution. Merge shared causes without losing disagreements or distinct effects. Assess [severity, confidence and disposition](references/finding-assessment.md) separately.

Pass a gate only with required coverage, independence, current proof and no open blockers. No findings in inspected code says nothing about unread code.

## Outputs

Lead in simple Chinese with blockers and follow-up. Give each finding's location, evidence, impact, remedy and check. State baseline, target, actual strategy, checks, unread scope and residual risk. Return to the owner; use the [finding template](assets/finding-template.md) and [quality conventions](../_shared/references/quality.md) for tracked findings.
