# Task template

Use one heading and one YAML block per task, either in a list or in its own file. The example shows an independent migration batch. Replace the example with actual evidence, omitting irrelevant fields.

## T0002 — Migrate the reporting client

```yaml
id: T0002
depends_on: [T0001]
verification_requires: []
write_targets: [src/reports/client.ts, tests/reports/client.test.ts]
shared_resources: []
```

**Source and objective:** The compatibility requirement in the approved plan calls for migrating the reporting client without changing visible totals.

**Boundary and inputs:** T0001 must expose both API versions first. Use the agreed response contract. Change only reporting; leave other callers and endpoint removal out of scope.

**Deliverable and acceptance:** All reporting calls use the new API and produce the same totals on the agreed fixtures.

**Verification:** Compare both versions against the fixtures and check for remaining legacy references in reporting. Return the changed paths, results, and any blockers.

A final integration check can list other tasks under `verification_requires` when local development is independent. If the consumer cannot even start without their output, use `depends_on` instead.
