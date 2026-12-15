---
name: protean-init
description: "Set up project knowledge or manage its optional agent pointer when the user requests initialization, repair, or removal of registration."
metadata:
  type: atomic
---

# Goal

Make reliable project facts easy to find. Setup is optional and needs no registration.

## Inputs

Confirm the root and requested change. Ask about ambiguous roots or file types.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Preview first. Never replace knowledge, install tools, change Git settings or register other agents. Remove only an explicitly approved pointer, never its host file or project knowledge.

## Workflow

Check relevant rules, README and target paths. Use [knowledge conventions](../_shared/references/knowledge.md) only for unresolved layout or ownership. Reuse sources; propose `.protean/context.md` only for verified facts or links. Use the project's document language or else the conversation language. No secrets, guesses or empty scaffolds.

For `none`, leave agent files alone. Stop at ambiguous markers: show the affected region and ask for boundaries. Follow [registration rules](references/registration.md) before proposing or editing any pointer. For `minimal` (recommended), offer only the three-line block in root `AGENTS.md`; for `custom`, agree on target, placement and text.

Preview affected paths and content, showing pointer changes as a diff. Wait for explicit approval. Creating a missing agent file needs separate consent. Skip identical edits. Before writing, recheck paths and text; stop on drift, project escape or insufficient time to verify. Register only existing destinations.

# Verification

Check facts and links. After edits verify saved content, approved block boundaries and unchanged surrounding bytes. Never widen a failed edit.

## Outputs

Reply once in simple Chinese. Show the preview or verified outcome without a recap. Distinguish knowledge readiness from registration; note material skips, blockers or unverified host support.
