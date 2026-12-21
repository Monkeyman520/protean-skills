# New Skill Template

Use [wish-driven design](../../_shared/references/wish-driven.md). Write in English. Copy the fenced block to `skills/protean-<name>/SKILL.md`, using the full directory name, a YAML string describing when to request it, and one type. Replace all placeholders. Aim for 15–40 lines for an atomic Skill or 30–60 for an orchestrator; keep necessary safeguards regardless of length.

Keep the three main headings and four validation subheadings. They guide the work, not the shape of the reply. Make the common case self-contained.

- `atomic`: one independently verifiable result. Do not invoke other Skills.
- `orchestrator`: name eligible children, their inputs, results, required order, failure handling and finite retry limits. Explicit execution of a predefined flow covers only its relevant named steps. Show custom or ambiguous routes and wait for approval.
- For orchestration or possible core edits, apply [orchestration integrity](../../_shared/references/orchestration.md). Put the applicable gate and stop rule in the entry itself. An atomic writer needs an authorized assignment or explicit waiver for core edits; return missing coordination rather than invoking a parent.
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

Run only on explicit user request or as a named step in an authorized parent flow. Use only authorized named children from verified collection sources within the grant. Advice is not execution. Ask before expanding scope. Never infer commit permission. Skill management requires a separate explicit user request to use `skill-manager`.
{{Applicable type rules, allowed effects, exclusions, approval gates, and relevant properties the change must preserve.}}

## Workflow

{{Keep methods open. Specify limits, mandatory steps, stops and when references apply. For flows, name trusted children, how to invoke them, gate owners, independence and handoff obligations.}}

# Verification

{{How to check both the goal and any protected properties at risk. State what remains unverified if evidence is missing.}}

## Outputs

{{Deliverable, destination if authorized, evidence, and any remaining gap. For flows, include a compact receipt tied to actual execution or valid reuse; distinguish skips and explicit waivers from passes.}}
Lead in simple Chinese with the result, decisive evidence and gaps. Avoid repetition.
```

Keep essential rules in `SKILL.md`. Link optional templates in `assets/`, guidance in `references/`, longer procedures in `workflows/`, and approved, tested executables in `scripts/` using relative paths. Say when to use them. Do not create empty directories.
