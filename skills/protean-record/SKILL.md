---
name: protean-record
description: "Capture confirmed decisions, requirements, plans, or evidence in project documents when asked to record or update knowledge."
metadata:
  type: atomic
---

# Goal

Keep one reliable record of each durable change. If nothing qualifies, write nothing.

## Inputs

Use the recording request, authorized evidence and any named destination. Clarify ambiguous work or meaning.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Separate confirmed decisions from observations and proposals. Never turn suggestions into decisions, redesign plans or store secrets or raw transcripts. Edit root `AGENTS.md` only when explicitly targeted; preserve its registration block.

Save only explicitly supplied, confirmed, reusable lessons with specific lesson save permission and When, Do, Why and Evidence. Ongoing notes do not qualify. Respect the existing store. Never extract lessons or change their lifecycle.

## Workflow

Prefer the authoritative document. Otherwise use `.protean/` for shared facts and `.protean/work/<summary>/` for one goal. Reuse matching folders; new names use unnumbered English kebab-case or one explicit legal component. Reject traversal, collisions and project escapes. For layout gaps see [knowledge conventions](../_shared/references/knowledge.md).

Route needs to `requirement.md`, acceptance to `spec.md`, agreed approaches to `plan.md` and progress to `progress.md`. Keep decisions and reasons in the appropriate local or shared `adr/`. Use [document routing](references/document-routing.md) for mixed or uncertain cases.

Skip semantic duplicates. Ask before resolving conflicts. For changes to global rules, principles or significant decisions, preview and wait for approval unless the user specified the exact edit. Recheck targets; stop on drift or insufficient verification budget. Edit only requested passages in the project's document language or else the conversation language. Cite decisive sources and link instead of copying.

# Verification

Read back saved passages and links. Check scope, rationale and status against the evidence. Confirm only intended files and text changed, preserving unrelated formatting. Stop on mismatch.

## Outputs

In simple Chinese give changed paths, key updates and verification gaps. Explain material skips or blockers.
