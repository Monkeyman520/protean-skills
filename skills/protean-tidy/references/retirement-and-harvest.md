# Harvest, drift signals, and gate-bound retirement

Keep durable shared knowledge current and prevent `.protean/work/` from becoming a permanent task log. Do not trade meaning or history for neatness.

## Mechanical drift signals (`inspect`)

Check related sources for concrete drift evidence:

- `Active` shared ADRs or `active` lessons whose `Applies to` path no longer exists or materially moved, or whose `Enforced by` / source link is broken.
- `adr/INDEX.md` drift: missing `Active` shared ADRs, or listing `Superseded` / `Deprecated` entries.
- `lessons.md` trigger-index drift: missing active entries, broken anchor links, or listing inactive guidance as active.
- Entries marked `needs-verification` or `conflicting`, or with a triggered `Revisit when` condition.
- Completed `.protean/work/<summary>/` directories whose durable outputs have not yet been harvested.

Age alone may prompt a review signal; it never expires, deletes, or reactivates an entry.

## Harvest workflow (`harvest`, read-only by default)

Inspect a completed `.protean/work/<summary>/` directory and classify every candidate into one authoritative destination:

| Material in completed work | Durable destination or action |
| --- | --- |
| Living capability requirements and acceptance criteria | Merge in place into `.protean/spec/<capability>.md` |
| Cross-work architectural decision and rationale | `.protean/adr/<decision-summary>.md` + Active-only `adr/INDEX.md` (`Status`, `Applies to`, `Enforced by`, `Revisit when`) |
| Shared domain vocabulary | `.protean/glossary.md` |
| Confirmed reusable lesson (`When` / `Do` / `Why` / `Evidence`) | `.protean/lessons.md` (requires separate explicit lesson-save authority) |
| Mechanically enforceable constraint | Recommend a test, type, lint rule, or validator (outside tidy write scope) |
| Execution logs, completed checklists, superseded drafts | Ephemeral; eligible for retirement once all three gates below pass |

Return a concrete candidate table (`Source | Destination | Rationale | Blockers`) and stop before writing.

## Three mandatory retirement gates (`apply`)

Before ANY approved archive, move, or deletion, all three gates must pass:

1. **Knowledge preservation:** Every durable requirement, acceptance criterion, decision, constraint, and verified lesson survives in an adequate, accessible durable destination. Git history alone is not a home for active contracts. Retain if no adequate destination exists or was approved.
2. **Active-work continuity:** No active task, plan, or tracked document loses its only execution contract or gains dangling links. Search relevant project documents for paths, stable IDs, and plain-text references. Repair approved incoming references before deletion; retain if repair requires edits outside authorized scope.
3. **Recoverability and authority:** The user explicitly approved retiring the named target. When Git is available, check tracked status (`git ls-files`) and working-tree changes; never silently delete unrecoverable local edits without explicit authorization. Retain on concurrent drift, uncertainty, or unresolved conflict.

## Ordered execution and per-file accounting (`apply`)

Execute approved promotions and retirements strictly in order:

1. Write or update approved durable destinations first, then read back and verify them.
2. Repair approved navigation/indexes (`context.md`, `adr/INDEX.md`, `lessons.md` trigger index) and incoming references second.
3. Delete or retire eligible sources last.

Account for **every file in scope** with one disposition (`retained`, `modified`, `merged`, or `deleted`). List newly created durable destinations separately, confirm zero introduced dangling references, and report a no-op when nothing needs changing.
