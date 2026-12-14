---
name: protean-record
description: "Capture confirmed decisions, requirements, plans, or evidence in project documents when asked to record or update knowledge."
metadata:
  type: atomic
---

# Record durable knowledge

## Inputs

A recording request, relevant conversation or supplied history, and optional work name or destination. Use only accessible sources. Ask if the intended work or meaning is unclear.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Capture what is known; do not redesign a plan or treat model suggestions as decisions. Never save secrets or raw transcripts. Edit root `AGENTS.md` only when the user explicitly targets it; preserve the registration block.

For lessons, record only explicitly supplied, confirmed, reusable guidance with specific lesson save permission. Require When, Do, Why, and Evidence. Ongoing notes alone do not qualify. Skip semantic duplicates, honor the existing store, and pause on conflicts. Do not extract lessons or change their lifecycle.
## Workflow

1. Extract durable changes. Separate confirmed decisions, observed facts, and open proposals. Cite the source when it affects trust. Leave out guesses.
2. Locate the authoritative document. Use `.protean/` for shared knowledge and `.protean/work/<summary>/` for one goal. Reuse a matching directory or use an English kebab-case summary without numbering. Accept an explicit legal single directory name. Reject traversal, collisions, or paths outside the project.
3. Route user needs to `requirement.md`, acceptance criteria to `spec.md`, an agreed approach to `plan.md`, and results to `progress.md`. Keep local decisions local; use `adr/` for important decisions and their reasons.
4. Compare existing content. Skip duplicates. Show material conflicts and ask before resolving them. Ordinary requested updates can proceed; changes to global rules, principles, or significant decisions need approval unless the user already specified the exact edit.
5. Update only affected passages. Preserve user text and formatting. Follow the project's document language, otherwise the conversation language. Link instead of copying. Recheck changed passages and links against the sources.

## Outputs

In simple Chinese, identify each changed path and its main update, then list unchanged items, unresolved questions, or missing evidence. If nothing is worth saving, write nothing.

## Supporting Files

- Use [document routing](references/document-routing.md) for mixed inputs or uncertain ownership.
- If available, consult [knowledge conventions](../_shared/references/knowledge.md) for project layout and ownership. This Skill also works without that reference.
