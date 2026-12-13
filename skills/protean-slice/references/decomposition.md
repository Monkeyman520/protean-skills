# Decomposition guide

## Choose boundaries

- Prefer a narrow end-to-end behavior with a check the next worker can reproduce. For non-code work, define a reviewable deliverable and its acceptance test.
- Split by independently verifiable contracts, lifecycle, or risk, not layer, file count, or a target number of agents. Keep setup with its first consumer unless several consumers or an independent rollout justify a separate task.
- Separate shared writers before adding artificial order. Give a common registry to one owner, or make integration a distinct verifiable task. Disjoint files alone do not prove independence.
- A task is small enough when a fresh worker can understand the inputs, act within the boundary, and return evidence. Merge tightly coupled tasks if splitting leaves neither verifiable.

## Expand, migrate, contract

1. **Expand:** Introduce a compatible new contract without breaking old consumers. Verify both forms.
2. **Migrate:** Move independent consumers in bounded batches. Each depends on expansion. Identify overlapping writers, resources, and validation needs.
3. **Contract:** Remove the old form only after all migrations and a check for remaining consumers. Keep the old form if readiness is uncertain.

## Relationships and revisions

A hard dependency prevents starting. A verification prerequisite prevents final acceptance, not independent work. Avoid mutual final checks: extract one integration task depending on both locally verifiable results. Keep file and resource conflicts separate from either kind of edge.

Use one `tasks.md` for compact tasks. Prefer `tasks/` when separate handoffs materially reduce context or editing collisions. Its README indexes IDs, outcomes, links, and retired IDs; individual files own the definitions. Keep retired IDs visible in either layout. Do not silently convert an existing layout.

Trace changed requirements to their consumers. Preserve stable IDs for unchanged outcomes. Give replacement work fresh IDs; document supersession and update references within permission. Report any dependent schedule that needs refreshing.
