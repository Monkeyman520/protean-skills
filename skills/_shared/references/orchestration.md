# Orchestration integrity

Choose the shortest route that satisfies every obligation. These rules govern collection flows and core edits, not permission to start them. Skill management stays exclusively with the explicitly requested repository manager; never route or delegate management through a collection flow.

## Classify before editing

Judge effects, not file count, effort or reversibility. Core changes touch runtime behavior, business rules, contracts, data, permissions, concurrency, critical paths or effective configuration. This includes behavior-preserving refactors on those paths and instructions that control agent behavior. Treat uncertainty as core until resolved.

Core edits require an authorized orchestration route unless the user explicitly waives it. A direct request for an atomic edit is not a waiver. Without a valid assignment or waiver, stop before editing and return the need for coordination. Atomic Skills never start a flow or certify its delivery. Advice and plans stop at their requested endpoint. Confirmed non-core edits may use a direct path within existing safeguards.

## Assign gates once

Before writing, establish the approach, acceptance criteria, route, owners, required independence and available capabilities within [authority](authorization.md). A brief approach can suffice; use planning for unresolved dependencies or consequential choices. Neither a shortcut nor a custom route silently removes a gate.

For core delivery, require implementation, applicable tests, engineering Review and intent Check, then Verify on the integrated result. Explain any genuinely inapplicable test; unavailable testing is not inapplicable. Keep stricter procedures such as TDD ordering and human approvals. Nested steps return their evidence and outstanding obligations to one coordinator, not another copy of the pipeline.

When test files are read-only, judge [runtime coverage and lasting safeguards](testing.md) separately. Sufficient authorized suite and probe evidence can establish current behavior; it cannot waive a required asset, method or independent gate.

Use a separate implementer for core delivery. Assign Review and Check to distinct fresh read-only workers independent of the writer, optionally in parallel on the same snapshot. For ordinary risk default to inline Verify by the eligible non-writing coordinator. For high risk, conflicts or stricter independence requirements use a separate fresh independent verifier. Changing roles in one context is not independence.

Pin the [actual baseline](execution.md) before edits. Supply both independent gates with the [comparison evidence](quality.md), not the writer's summary. Confirm access; a later verifier cannot stand in for a missing independent judgment.

## Invoke real Skills

Resolve each authorized named child from its trusted source. Bind its definition and version to the actual work:

- **inline:** load and follow the definition in this context. Reuse an already loaded identical version.
- **delegated:** confirm source, scope, role and availability before dispatch. The worker loads and follows the definition and necessary references. Verify its binding, attempt and returned evidence. Avoid preloading the same material in the parent unless needed to route safely or resolve a gap.
- **native:** verify the host invocation, resolved definition and actual result.

Never simulate invocation from a name, description or memory. Reading alone proves no execution. A native call alone proves no isolation. Workers return unmet needs to the owner; they never spawn workers.

A named step in the selected route is binding, even under time pressure. Use the authorized specialist for coverage selection or nontrivial interpretation. Only where no named step is required may a fixed, preapproved command with settled scope and assertions run directly. Check effects, version and actual results; report it as a command, never a Skill invocation. Stop on ambiguity or missing authority.

## Preserve the route

Carry the execution contract across plan approval, model or session changes, delegation and recovery. Recheck authority, current effects, remaining gates and limits before resuming. If a required definition, reference, capability or independent actor is unavailable, return `blocked` before dependent effects. Do not substitute self-review, silently downgrade or reset the budget. Missing or stale proof without a missing prerequisite is `unverified`, not a pass.

## Report evidence once

Give a compact receipt for each flow: Skill or gate, method or disposition, outcome and evidence pointer. One line can suffice. Bind proof to the inspected version and actual observation, not just a summary. After changes reopen affected gates.

Mark equivalent current proof as **reused** with its source and applicability, optional omissions as **skipped** with a reason, and explicit exceptions as **waived** with their scope. None is a fresh invocation. A receipt cannot replace evidence. Never claim complete delivery with an outstanding obligation; report only the scope actually proven.
