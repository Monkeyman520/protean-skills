---
name: skill-manager
description: Create, inspect, update, or delete Skills in the current repository. Run only when the user explicitly asks to use skill-manager.
---

# Skill Manager

## Input and Scope

Accept a request in plain language and a target Skill if one already exists. The mode name is optional. Stop unless the user explicitly asks to use this Skill. Manage only Skill files in the current repository. Recommend other Skills when useful, but invoke one only when the user explicitly requests that specific Skill. Do not install anything, commit, or publish.

## Choose an Execution Path

Treat steps suggested by the user or listed in a Workflow as starting points, not fixed scripts. Inspect the repository, available tools, and existing capabilities for a simpler or more reliable route. Choose, combine, and order those capabilities when they improve the route; otherwise follow the suggested steps. Preserve the goal and all explicit requirements, limits, and approval rules.

## Modes

| Mode | What to do |
| --- | --- |
| `create` | Check repository conventions, name collisions, and overlap with existing Skills. Default to `skills/<name>/SKILL.md` and draft it using the [template](assets/skill-template.md). |
| `read` | If no target is named, list the Skills and what they do. If a target is named, explain when to use it, what it needs, and what it produces. No edits or confirmation needed. |
| `update` | Read the target and affected files. Explain what behavior will change and what will stay the same. Edit only the approved scope. |
| `delete` | Search the repository for references to the target name and path, and list the files to remove. Stop and explain if any references remain unresolved or the target directory contains uncommitted changes or untracked files. |

## Confirm and Apply

1. Check what the repository can tell you before asking. Ask only when the answer would change the mode, target, or behavior. Offer viable options and explain your recommendation. If a similar Skill exists, recommend extending it and explain how a new Skill could avoid overlap.
2. Before creating, updating, or deleting, show the mode, target, behavior changes, and file list. Wait for explicit approval of that plan. Picking an option is not approval to edit. If the scope or target files change, show the revised plan and ask again.
3. Use the [checklist](references/validation.md) before and after applying the approved change. If a check fails, report the problem rather than claiming completion.

## Output

Use plain Chinese in conversation, including plans, questions, and reports. Write Skill files in English using the [template's language rules](assets/skill-template.md). Report what changed, where the files are, and what the checks found. For reads, give a list or summary. While waiting for approval, say that no files have changed.
