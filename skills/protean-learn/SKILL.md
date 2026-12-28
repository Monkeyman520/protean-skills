---
name: protean-learn
description: "Extract, assess, capture, or refresh reusable project lessons. Keep only confirmed guidance with a clear trigger and limits; write to the project lesson store only when explicitly requested."
metadata:
  type: atomic
---

# Goal

Keep confirmed guidance that changes a future decision and is not already covered.

## Inputs

Identify the project, observation, evidence and intended use. In `auto`, extract candidates, evaluate a lesson, capture only on explicit request to save a lesson, or refresh existing knowledge. Clarify material ambiguity.

# Constraints

## Scope

Run only on explicit request or as a named step in an authorized flow. Default read-only. Workers return drafts. Only the authorized owner may write project lessons. No other Skill calls, Skill management, commits, publication or changes to code, tests, rules, global memory, configuration or other documents.

Use current facts and supplied or explicitly authorized history only. Old grants never apply. Never store secrets, private details, transcripts, temporary permissions or unconfirmed preferences.

## Workflow

Separate observation from inferred cause. For an unsupported new claim, report the hypothesis and missing check inline, then stop for that claim before loading stores or templates. Keep one-off deferrals local with reason and reopening condition; revisit only with fresh evidence meeting it.

Check trigger, action, reason, evidence and scope; add optional `Applies to` and `Revisit when` anchors when known to enable mechanical drift checks. Use [lesson evaluation](references/lesson-evaluation.md) for borderline claims and [effort guidance](../_shared/references/wish-driven.md) for unclear limits. Stop at the endpoint, sufficient coverage or budget limit. Keep probable or uncertain candidates inline.

For capture or refresh, compare meaning, scope and exceptions. Consult [routing](references/knowledge-routing.md) only for unclear destinations. Respect existing project stores and topic indexes; otherwise use `.protean/lessons.md` and keep its top `## Trigger index` synced when present or maintaining a multi-entry store. Do not initialize other storage. For refresh, follow the [lifecycle](references/lesson-lifecycle.md); audit only unless exact edits and files are approved. Ask before resolving conflicts, replacing, merging, deleting or reorganizing.

Before writing, recheck source, ownership and destination. Reject drift, competing writes, traversal, ambiguous roots, collisions and links escaping the project. Preserve history, formatting, encoding and unrelated text. Use project language or else conversation language. Never blindly retry writes.

# Verification

Save only missing, confirmed, reusable guidance at the approved destination. Use the [template](assets/lesson-template.md) only if structure is unclear. Read back the changes and verify files, references, anchor paths, and trigger index entries when touched. An unverified save is incomplete.

## Outputs

In simple Chinese state the decision and reason. Report only applicable candidates, missing checks, duplicates, conflicts, stale advice or verified paths. For handoffs use [learning conventions](../_shared/references/learning.md).
