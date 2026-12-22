---
name: protean-tidy
description: "Inspect project knowledge for drift or apply a specific approved cleanup when the user requests document maintenance."
metadata:
  type: atomic
---

# Goal

Help readers trust project knowledge: each instruction they find is current or clearly marked as history. Never trade meaning or history for neatness.

## Inputs

Confirm the target if unclear. Default to read-only `inspect`. Use `apply` only for explicitly approved actions and files.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Never edit root `AGENTS.md`, code or configuration. Keep completed work in place by default; update status there only with approval. Each archive, move or deletion and its affected references need explicit consent.

## Workflow

Use the named paths directly. For unclear layout or ownership in `.protean/` or project documents, see [knowledge conventions](../_shared/references/knowledge.md). Choose one mode:

- `inspect`: Check related sources for duplicates, broken links, stale status, conflicting decisions and reusable lessons. Distinguish history from obsolete instructions. Prefer links to authoritative copies or replacements. Suggest sharing only broadly applicable lessons. Stop before writing.
- `apply`: Check only the approved repair and affected references, not general document health. Recheck project boundaries, paths and original text. Stop on drift, conflicts, new targets or insufficient time to verify. Skip unchanged content. Preserve unrelated text and formatting. Use the project's document language or else the conversation language.

# Verification

Support findings with current evidence. After edits read back saved passages, check incoming and outgoing links and verify the exact diff and file list. Report failed checks without widening repairs.

## Outputs

Reply once in simple Chinese. For inspection, pair each finding with its path, evidence and smallest fix. For repairs, report only changed paths, edits and checks. Note material gaps or no change. Redact secrets.
