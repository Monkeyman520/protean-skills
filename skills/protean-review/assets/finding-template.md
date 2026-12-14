# Finding record

Use one record per distinct issue. Replace the illustrative values; omit unnecessary fields. For small reviews use a short paragraph with the same evidence.

```yaml
id: F0001
title: A retry adds the same line item twice
target: "Order calculation, candidate build B"
baseline: "Build A, same order and input"
location: "src/orders.ts:82, appendLine"
origin: introduced
severity: high
confidence: confirmed
disposition: blocking
status: open
expected: "A repeated request for the same item leaves the total unchanged"
actual: "The second request increases the total from 100 to 200"
evidence:
  - "The new append path bypasses the existing item check"
  - "Same fixture on A: 100; on B: 200"
impact: "Incorrect order total after retry"
recommendation: "Preserve item identity on the retry path"
verification: "Repeat the request and confirm one line and a total of 100"
```

For uncertain findings include the missing observation and contrary evidence. Keep linked case IDs, related locations, and any later decision or recheck with its version. Never reuse an ID for a different problem.
