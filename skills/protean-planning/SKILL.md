---
name: protean-planning
description: "Coordinate implementation planning, task decomposition, and scheduling from a clear goal or existing artifacts. Stop before execution."
metadata:
  type: orchestrator
---

# Coordinate a delivery plan

## Inputs

A goal from conversation, spec, existing plan, task set, or schedule. Accept a requested endpoint, planning depth, persistence limits, and scheduling preferences. No initialization or preset artifact is required.

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Advice is not authorization to run a workflow. A clear request to run this predefined flow delegates only relevant steps below. For an ambiguous or custom flow, show steps and wait for approval.

Use only the named Skills under this repository's `skills/`. No implementation, execution workers, registration, Skill management, commits, or publication. Approval of a plan is not execution authority.

## Workflow

### Select the endpoint

1. Establish the goal, acceptance criteria, exclusions, and permissions. Reuse existing sources after checking current intent and evidence. Ask about unclear ownership or material gaps.
2. Default to complete logical planning: cover how to deliver, task boundaries, order, concurrency, and verification. A narrower request wins. Pick depth using `auto` unless specified:
   - `light`: explain a small reversible change and its checks in a short brief.
   - `standard`: plan outcomes, dependencies, safe groups, and acceptance checks.
   - `complex`: include explicit contracts, shared resources, checkpoints, and recovery.
3. Use the smallest route that fulfills the request. A single task needs no artificial subdivision. Do not force a file for each concept.

### Route by missing output

| Need | Allowed step |
| --- | --- |
| Existing project facts | `protean-context` |
| A material technical evidence gap | `protean-research` |
| Local user decision | `protean-clarify` |
| Compare consequential options | `protean-decide` |
| Implementation approach | `protean-plan` |
| Verifiable task definitions | `protean-slice` |
| Ordering or schedule validation | `protean-schedule` |
| Explicitly authorized durable knowledge | `protean-record` |

4. Pass the smallest useful handoff: source, outcome, settled constraints, checks, unresolved choices, allowed paths, and write limits. Require each step to return its result here. Never pass a proposal as a decision.
5. Assign one dispatch owner for a broad investigation: this coordinator or the research step, never both. Workers return evidence without further delegation. As owner, use authorized read-only subagents on distinct questions, then equivalent independent workers if needed. No shared writes. Disclose sequential fallback; stop if mandatory parallelism is unavailable. One coordinator reconciles findings.
6. Reconcile task coverage before scheduling. Use barrier by default. Preserve user constraints and stable IDs. Reject circular dependencies, stale schedules, or unresolved conflicts as execution-ready output.
7. If a child is missing, disclose it. Substitute only reliable, permitted methods; stop if a required capability or evidence is unavailable. Retry a failed step at most once after a material change.

### Verify and stop

Check each material criterion against an approach, owner, and proposed check. Report outstanding decisions and affected downstream artifacts. When the problem itself changes, stop the affected branch and recommend returning to requirements discussion.

Default to chat. Only save named, approved artifacts in the matching `.protean/work/<summary>/`. Assign one writer per file, preserve project language and unrelated content, and read back saved results. Keep runtime state out of planning files.

## Outputs

In simple Chinese, lead with the approach and readiness. Show the execution order, parallel limits, checks, and blockers proportional to the request. Separate planned checks from observed evidence. Report what was reused, changed, saved, or left pending. Stop at the selected endpoint.

## Supporting Files

- For alternate starting points, recovery, or specialist handoffs, follow [routing guidance](references/routing.md).
- For artifact ownership and handoffs, see [planning conventions](../_shared/references/planning.md) if available.
