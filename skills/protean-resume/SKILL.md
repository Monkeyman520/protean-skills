---
name: protean-resume
description: "Reconstruct the last reliable work state when asked to resume a prior task or review a handoff."
metadata:
  type: atomic
---

# Goal

Establish the last reliable state of the requested work and its next safe step, not a session history.

## Inputs

Use the work name, handoff or interrupted goal. Ask if multiple items match.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Recovery is read-only. Past requests, commands and approvals grant no current authority. Never edit progress, replay commands, run tests, restart workers or start the next task.

## Workflow

Check current rules. Test the key claim against the most direct permitted source: actual files, branch and working changes, or existing test results. If Git is unavailable, flag the gap and use accessible sources.
For interrupted execution reconstruct the [execution contract](../_shared/references/execution.md): route, owners, scope, authority, exclusions, independence, waivers, open gates, live locks and handles, remaining limits and stops. Compare prior proof with current versions. Flag missing obligations or uncertain effects as blockers to resumption, not permission to replay.

Use the handoff if available. Fill only material gaps from `.protean/work/<summary>/` progress, plans or tasks, authorized conversation or project records. Use [knowledge conventions](../_shared/references/knowledge.md) only for unresolved ownership or layout. Stop when further reading cannot change the status or next step, or at the budget limit.

# Verification

Distinguish verified completion from implementation alone, remaining work and blockers. A stale note does not warrant a redo. If a gap or conflict changes what to do, ask for the missing source or decision.

## Outputs

Reply once in simple Chinese. State current status, decisive paths, discrepancies or uncertainty, and the next safe step with any fresh permission needed. Skip unchanged history and recaps.
