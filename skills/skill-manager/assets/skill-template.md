# New Skill Template

Write Skill files and supporting material in English. Use simple Chinese for human-facing explanations. Copy the fenced template to `skills/<name>/SKILL.md`. Replace every placeholder. Use the full directory name and a YAML string describing what the Skill does and when to request it.

Choose one type. Aim for 30–60 lines for an atomic Skill or 50–100 for an orchestrator, not quotas. Move optional detail out of the main file. Keep complex orchestrators within 150 lines where practical.

- `atomic`: Deliver one independently verifiable result. Do not invoke other Skills.
- `orchestrator`: Name allowed child Skills and define order, inputs, outputs, failure handling, and stop conditions. Bound retries. A clear request to execute a predefined flow delegates only its named steps. For ambiguous or custom flows, show the steps and wait for explicit approval. Advice is not permission to execute.
- When parallel execution matters, check dependencies and conflicting writes. Prefer subagents, then equivalent independent workers. Disclose any fallback to sequential execution; stop if the user requires parallelism and it is unavailable.

```markdown
---
name: "{{name}}"
description: {{description_yaml}}
metadata:
  type: "{{type}}"
---

# {{title}}

## Inputs
{{Required inputs, optional inputs, and defaults}}

## Scope
{{What to do, what to leave out, and when to stop and ask}}
Run only on explicit user request or as a named step in an authorized parent flow. Use only Skills under this repository's `skills/`. Ask before expanding scope. Never infer commit permission. Skill management requires an explicit user request to use `skill-manager`.
{{Include the applicable type and platform rules above.}}

## Workflow
{{Suggested steps and any explicitly required steps; link to a file in workflows/ at the point of use if the steps are long}}

Use the simplest reliable method available. Preserve required steps, constraints, and approvals.

## Outputs
{{State the deliverable, destination if needed, and evidence of completion.}}
Explain results in simple Chinese, starting with what happened.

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
