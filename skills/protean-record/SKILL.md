---
name: protean-record
description: "Capture confirmed decisions, requirements, plans, or evidence in project documents when asked to record or update knowledge."
metadata:
  type: atomic
---

# Goal

Save each durable change once, where it belongs. If nothing qualifies, say why and stop before exploring destinations.

## Inputs

Use the requested scope, authorized evidence and any named target. Clarify ambiguous work or meaning.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Separate decisions, observations and proposals. Never promote suggestions to decisions, redesign plans or store secrets or raw transcripts. Edit root `AGENTS.md` only if explicitly targeted; preserve its registration block.

Lessons require specific save permission and explicitly supplied, confirmed, reusable guidance with When, Do, Why and Evidence. Ongoing notes do not qualify. Respect the existing store. Never extract lessons or change their lifecycle.

## Workflow

Use a clear target directly; skip routing. Otherwise prefer existing sources, then `.protean/` for shared facts or the matching `.protean/work/<summary>/` for one goal. See [document routing](references/document-routing.md) for mixed or unclear targets, [knowledge conventions](../_shared/references/knowledge.md) for layout gaps.

Defaults: `requirement.md` for needs, work `spec.md` for task acceptance (or `.protean/spec/<capability>.md` updated in place for confirmed living capability contracts), `plan.md` for agreed approaches, `progress.md` for status, local or shared `adr/` for decisions and reasons. Shared ADRs use [the ADR format](assets/adr-template.md) (`Status`, `Applies to`, `Enforced by`, `Revisit when`), prefer enforceable tests/linters via `Enforced by`, keep `.protean/adr/INDEX.md` synced to `Active` records only, and record changed decisions as a new superseding ADR with bidirectional links. Local work ADRs do not create an `INDEX.md`. Reuse folders; new work names use unnumbered English kebab-case or one explicit legal component. Reject traversal, collisions and project escapes.

Skip semantic duplicates. Ask before resolving conflicts. Preview global rules, principles or significant decisions and await approval unless the user specified the exact edit. Recheck the target before writing. Stop on drift or insufficient time to verify. Edit only requested passages in the project's document language or else the conversation language. Link to decisive sources rather than copying.

# Verification

Read back edits and links. Check rationale, scope and status against evidence. Whenever shared ADRs change, verify anchors (`Applies to`, `Enforced by`, `Revisit when`), bidirectional supersession links, and `adr/INDEX.md` consistency. Verify only intended files and passages changed, preserving formatting. Stop on mismatch.

## Outputs

Reply once in simple Chinese with the path, change and verification result or blocker. Do not repeat the saved text.
