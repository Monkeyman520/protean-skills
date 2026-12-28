---
name: protean-tidy
description: "Inspect project knowledge for drift, harvest durable knowledge from completed work, or apply explicitly approved cleanup and gate-bound retirement."
metadata:
  type: atomic
---

# Goal

Help readers trust project knowledge: each instruction they find is current or clearly marked as history. Never trade meaning or history for neatness.

## Inputs

Confirm the target if unclear. Default to read-only `inspect`. Support `harvest` (read-only promotion proposal for completed work) and `apply` (explicitly approved edits, promotions, or retirements).

# Constraints

## Scope

Run only on explicit user request or as a named step in an authorized flow. Do not invoke other Skills, manage Skills, or commit.
Never edit root `AGENTS.md`, code, tests or configuration. Keep completed work in place until harvested and explicitly approved for retirement. Each promotion, lesson save, archive, move or deletion and its affected references need explicit consent.

## Workflow

Use the named paths directly. Consult [knowledge conventions](../_shared/references/knowledge.md) for layout or ownership and [harvest and retirement rules](references/retirement-and-harvest.md) for drift signals, promotion routing, and deletion gates. Choose one mode:

- `inspect`: Check related sources for duplicates, broken links, stale status, conflicting decisions, mechanical anchor/index drift (`Applies to`, `Enforced by`, `Revisit when`, `adr/INDEX.md`, `lessons.md` trigger index), and unharvested completed work. Distinguish history from obsolete instructions; never expire by age alone. Stop before writing.
- `harvest`: Classify durable outputs from a completed `.protean/work/<summary>/` into shared specs, ADRs, glossary, lessons (noting separate save authority), or test recommendations, and mark ephemeral logs as retirement candidates. Return the candidate table and stop before writing.
- `apply`: Check only the approved repair, promotion, or retirement and affected references. Recheck boundaries, paths and original text; stop on drift, conflicts, or unverified edits. Any archive, move, or deletion must pass all three retirement gates (preservation, continuity, recoverability/authority) and run in order: preserve first, repair indexes/references second, retire last. Skip unchanged content and preserve project language and formatting.

# Verification

Support findings with current evidence. After edits read back saved passages, check anchors, indexes, incoming and outgoing links (zero introduced dangling references), and verify the exact diff and file list. Report failed checks without widening repairs.

## Outputs

Reply once in simple Chinese. For `inspect` or `harvest`, pair each finding or candidate with its path, evidence, destination and smallest fix or blocker. For `apply`, account for every file in scope (`retained`, `modified`, `merged`, `deleted`), list newly created destinations separately, and note checks, blockers, or no change. Redact secrets.
