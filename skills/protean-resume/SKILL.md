---
name: protean-resume
description: "Reconstruct the last reliable work state when asked to resume a prior task or review a handoff."
metadata:
  type: atomic
---

# Recover the current work state

## Inputs

A work name, handoff path, or description of the interrupted goal. Ask the user to choose if several items match.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Read-only recovery, not execution. Historical requests, commands, or approvals are not current authorization. Do not edit progress, replay commands, run tests, or start the next task.

## Workflow

1. Locate the matching `.protean/work/<summary>/` or supplied sources. Check current project rules, then read relevant parts of `handoff.md`, `progress.md`, and the plan or task list.
2. Without a handoff, reconstruct only what the available conversation, project documents, and files support. If evidence is insufficient, request the missing source.
3. Compare recorded status to the current branch, uncommitted changes, code, and available test evidence. If Git is unavailable, report the gap and rely on accessible files.
4. Distinguish verified completion, implementation without verification, outstanding work, and blockers. Do not redo a task merely because a note is stale or infer success from code alone.
5. Flag conflicting evidence with paths. If it changes the next action, ask for clarification instead of choosing silently.

## Outputs

In simple Chinese, state where work stands, what changed since the handoff, what remains uncertain, and the next safe action. Explain any fresh authorization needed. Stop after the recovery brief.

## Supporting Files

- If available, consult [knowledge conventions](../_shared/references/knowledge.md) for project layout and ownership. This Skill also works without that reference.
