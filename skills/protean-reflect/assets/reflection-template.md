# Execution retrospective

Use only sections that change a decision. Replace the example with actual evidence. For a small episode, a few sentences are enough.

## Scope and outcome

State the requested boundary, expected result and source, actual outcome, version, and material coverage limits.

## Finding

```yaml
id: R0001
type: friction
expected: "A valid repository root is recognized"
observed: "A temporary directory was rejected under its short name"
cause: "Different path spellings were compared as strings"
confidence: confirmed
evidence:
  - "Both paths resolved to the same directory"
  - "The isolated case passed after canonical comparison"
independent_incidents: 1
existing_control: "A regression test now exercises the temporary directory"
recommendation: "Reuse the test; no additional global rule"
```

## What to carry forward

Report practices worth repeating, risks, contrary observations, and open questions. For recurrence, explain the grouping method and distinguish attempts from incidents. For efficiency, state the measured population, units, and comparison conditions. Omit unavailable metrics.
