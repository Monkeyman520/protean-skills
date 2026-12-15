---
name: protean-learn
description: "Extract, assess, capture, or refresh reusable project lessons. Keep only confirmed guidance with a clear trigger and limits; write to the project lesson store only when explicitly requested."
metadata:
  type: atomic
---

# Goal

Help future agents make a better decision in the same situation. Keep only confirmed, reusable guidance that existing controls do not already provide.

## Inputs

Identify the project, observation or correction, evidence, future use and requested endpoint. In `auto`, extract candidates, evaluate a proposed lesson, capture only on an explicit request to save a lesson, or refresh existing knowledge. Clarify material ambiguity about meaning, destination or authority.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized flow. Default to read-only. No other Skill calls, Skill management, commits, publication, or changes to code, tests, rules, global memory, configuration or unrelated documents. Workers return drafts. Only the authorized owner may write project lessons.

Use supplied evidence, current project facts and supplied or explicitly authorized history. Old permissions do not apply. Never store secrets, private details, raw transcripts, one-time grants or unconfirmed preferences.

## Workflow

Within the [effort limit](../_shared/references/wish-driven.md), ask what decision would change and why. Apply [lesson evaluation](references/lesson-evaluation.md). Stop at the requested endpoint, sufficient existing coverage or the evidence limit. Keep one-off deferrals local, not in the lesson store. Note the reason and reopening condition; revisit only with evidence that it is met.

Compare meaning, scope and exceptions at the [authoritative destination](references/knowledge-routing.md). For refresh, use the [lesson lifecycle](references/lesson-lifecycle.md); audit only unless exact maintenance edits and files are approved. Ask before resolving conflicts, replacing, merging, deleting or reorganizing entries.

For explicit capture, add only missing guidance to the project's existing store or topic index, otherwise `.protean/lessons.md`. Do not initialize other storage.

Recheck source, ownership and destination before writing. Stop on drift, competing writes, traversal, ambiguous roots, collisions or escaping links. Preserve history, formatting, encoding and unrelated text. Use project language, otherwise conversation language. Never retry an uncertain write blindly.

# Verification

Use the [lesson template](assets/lesson-template.md) to check trigger, action, reason and evidence. Separate observations from inferred causes. Only confirmed, useful lessons qualify. Keep probable or uncertain candidates inline with the missing check. Verify actual changed files, passages and references; an unverified save is incomplete.

## Outputs

In simple Chinese, explain what is worth keeping or why nothing changes. Distinguish candidates, duplicates, conflicts, stale guidance and verified saves with paths. Follow [learning conventions](../_shared/references/learning.md) for handoffs.
