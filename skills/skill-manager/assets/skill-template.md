# New Skill Template

Use [wish-driven design](../../_shared/references/wish-driven.md). Write in English. Copy the fenced block to `skills/protean-<name>/SKILL.md`, using the full directory name, a YAML string describing when to request it, and one type. Replace all placeholders. Aim for 15–40 lines for an atomic Skill or 30–60 for an orchestrator; keep necessary safeguards regardless of length.

The three main headings describe the contract. Retain the four second-level headings for collection validation. Place optional guidance or feedback where it matters, not in a mandatory checklist.

- `atomic`: one independently verifiable result. Do not invoke other Skills.
- `orchestrator`: name eligible children, their inputs, results, required order, failure handling and finite retry limits. Explicit execution of a predefined flow covers only its relevant named steps. Show custom or ambiguous routes and wait for approval.
- For parallel work, check dependencies and conflicting writes. Prefer authorized subagents, then equivalent independent workers. Disclose sequential fallback; stop if required parallelism is unavailable.

```markdown
---
name: "{{name}}"
description: {{description_yaml}}
metadata:
  type: "{{type}}"
---

# Goal

{{Who benefits, what changes, and what takes priority.}}

## Inputs

{{Minimum context, useful defaults, and any blocking choice.}}

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized parent flow. Use only Skills under this repository's `skills/`. Advice is not execution. Ask before expanding scope. Never infer commit permission. Skill management requires a separate explicit user request to use `skill-manager`.
{{Applicable type rules, allowed effects, exclusions, approval gates, and relevant properties the change must preserve.}}

## Workflow

{{Leave methods open. Specify effort limits, when to stop, and only necessary procedures. Link optional guidance at the point of use.}}

# Verification

{{How to check both the goal and any protected properties at risk. State what remains unverified if evidence is missing.}}

## Outputs

{{Deliverable, destination if authorized, evidence, and any remaining gap.}}
Lead with the result in simple Chinese.
```

Keep essential rules in `SKILL.md`. Link optional templates in `assets/`, guidance in `references/`, longer procedures in `workflows/`, and approved, tested executables in `scripts/` using relative paths. Say when to use them. Do not create empty directories.
