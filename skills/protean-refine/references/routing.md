# Refinement routing

## Decide how far to go

Use these landmarks internally, not as gates or a percentage score:

- **Idea**: the request names a direction but not the problem.
- **Defined**: the user, problem, and outcome are understood.
- **Scoped**: boundaries and non-goals are clear.
- **Decided**: material choices for the requested outcome are settled.
- **Specified**: observable requirements and checks are available.

Skip irrelevant landmarks. A short answer may be enough. A request to discuss a design does not imply a spec, saved notes, tickets, or code.

## Route by missing information

| Missing input | Specialist and return contract |
| --- | --- |
| Existing project evidence | `protean-context` returns the smallest relevant brief with paths. Use direct reads for a known fact. |
| Intent or priority | `protean-clarify` returns settled choices, exclusions, and blockers. |
| External or complex factual evidence | `protean-research` returns cited findings, applicability, and gaps. Avoid repeating a sufficient investigation. |
| Meaning of existing feedback | `protean-feedback` returns observations and candidate needs, not accepted requirements. |
| An absent stakeholder's answer | `protean-questionnaire` returns a draft for the user to share. Stop the dependent branch until actual answers arrive. |
| Alternatives | `protean-ideate` returns distinct options and low-cost checks. |
| Confidence in a premise | `protean-grill` returns counterexamples and accepted or unresolved risks. Route disputed facts to investigation, preferences to the user. |
| A choice among alternatives | `protean-decide` returns a recommendation, trade-offs, and reversal conditions. Ask the decision maker to settle material choices. |
| An explicitly requested contract | `protean-spec` returns a draft or verified specification with status. Check it against sources before delivery. |
| Authorized durable updates | `protean-record` returns verified paths, skipped changes, and blockers. Do not ask it to rewrite an artifact just saved by its owner. |

## Manage rounds

Pass through `single`, `batch`, or `adaptive` (default). Group only questions whose prerequisites are known. For example, once users rule out guest checkout, remove guest-only questions. Preserve partial answers and exceptions. After repeated rounds without narrowing the problem, offer a smaller scope or stop with a specific blocker.

A child may return a new gap. Reopen only the affected decision, then recheck dependent claims and the chosen endpoint. Never expand a narrow request into a full interview.

## Keep authority scoped

- Treat discussion-only as no writes. A request to save a spec covers that file alone. A request for ongoing notes covers only the agreed content and destinations.
- At a recording boundary, gather new settled decisions and confirmed needs once. Leave unresolved assumptions out of settled records. Recheck an uncertain write before retrying. Report pending items separately from the discussion outcome.
- Keep steps sequential when one consumes another's answer. Choose one dispatch owner for independent research tracks. If research owns dispatch, do not also launch workers here. Workers never delegate. As owner, prefer authorized subagents, then equivalent workers. Require disjoint read-only scopes and one coordinator for synthesis. Disclose serial fallback; stop if parallelism is mandatory and unavailable.
- When tools or sources are missing, state what could not be checked. A substitute must satisfy the same evidence and permission limits. If the user requires a particular specialist, do not substitute for it.
