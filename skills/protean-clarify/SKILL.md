---
name: protean-clarify
description: "Clarify user intent, constraints, and acceptance conditions when uncertainty could change the requested outcome."
metadata:
  type: atomic
---

# Resolve material ambiguity

## Inputs

Request, relevant history or evidence, current objective, and optional question mode. Start from what is already known; no formal spec is needed.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Resolve what the user means. Do not challenge settled goals just to prolong the interview, silently choose between conflicting requirements, or begin implementation.

## Workflow

1. Restate the desired outcome separately from a proposed solution. Check prior answers and accessible project facts before asking. Distinguish user choices from missing evidence.
2. Keep questions whose answers could change scope, behavior, cost, interfaces, or acceptance. Mark which block the current outcome. Map dependencies: ask about audiences before asking how each signs up.
3. Ask only questions whose prerequisites are settled. Use `adaptive` by default: group independent choices by topic, usually 3–7 when helpful, but isolate a question that could redirect the discussion. In `single` ask one; in `batch` ask all currently answerable relevant questions.
4. Number choices. Give a recommendation and consequence where justified, leaving room for another answer. Avoid leading users when asking about their actual experience. Wait for the reply.
5. Apply partial replies and exceptions to collective answers precisely. Leave skipped decisions open. Remove irrelevant branches, then ask only newly relevant or unresolved questions.
6. Stop when no blocking ambiguity remains, the user stops, or more progress requires outside information. If replies do not resolve the same issue, explain the gap and ask to narrow scope rather than repeating the round.

## Outputs

Summarize the confirmed intent, exclusions, assumptions, remaining blockers, and risks in simple Chinese. If the request was already clear, say so without an interview.

Reply in chat unless explicitly asked to save. Use the matching work folder, normally `.protean/work/<summary>/requirement.md`. Preserve existing text, use the project language or else the conversation language, and verify any saved changes.

## Supporting Files

- For evidence and handoffs, see [requirements conventions](../_shared/references/requirements.md) if available.
