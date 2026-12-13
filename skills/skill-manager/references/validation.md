# Change Checklist

## Before the Change

- Check the target against the approved file list. Resolve the real paths and keep all writes and deletions inside the current repository's Skill directory. Do not follow symbolic links or directory junctions for these operations.
- For creation, the target directory must not already exist, even under a different letter case. For updates, preserve the user's existing changes. For deletion, recheck references and the target directory's status, including untracked files. Stop and explain if you find a conflict or a new file.

## After the Change

- **Create or update:** `SKILL.md` starts with valid YAML containing `name` and a nonempty `description`. The name matches its directory and has 1–64 lowercase English letters, digits, or hyphens. No leading, trailing, or consecutive hyphens. The description is at most 1,024 characters.
- **Content and links:** Inputs, scope, workflow, and outputs are present and written in English, as are any supporting documents. No placeholders or empty directories remain. Each relative file link resolves.
- **Delete:** The target is gone and no unresolved repository references point to it.
- **Scope:** Check the repository diff and status against the approved file list. Preserve unrelated changes. Report only checks you actually ran, and say which checks failed or were skipped.
