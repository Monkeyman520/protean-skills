---
name: protean-tidy
description: "Inspect project knowledge for drift or apply a specific approved cleanup when the user requests document maintenance."
metadata:
  type: atomic
---

# Goal

Help readers find trustworthy project knowledge without losing meaning or decision history.

## Inputs

Identify the project, work item or documents. Default to `inspect`. For `apply`, require explicit approval of the exact actions and files.

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Inspection is read-only. Never edit root `AGENTS.md`, code or configuration. By default keep completed work in place; update status in its existing document only if approved. Each archive, move or deletion and its affected references require explicit approval.

## Workflow

Locate the requested sources in the existing layout, including `.protean/` or `.protean/work/<summary>/` where applicable. Ask if scope is unclear. Use [knowledge conventions](../_shared/references/knowledge.md) only for ownership or layout gaps.

In `inspect`, check related evidence for duplicates, broken links, stale status, conflicting decisions and reusable lessons. Distinguish history from obsolete instructions. Propose the smallest supported repair per finding. Link to authoritative copies and replacements. Suggest sharing only broadly applicable lessons. Stop before writing. Disclose any coverage limits.

In `apply`, skip a general audit. Recheck project boundaries, approved paths and original text. Pause on drift, unresolved conflicts, new targets or insufficient time to verify. Skip unchanged content. Preserve unrelated text and formatting. Use the project's document language or else the conversation language.

# Verification

Check findings against current sources. After edits, read back changed passages, check incoming and outgoing links and verify the exact diff and file list. Report failed checks without broadening repairs.

## Outputs

In simple Chinese separate proposals from applied changes. Give paths, evidence, checks and unresolved issues. Redact secrets. If no repair is needed, say so and write nothing.
