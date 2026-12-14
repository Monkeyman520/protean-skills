---
name: protean-handoff
description: "Summarize the current work for a session or agent change when the user requests a handoff."
metadata:
  type: atomic
---

# Prepare a handoff

## Inputs

Current goal, available session evidence, and optional work directory or output preference: summary only, save only, or both.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Return a summary inline by default, even when the work directory is obvious. Save `handoff.md` only with explicit handoff write authority, including an already approved save step. Honor save-only or both when requested. Never create a work directory implicitly or change `AGENTS.md`.

## Workflow

1. Match the goal to `.protean/work/<summary>/` or the specified project-local directory. If the work directory cannot be listed or located from known paths, state that limit instead of guessing directory names. If saving was requested but the destination is missing or ambiguous, ask before writing. Reject paths that escape the project.
2. Compare the conversation, existing notes, files, and Git status or diff where available. Separate completed, in-progress, and remaining work. Identify uncommitted changes without assuming authorship.
3. Capture relevant decisions, limits, blockers, failed attempts and causes if known, checks and results, and one concrete next action. Mark unverified items. Past permissions are not transferable.
4. Link to authoritative files rather than copying plans, secrets, or transcripts. Omit empty sections. Use the project's document language, otherwise the conversation language.
5. If saving, preserve user-authored content, ask about conflicts, and update only changed handoff details. Recheck the saved note against available evidence and verify its links.

## Outputs

Use simple Chinese for the requested summary or a brief save receipt. Identify the next action, any limits on verification, and the saved path if written. If saving fails, say so and provide the handoff inline.

## Supporting Files

- If available, consult [knowledge conventions](../_shared/references/knowledge.md) for project layout and ownership. This Skill also works without that reference.
