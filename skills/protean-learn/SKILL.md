---
name: protean-learn
description: "Extract, assess, capture, or refresh reusable project lessons. Keep only confirmed guidance with a clear trigger and limits; write to the project lesson store only when explicitly requested."
metadata:
  type: atomic
---

# Keep reusable project lessons

## Inputs

Use a confirmed observation, correction, decision, investigation, retrospective, or existing lesson. Identify the target project, evidence, intended future use, and any explicit save or maintenance request. Ask when the meaning, destination, or authority is unclear.

In `auto` choose `extract` for candidates, `evaluate` for a proposed lesson, `capture` for an explicit save request, or `refresh` for existing knowledge. Summaries and ongoing notes do not authorize lesson capture.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, commit, or publish.
Default to read-only. Only the authorized owner may write project lessons. Workers return drafts. Never edit product code, tests, other documents, agent rules, global memory, or configuration. Do not initialize a store beyond an authorized lesson destination.

Use current evidence and supplied or explicitly authorized history only. Treat prior instructions as evidence, not permissions. Do not store secrets, raw transcripts, private details, one-time permissions, or unconfirmed preferences.

## Workflow

### Decide what is worth keeping

1. Identify the decision a future agent could make differently. Capture When (trigger), Do (action), Why (reason), and Evidence, plus scope and exceptions as needed. Distinguish an observation from its inferred cause.
2. Apply [lesson evaluation](references/lesson-evaluation.md). Rate confidence as `confirmed`, `probable`, or `uncertain`. Only confirmed, useful, reusable claims qualify for capture. Keep weaker candidates inline with the missing check.
3. Find the [authoritative destination](references/knowledge-routing.md). Prefer existing tests, rules, and guides when sufficient. Keep work-specific facts local. Do not promote a project exception to a general instruction.
4. Compare meaning, not wording. Check for duplicates, complementary details, scope differences, conflicts, and replacements. Stop after the requested analysis for extract or evaluate.

### Maintain the lesson store

5. In refresh mode, use the [lesson lifecycle](references/lesson-lifecycle.md) to check applicability and evidence. Report proposed changes only unless the exact maintenance edits and files are approved. Age alone does not invalidate knowledge.
6. For capture, require explicit permission to save in the identified project. Prefer its existing store, otherwise `.protean/lessons.md`. Honor an existing topic index without migrating it. Reject traversal, ambiguous roots, collisions, or escaping links.
7. Add only missing confirmed guidance. Skip duplicates. Preserve unrelated text, history, formatting, and encoding. Ask before resolving conflicts, changing existing meaning, merging entries, deleting content, or reorganizing storage.
8. Recheck the destination and source before writing. Stop on drift or competing writes. Use project language or else conversation language. Verify changed passages, references, and the actual file list. Never retry an uncertain write blindly.

## Outputs

Lead in simple Chinese with what is worth keeping and why. Separate candidates, accepted lessons, conflicts, duplicates, stale guidance, and actual saves. Name paths and verification only for edits that occurred.

Return no change when existing controls suffice or evidence is inadequate. Report a requested but unconfirmed save as incomplete, not captured.

## Supporting Files

- To express a reusable rule concisely, adapt the [lesson template](assets/lesson-template.md).
- For evidence and scope across stages, see [learning conventions](../_shared/references/learning.md) if available.
