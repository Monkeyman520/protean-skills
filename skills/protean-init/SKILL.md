---
name: protean-init
description: "Set up project knowledge or manage its optional agent pointer when the user requests initialization, repair, or removal of registration."
metadata:
  type: atomic
---

# Goal

Help people and agents new to the project find its verified facts quickly. Accuracy beats coverage; setup and registration stay optional.

## Inputs

Confirm the root and requested change. Ask about ambiguous roots or file types.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Preview first. Never replace knowledge, install tools, change Git config, stage/commit, or register other agents. `.protean/.gitignore` is optional and written only with explicit approval. Remove only an explicitly approved pointer, never its host file or project knowledge.

## Workflow

Apply current rules to known facts. Handle only requested changes. For any pointer proposal or edit, first follow [registration rules](references/registration.md). On ambiguous markers, show the region, ask for boundaries and stop.

- Setup: Without registration or with `none`, leave agent files untouched. Reuse the README and relevant sources. Propose `.protean/context.md` only for verified facts or links. When Git is present and the user wants to separate tracked durable knowledge from local `work/` artifacts, preview adding [the allowlist template](assets/protean.gitignore) as `.protean/.gitignore` (or its diff if one exists); never overwrite silently. When Git verification is available (`git check-ignore`), report conflicting ignore rules or already-tracked `work/` paths without untracking or deleting them. Use the project's document language or else the conversation language. No secrets, guesses or empty scaffolds. See [knowledge conventions](../_shared/references/knowledge.md) only if ownership or location is unclear.
- Register: Offer only the three-line root `AGENTS.md` block for `minimal` (recommended). Agree on target, placement and text for `custom`. Register only existing destinations.
- Repair or remove: Check the requested pointer and its boundaries, not the whole knowledge store.

Skip identical edits. Preview paths, content and any pointer diff. Require explicit approval and separate consent to create a missing agent file. Recheck paths and text before writing; stop on drift, project escape or insufficient time to verify.

# Verification

Check facts and links. After edits verify saved content, approved block boundaries and unchanged surrounding bytes. Never widen a failed edit.

## Outputs

Reply once in simple Chinese. Show the preview or verified outcome without a recap. Distinguish knowledge readiness from registration; note material skips, blockers or unverified host support.
