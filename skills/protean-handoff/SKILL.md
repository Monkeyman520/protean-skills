---
name: protean-handoff
description: "Summarize the current work for a session or agent change when the user requests a handoff."
metadata:
  type: atomic
---

# Goal

Give the next person enough reliable context to take one safe next step without replaying the session.

## Inputs

Current goal, available session evidence, and optional work directory or output preference: summary only, save only, or both.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Return a summary inline by default, even when the work directory is obvious. Save `handoff.md` only with explicit handoff write authority, including an already approved save step. Honor save-only or both when requested. Never create a work directory implicitly or change `AGENTS.md`.

## Workflow

Reuse confirmed facts. Resolve material gaps or drift against permitted notes, files and Git status or diff within budget. Distinguish completed, ongoing and remaining work. Flag uncommitted changes without assuming authorship.

Capture decisions, constraints, blockers, failed attempts and known causes, actual checks and results relevant to resuming. Link authoritative files instead of copying plans. Omit empty sections, secrets and transcripts. Past permission does not transfer.
For execution in progress carry the [execution contract](../_shared/references/execution.md) across model or session changes: route, owners, pending gates, independence, waivers, versioned proof, live handles and locks, remaining limits and stops. Mark gaps rather than assuming completion.

Only for relevant notes or saving, match the goal to `.protean/work/<summary>/` or the specified project-local directory. Consult [knowledge conventions](../_shared/references/knowledge.md) if layout or ownership is unclear. Disclose listing or location limits; never guess or escape the project. Ask before writing to a missing, ambiguous or conflicting destination. Preserve user text and update only changed details in the project document language, otherwise the conversation language.

# Verification

Check that the next action follows from actual state and mark unknowns. For a save, read back the note, compare it to evidence and verify links before claiming success.

## Outputs

In simple Chinese give the requested summary or brief save receipt with the next action, verification limits and saved path if applicable. For both, include the receipt with the summary. If saving fails, disclose it and deliver the handoff inline.
