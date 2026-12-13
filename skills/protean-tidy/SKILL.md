---
name: protean-tidy
description: "Inspect project knowledge for drift or apply a specific approved cleanup when the user requests document maintenance."
metadata:
  type: atomic
---

# Maintain project knowledge

## Inputs

Target project, work item, or document set. Mode: `inspect` (default) or `apply` with an approved list of changes.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Inspect without writing. Apply only after explicit approval of the exact actions and files. Root `AGENTS.md` is always advisory: suggest changes but never edit it. Do not change code or project configuration.

## Workflow

1. Locate the requested sources in `.protean/`, `.protean/work/<summary>/`, or the existing project layout. Ask if the scope is unclear. Check only related references and evidence.
2. Identify duplicate facts, broken links, stale status, conflicting decisions, and reusable local lessons. Distinguish a historical decision from an obsolete instruction. Flag uncertainty instead of guessing.
3. Propose the smallest fix per finding, with paths and evidence. Prefer links to an authoritative copy. Preserve decision history by linking replacements. Suggest promotion to shared knowledge only when broadly applicable.
4. Keep completed work in place and mark status in its existing document. Do not archive, move, or delete anything by default. Require explicit approval of each such action and affected references. Stop here in `inspect` mode.
5. In `apply`, recheck the approved scope, source text, and project boundaries. Pause on drift, unresolved conflicts, or new targets. Preserve unrelated content and formatting. Use the project's document language, otherwise the conversation language.
6. Verify changed passages, incoming and outgoing references, and the final file list. Do not broaden a repair after a failed check.

## Outputs

In simple Chinese, separate findings and proposals from applied changes. Include affected paths, verification results, and unresolved items. Redact secrets. If no change is needed, say so and write nothing.

## Supporting Files

- If available, consult [knowledge conventions](../_shared/references/knowledge.md) for project layout and ownership. This Skill also works without that reference.
