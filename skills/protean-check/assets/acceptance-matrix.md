# Acceptance matrix

Record the source version, target including local edits, comparison point, and scope. Replace the example rows; use a sentence for a single outcome.

| Source / criterion | Required outcome | Actual result | Evidence and version | Verdict | Next action |
| --- | --- | --- | --- | --- | --- |
| Export request, CSV | Download selected rows | Only selected rows present | Case TC0004, build B | satisfied | None |
| Export request, Excel | Download a workbook | Only CSV supported | Complete format registry and export handler, B | missing | Implement if authorized |
| Naming rule | Preserve non-Latin characters | No filename observation | TC0004 checks contents only | unverified | Inspect a downloaded filename |

## Reverse check

| Material change | Related obligation or support | Authority / evidence | Decision needed |
| --- | --- | --- | --- |
| New sorting preference | No clear relationship to export | Not in approved scope; origin unclear | Establish whether it belongs to this change |

Summarize applicable requirements, satisfied and unmet outcomes, evidence gaps, and conflicts. Count each criterion once and do not restate the rows in prose. List extra changes separately. Do not treat a successful sample as coverage of every format or environment.
