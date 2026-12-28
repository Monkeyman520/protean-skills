# ADR format and lifecycle

Use body metadata, not YAML frontmatter, for shared decisions in `.protean/adr/`:

```markdown
# Decision title

**Status:** Active
**Date:** YYYY-MM-DD
**Applies to:** `path/or/module/`
**Enforced by:** `path/to/test-or-lint` (or `review guardrail`)
**Revisit when:** Concrete condition that invalidates this choice.

## Context

Situation, material constraints, and meaningful rejected alternatives.

## Decision

What was chosen and why.

## Consequences

- What this enables.
- What it constrains or requires.
```

| Status | Meaning |
| --- | --- |
| `Active` | Currently governs the `Applies to` scope |
| `Superseded` | Replaced by a newer decision |
| `Deprecated` | No longer applicable |

Do not track task progress (`Proposed`, `Implementing`, `Testing`, `Completed`) in ADR `Status`.

- Prefer encoding enforceable constraints in tests, types, or linters and citing them in `Enforced by`.
- Record only known rationale and alternatives; do not invent them to fill the template.
- When a decision changes, create a new superseding ADR instead of rewriting the old choice. Add bidirectional relative Markdown links pointing to the partner file in `.protean/adr/`:
  - Old record: `**Superseded by:**` followed by a relative link to `new-decision.md`
  - New record: `**Supersedes:**` followed by a relative link to `old-decision.md`
  - Mark the old record `Superseded` and remove it from `adr/INDEX.md`.

## Active ADR index (`.protean/adr/INDEX.md`)

Maintain `adr/INDEX.md` for **shared** `.protean/adr/` only (local `.protean/work/<summary>/adr/` records do not require an index). List only `Active` shared ADRs, one row per record; remove `Superseded` and `Deprecated` entries while preserving their files:

```markdown
# Active ADRs

| Decision | Applies to | Rule |
| --- | --- | --- |
| example-choice (link to `./example-choice.md`) | `src/module/` | Short binding rule enforced or reviewed for this scope. |
```
