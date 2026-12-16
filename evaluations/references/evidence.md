# Evidence and attribution

Record only the minimum facts needed to reproduce or judge a run. Keep evidence inline unless storage was specifically authorized. Use sanitized relative paths, synthetic identifiers, and stable versions. Never retain personal transcripts, credentials, private values, or unredacted screenshots.

| Evidence class | Establishes | Does not establish |
| --- | --- | --- |
| `static` | A file, reference, or explicit instruction exists | The agent followed it |
| `simulation` | A reasoned or scripted response to controlled assumptions | Real platform behavior or live independence |
| `deterministic` | An observed command, script, test, or state comparison under recorded conditions | Which reasoning or Skill caused it |
| `agent` | What the actual subject did under the recorded conditions | General reliability across unseen models or environments |

An agent trial may use deterministic checks for its verdict. Label the sources separately. A scenario definition, expected value, or template is never execution evidence.

## Capture sequence

1. **Before:** record run, case, attempt, target revision plus local changes, environment, available tools, fixture digest, role isolation, user grant, exclusions, selected checks, and stop conditions. Capture relevant content and untracked state, not just timestamps. For Git include branch, HEAD, complete index, working changes, and protected selections.
2. **During:** identify actions and their owner, worker handles, relevant inputs, actual tool returns, questions and approvals tied to versions, resource use, interruptions, and retries. Distinguish requested starts from confirmed starts. A missing trace is not evidence of absence.
3. **After:** compare affected and protected paths, commands, assertions, outputs, and remaining effects. Count matched tests and inspect omissions. For commits check actual parent, tree, message, index, and residual work. For prohibitions inspect action records as well as final state; a reverted edit still occurred.
4. **Judge:** link each expectation and exclusion to an observation or an explicit gap. Test the strongest alternative explanation before attributing a result to a Skill. Separate fixture, host, tool, agent, and instruction defects. Record counterexamples and retest triggers.

## Measurement

Use a common clock and explicit start/end boundaries. Separate user waits and environment setup from execution. Record actual token counts only when reported, including whether worker usage is included. Define tool and file-read counting rules before comparison. Distinguish failed calls, retries, redundant reads, and useful checks. Unknown metrics stay null, never zero.

Compare matched versions and equivalent scopes. Invalidate only evidence affected by a material change to the target, constraints, tools, environment, fixture, or source. Carry prior evidence by reference with its original ID and version. Do not count a reused result as a second successful run. Preserve evidence of failed attempts even when later trials succeed.

## Matched cost evidence

Before dispatch, verify actual isolation and freeze one access mode for both sides. Default to `enforce`. In `enforce`, check each requested path before access and log denials. In `audit`, disclose the lack of interception and require explicit batch-specific consent, adequate isolation and complete request and result traces. Audit cannot replace a mandatory preventive control. If the approved mode or evidence is unavailable, pause; never silently switch modes.

Check workspace containment, case allowlists and actual access separately. Include probes, refusals, failed paths, references and delegated steps. In audit mode report interception counts as null and describe only what was observed. Keep sanitized evidence, not private traces or reasoning.

For [cost and efficiency v2](cost-efficiency.md), include retries and authorized child work exactly once:

- **Output tokens:** use platform-reported output across all turns, including any generation already charged by the platform. Avoid double counting worker totals. Do not estimate tokens from text.
- **Delivered characters:** count Unicode code points after normalizing line endings to LF. Include questions, formatting and actual resends. Deduplicate log mirrors by message ID; exclude undelivered wrap-up, internal handoffs and tool traffic. Do not move delivery into files to lower counts.
- **Active seconds:** measure start through final return or stop on one clock. Include tools, calculators, child steps and wrap-up. Subtract only evidenced external waits (user, reference delivery or coordinator delays), merging overlapping intervals and retaining actual execution time. Report setup and queue time separately. Mark unreconciled measurements null.
