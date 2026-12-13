---
name: protean-init
description: "Set up project knowledge or manage its optional agent pointer when the user requests initialization, repair, or removal of registration."
metadata:
  type: atomic
---

# Initialize project knowledge

## Inputs

Target project and optional registration mode: `none`, `minimal` (recommended), or `custom`. Accept an existing setup; initialization is never required for other work.

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Propose before writing. Do not install tools, change Git settings, or register other agents by default. Removing a pointer never removes project knowledge.

## Workflow

1. Confirm the project root. Inspect existing rules, README, and relevant knowledge paths. Ask about ambiguous roots or file type conflicts; do not replace existing knowledge.
2. Reuse existing documentation. Propose `.protean/context.md` only with a factual overview or links to real sources. Use the project's document language, otherwise the conversation language. Omit secrets, empty scaffolds, and speculative content.
3. For `none`, leave all agent files untouched. For `minimal`, propose only a three-line pointer in root `AGENTS.md`. For `custom`, confirm the exact target and text. Never register a missing destination.
4. Show files, proposed content, and any registration diff. Wait for explicit approval, including separate consent to create a missing agent file. Allow setup without registration.
5. Recheck paths and content. Apply only approved changes inside the project; pause on new conflicts. Verify links, registration boundaries, and unchanged surrounding text. A repeat run with identical content makes no changes.

## Outputs

Report in simple Chinese what was created, reused, skipped, or blocked. Distinguish knowledge readiness from registration and unverified host support.

## Supporting Files

- Before proposing or changing a pointer, follow [registration rules](references/registration.md).
- If available, consult [knowledge conventions](../_shared/references/knowledge.md) for project layout and ownership. This Skill also works without that reference.
