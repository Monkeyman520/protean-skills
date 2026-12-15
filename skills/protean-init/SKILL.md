---
name: protean-init
description: "Set up project knowledge or manage its optional agent pointer when the user requests initialization, repair, or removal of registration."
metadata:
  type: atomic
---

# Goal

Help contributors find reliable project facts with the smallest useful setup. Registration is optional; neither step is a prerequisite for other work.

## Inputs

Confirm the project root and requested setup or pointer change. Registration modes: `none`, `minimal` (recommended) or `custom`.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Preview before writing. Never replace existing knowledge, install tools, change Git settings or register other agents. Pointer removal must keep the host file and project knowledge.

## Workflow

Check project rules, README and relevant paths. Ask about ambiguous roots or file type conflicts. Use [knowledge conventions](../_shared/references/knowledge.md) only for layout or ownership gaps.

Reuse existing sources. Propose `.protean/context.md` only for verified facts or links, in the project's document language or else the conversation language. Omit secrets, guesses and empty scaffolds.

For `none`, leave agent files alone. Before proposing or changing a pointer, follow [registration rules](references/registration.md). Offer only the three-line block in root `AGENTS.md` for `minimal`; agree on target, placement and text for `custom`. Stop on ambiguous markers; ask for exact boundaries.

Show paths, content and any pointer diff. Require explicit approval and separate consent to create a missing agent file. Reserve time for verification. Recheck paths and previewed text. Stop on drift or project escape. Skip identical changes. Only register a destination once it exists.

# Verification

Check saved facts, links, approved block boundaries and unchanged surrounding bytes. Report any failure without widening the edit.

## Outputs

In simple Chinese distinguish knowledge readiness from registration. Name changes, reuse, skips or blockers. Flag unverified host support.
