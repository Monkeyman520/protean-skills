# Planning routes

## Start from the strongest current input

| Starting point | Minimum useful path |
| --- | --- |
| Small, settled change | Describe the approach, one checkable unit, and verification in chat. |
| Confirmed requirements | Design the approach, define tasks, then group them if coordination adds value. |
| Existing plan | Check assumptions and coverage. Reuse adequate sections; decompose only missing work. |
| Clear tasks | Check boundaries, real prerequisites, acceptance, and conflicts. Schedule without recreating a plan. |
| Existing waves | Validate against current sources, live constraints, and evidence. Explain drift before proposing changes. |
| Interrupted or revised work | Identify affected consumers. Preserve still-valid work; flag unsupported progress. Reschedule remaining work only within authority. |

A direct request for a particular artifact overrides size heuristics. A request for advice or a review alone never authorizes edits. If the user wants only the approach, stop there.

## Specialist handoffs

- `protean-context`: ask for relevant files, current constraints, and prior decisions. Read a known source directly instead of requesting a broad scan.
- `protean-research`: request evidence for a specific unresolved fact. Reuse reliable evidence. Keep the inquiry bounded and obtain separate authority for out-of-scope investigations.
- `protean-clarify`: return material choices to the user, grouping independent questions. Do not expand a local clarification into a product redesign.
- `protean-decide`: request trade-offs, evidence, and reversal conditions. Obtain a user decision when needed.
- `protean-plan`: request an approach covering all agreed outcomes, interfaces, risks, and checks. Preserve upstream intent.
- `protean-slice`: request stable task IDs, outcomes, dependencies, write scopes, and verification. Return boundary gaps instead of inventing requirements.
- `protean-schedule`: pass current task definitions, policy, resource limits, approved checkpoints, and verified progress. Require conflict and fingerprint checks. A script cannot certify undeclared resources.
- `protean-record`: only for separately authorized knowledge updates. Do not duplicate artifacts saved by their owner.

## Coordinate changes

If a scope change invalidates a previous decision, retain the original source and ask before revising it. If a new dependency or shared writer appears, return to the narrowest affected step. Do not rerun unrelated steps or silently change the user's constraints.

For a future worker, capture task ID, goal, source, prerequisites, permitted changes, acceptance checks, and expected evidence. Keep worker results separate until an execution coordinator verifies them. No planning handoff starts a worker or changes actual progress.
