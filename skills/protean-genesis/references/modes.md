# Choose two independent settings

Read natural language, not just labels. Explicit limits and checkpoints always win. Ask if conflicting instructions change what may happen next.

## Decision level: when to wait

| Level | Human checkpoint |
| --- | --- |
| L0 `manual` | Wait before each major phase: requirements, planning, implementation, validation and final acceptance. One approval covers only its stated phase. |
| L1 `supervised` | Confirm the requirements and proposed plan before implementation. If execution was requested, continue through checks without routine pauses. |
| L2 `balanced` (default) | Proceed on clear requests. Ask about missing information, consequential unresolved choices or blockers, not routine technical steps. |
| L3 `autonomous` | Choose and explain reasonable in-scope defaults for unsettled implementation choices. Progress without routine questions. Pause for unclear intent, a required gate, new authority or an unsafe action. |

A missing plan is not a missing user decision. Build it from project facts. Never ask twice for a decision already made on the same scope and version.
No level grants permission or waives gates. Even in autonomous mode, leave planning with the agreed route, owners, independence, evidence, open gates and remaining limits intact. Recheck authority before execution. On a material change to an approved plan, explain the impact and wait for renewed approval.

## Delivery mode: how to advance

- `auto` (default): choose standard for a known route, agile for useful increments with feedback, goal for an uncertain path to a testable outcome. Explain the choice in one sentence.
- `standard`: plan the whole outcome proportionally, execute in dependency order, then check the integrated result.
- `agile`: choose the smallest usable slice, prove its behavior, then reorder remaining work using evidence and available feedback. Do not require a meeting after each slice unless requested.
- `goal`: fix success criteria and a finite budget. Record the starting gap, choose the highest-value next action, compare the new evidence and keep, revise or abandon the method. Continue until success or a stop condition. Never weaken a check or reset a budget to make progress appear.

For example, `goal supervised` means approve the outcome, constraints and exploration plan first, then allow changes of tactic inside that plan. `agile manual` still requires the stated checkpoints per increment.
