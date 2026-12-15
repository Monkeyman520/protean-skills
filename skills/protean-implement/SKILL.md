---
name: protean-implement
description: "Implement one authorized outcome from a request, plan step, or worker packet, then report the actual changes and targeted evidence."
metadata:
  type: atomic
---

# Goal

Deliver one authorized outcome that meets the acceptance conditions without disturbing unrelated work. A completed edit alone is not success.

## Inputs

Use the request, plan step or worker packet, workspace, allowed changes, exclusions and required checks. Keep delegated run, wave, task and attempt IDs. Ask or return a blocker for conflicting requirements, missing authority or an unclear target.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized flow. Advice or planning grants no edits. As one worker, never dispatch workers, invoke or manage Skills, edit coordinator records, or commit.

## Workflow

Inspect relevant sources, conventions and existing changes. On resume, reconcile previous effects before continuing. Choose the smallest coherent change, including tests or documentation when assigned. Never reset the workspace or overwrite unrelated work.

Respect [execution limits](../_shared/references/execution.md) and the caller's [remaining budget](../_shared/references/wish-driven.md). Stop if the work requires a different contract, new write target, unapproved shared resource or another owner's area. Report the dependency and partial result. Retry only understood, authorized failures; never repeat uncertain effects. Return after this unit.

# Verification

Inspect actual changes including new files. Where permitted, choose a focused check that distinguishes the requested behavior from the original gap. Respect required checks and exclusions; do not launch broad QA. Separate regressions from baseline failures and missing prerequisites.

## Outputs

Lead in simple Chinese with the result, paths, checks and observations, omissions, risks and next decision. For delegated work return the packet identity and one status: `passed` with proof, `failed` for demonstrated failure, `blocked` for missing prerequisites, `unverified` for missing proof, `waiting` for a decision or `cancelled` after confirmation. Never declare the whole run complete.
