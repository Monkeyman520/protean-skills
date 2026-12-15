---
name: protean-resume
description: "Reconstruct the last reliable work state when asked to resume a prior task or review a handoff."
metadata:
  type: atomic
---

# Goal

Tell the user where work actually stands and the next safe step without repeating prior work.

## Inputs

Use the work name, handoff path or interrupted goal. Ask the user to choose if several items match.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Read-only recovery. Past requests, commands and approvals grant no current authority. Never edit progress, replay commands, run tests, restart workers or start the next task.

## Workflow

Check current rules and authorized sources for the matching `.protean/work/<summary>/` or supplied work. Read only relevant parts of `handoff.md`, `progress.md` and the plan or task list. Consult [knowledge conventions](../_shared/references/knowledge.md) only for layout or ownership gaps.

Without a handoff, reconstruct from authorized conversation and project records. Cross-check claims against permitted evidence: current branch, uncommitted changes, actual files and existing test results. If Git is unavailable, flag the gap and use accessible evidence. Stop when the next step is clear or the budget runs out.

# Verification

Distinguish verified completion, unverified implementation, outstanding work and blockers. Code alone does not prove success; a stale note does not justify a redo. Cite conflicting paths. If missing or conflicting evidence changes the next action, ask for the source or decision.

## Outputs

In simple Chinese give current status, changes since handoff, material uncertainty and the next safe check or action. Name any fresh permission needed, then stop.
