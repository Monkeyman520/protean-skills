---
name: skill-manager
description: Create, inspect, update, or delete Skills in the current repository. Run only when the user explicitly asks to use skill-manager.
---

# Skill Manager

## Input and Scope

Accept one request or a batch of Skill operations in plain language. Mode names are optional. Stop unless the user explicitly asks to use skill-manager; delegated authority never applies here. Manage only files under this repository's `skills/`. Do not invoke other Skills, install, commit, or publish.

## Choose an Execution Path

Use [wish-driven design](../_shared/references/wish-driven.md) for new and revised collection Skills. Define the result, effort and authority limits, and observable proof. Leave methods open except for required procedures and safeguards. Choose one responsibility (atomic) or a bounded flow of named Skills (orchestrator). Keep optional detail in linked files.

## Modes

| Mode | What to do |
| --- | --- |
| `create` | Check conventions, name collisions, and overlap, including within the batch. Draft `skills/protean-<name>/SKILL.md` using the [template](assets/skill-template.md). |
| `read` | If no target is named, list the Skills and what they do. If a target is named, explain when to use it, what it needs, and what it produces. No edits or confirmation needed. |
| `update` | Read the target and affected files. Explain what behavior will change and what will stay the same. Edit only the approved scope. |
| `delete` | Search the repository for references to the target name and path, and list the files to remove. Stop and explain if any references remain unresolved or the target directory contains uncommitted changes or untracked files. |

## Confirm and Apply

1. Check what the repository can tell you before asking. Ask only when the answer would change the mode, target, or behavior. Offer viable options and explain your recommendation. If a similar Skill exists, recommend extending it and explain how a new Skill could avoid overlap.
2. Before creating, updating, or deleting, show the mode, target, behavior changes, and file list. Wait for explicit approval of that plan. Picking an option is not approval to edit. If the scope or target files change, show the revised plan and ask again.
3. For a batch, list each operation and its files in one plan. A single explicit approval covers only the listed changes. Check the entire batch before writing; apply dependencies first and remove dependents first.
4. Use the [checklist](references/validation.md) before and after the change. Stop on failure. Report completed, failed, and pending items; never discard existing work.

## Output

Use simple Chinese for questions, plans, and reports. Explain the result first, then the files, checks, and next decision. Write Skill files and supporting material in English. For reads, give a short summary. While waiting for approval, state that no files have changed.
