# Change Checklist

## Before the Change

- Check every target and file against the approved plan. Resolve real paths and keep all operations under this repository's `skills/`. Reject symbolic links and directory junctions, including in parent paths.
- Check the proposed end state of the whole batch. Reject conflicting operations, missing child Skills, and circular delegation. Resolve overlaps before editing.
- For creation, the target directory must not already exist, even under a different letter case. For updates, preserve the user's existing changes. For deletion, recheck references and the target directory's status, including untracked files. Stop and explain if you find a conflict or a new file.

## After the Change

- **Create or update:** `SKILL.md` starts with valid YAML containing `name` and a nonempty `description`. The name matches its directory and has 1–64 lowercase English letters, digits, or hyphens. No leading, trailing, or consecutive hyphens. The description is at most 1,024 characters.
- **Collection:** New collection names start with `protean-`. The string `metadata.type` is `atomic` or `orchestrator`. The standalone `skill-manager` remains explicit-only and outside this naming and type convention.
- **Scope:** Atomic Skills have one outcome and no child calls. Orchestrators name their children and limit delegation to explicitly requested predefined flows or confirmed plans. Advice alone never authorizes execution. No flow may implicitly authorize commits or Skill management.
- **Execution:** Check child references, handoffs, failure paths, stop conditions, and finite retry limits. Where relevant, check dependencies, conflicting writes, and stated fallback behavior. If required parallelism is unavailable, stop instead of running serially.
- **Content and links:** Check for inputs, scope, workflow, and outputs. Keep instructions concise and all Skill files in English. Require simple Chinese for user-facing explanations. Resolve relative links. Reject empty directories and unfilled placeholders outside reusable templates.
- **Delete:** The target is gone and no unresolved repository references point to it.
- **Files:** Compare the repository diff and status, including untracked files, with the approved list. Preserve unrelated changes. Report only checks actually run, including failures and skipped checks.
