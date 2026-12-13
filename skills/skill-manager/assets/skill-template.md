# New Skill Template

Use plain Chinese when talking with the user. Write the new Skill and its supporting documents in English, including their metadata, headings, and instructions.

Copy the content inside the code fence into `skills/<name>/SKILL.md`. Replace every placeholder. Use a valid YAML string for the description and say what the Skill does and when to use it. Add standard `metadata` only when needed, and use string values.

```markdown
---
name: "{{name}}"
description: {{description_yaml}}
---

# {{title}}

## Inputs
{{Required inputs, optional inputs, and defaults}}

## Scope
{{What to do, what to leave out, and when to stop and ask}}
Run only when the user explicitly asks to use this Skill. Recommend other Skills when useful, but invoke one only when the user explicitly requests that specific Skill.

## Workflow
{{Suggested steps and any explicitly required steps; link to a file in workflows/ at the point of use if the steps are long}}

Treat steps suggested by the user or listed here as starting points, not fixed scripts. Check the current context, available tools, and existing capabilities for a simpler or more reliable route. Choose, combine, and order those capabilities when they improve the route; otherwise follow the suggested steps. Preserve the goal and all explicit requirements, limits, and approval rules. Ask again before changing an approved scope.

## Outputs
{{What to deliver, where to save it if applicable, and how to tell it is done}}

## Supporting Files
{{List the actual relative paths and when to open each file; omit this section if there are none}}
```

## Directory Layout

| Path | When to use it |
| --- | --- |
| `SKILL.md` | Required. Include metadata and instructions needed on every run. |
| `assets/` | For reusable templates or resources. |
| `references/` | For material the agent consults only when needed. |
| `workflows/` | For long workflows or steps that differ by mode. |
| `scripts/` | For executable files that are needed and covered by the approved plan. |

Do not create empty directories. Link to existing files with relative paths and say when to open them.
