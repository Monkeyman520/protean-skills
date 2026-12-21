# Change Checklist

## Before the Change

- Check every target and file against the approved plan. Resolve real paths and keep all operations under this repository's `skills/`. Reject symbolic links and directory junctions, including in parent paths.
- Check the proposed end state of the whole batch. Reject conflicting operations, missing child Skills, and circular delegation. Resolve overlaps before editing.
- For creation, the target directory must not already exist, even under a different letter case. For updates, preserve the user's existing changes. For deletion, recheck references and the target directory's status, including untracked files. Stop and explain if you find a conflict or a new file.

## Design Review for New or Revised Collection Skills

Apply [wish-driven design](../../_shared/references/wish-driven.md) within the approved scope. For new Skills and approved conversions, use `# Goal` (Inputs), `# Constraints` (Scope and Workflow), and `# Verification` (Outputs). Retain the four subsection headings in the [template](../assets/skill-template.md). Do not migrate unrelated content.

- **Goal:** Can a reader tell what improves, for whom, and what takes priority?
- **Constraints:** Can the model choose a method while respecting mandatory steps, effort limits, approvals, and safe stops? Can it finish early without skipping required checks? Children and retries must not reset a budget.
- **Verification:** Can evidence distinguish success from a near miss that breaks a protected property? Explain material risks per affected option and flag missing proof.
- **Orchestration:** Apply [orchestration integrity](../../_shared/references/orchestration.md) to flows and core edits. Would even a one-line business rule change require coordination unless explicitly waived? Can a non-core edit stay direct? Check that a direct atomic request, short budget or custom route cannot silently remove required gates.
- **Effort:** Can a routine request finish without optional reading or repeated checks? Does the reply give the result once, preserving required evidence, safeguards and requested detail without a fixed report?
- **Feedback, if relevant:** Check both unchanged and newly satisfied reconsideration conditions. Require new evidence before resurfacing a deferred suggestion. Never infer history access or persistence.

## After the Change

- **Create or update:** `SKILL.md` starts with valid YAML containing `name` and a nonempty `description`. The name matches its directory and has 1–64 lowercase English letters, digits, or hyphens. No leading, trailing, or consecutive hyphens. The description is at most 1,024 characters.
- **Collection:** New collection names start with `protean-`. The string `metadata.type` is `atomic` or `orchestrator`. The standalone `skill-manager` remains explicit-only and outside this naming and type convention.
- **Scope:** Atomic Skills have one outcome and no child calls. Orchestrators name their children and limit delegation to explicitly requested predefined flows or confirmed plans. Advice alone never authorizes execution. No flow may implicitly authorize commits or Skill management.
- **Execution:** Check child references, handoffs, failure paths, stop conditions, and finite retry limits. Where relevant, check dependencies, conflicting writes, and stated fallback behavior. If required parallelism is unavailable, stop instead of running serially.
- **Content and links:** Check for inputs, scope, workflow, and outputs. Keep instructions concise and all Skill files in English. Require simple Chinese for user-facing explanations. Resolve relative links. Reject empty directories and unfilled placeholders outside reusable templates.
- **Integrity:** Trace actual definition loading and execution or verified native calls. Reject name-only substitutes, missing references, self-review in an independent gate and receipts without supporting observations. Check that handoffs preserve the route, authority limits, waivers and pending gates; changed inputs invalidate affected proof. Missing required capability blocks; missing proof cannot pass.
- **Delete:** The target is gone and no unresolved repository references point to it.
- **Files:** Compare the repository diff and status, including untracked files, with the approved list. Preserve unrelated changes. Report only checks actually run, including failures and skipped checks.
