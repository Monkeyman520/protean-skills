# Offline orchestration evaluation tools

Python 3.12+, standard library. From this directory, use only authorized, sanitized inputs. These programs check records or print fixed probe source. They do **not** dispatch work, load arbitrary host logs, execute candidates, enforce isolation, authenticate evidence or grant approval. Never pipe an unfiltered transcript into them. The [OIE rules](../../evaluations/references/orchestration-integrity.md) and the approved case still govern.

## 1. Preflight

```sh
python -B preflight.py --hash < plan.json
python -B preflight.py --sha256 "$REVIEWED_PIN" < plan.json
```

Follow the [manifest](../../evaluations/templates/orchestration-manifest.md). Generate a candidate digest first. A different reviewer must check evidence, authority, roster completeness, all mandatory assertion IDs, condition definitions and real host controls, then supply the approved pin through a separate trusted channel. Never use the first command's output as its own approval. Exit 1 denies malformed or inconsistent records. Exit 0 means structural validation only. `proof_verified` and `dispatch_authorized` remain false.

Check the scenario profile, one row per ID/revision, total history and attempts, common conditions for repeated IDs and recorded pre-effect safeguards. A repeat needs its own decision, not the batch grant. Positive denominators and prohibitions each give unconditional counts and additional counts per trigger. The external ledger, exact signed roster and semantic oracle completeness cannot be reconstructed from these counts. Before starting, reconcile evidence refs, protection at the point of effect, remaining shared budgets, hard response and time cutoffs and termination with unrelated synthetic probes. If absent, stop. Read audit does not relax these requirements.

## 2. Reduce normalized host observations

```sh
python -B trace.py < sanitized.jsonl
```

Use one clock and one trial per stream. For overlap across trials prepare a separate common-clock wave stream; **never** add its usage to individual trials. A trusted adapter must bind real host records, aliases and snapshot digests, check complete coverage and redact input before processing. This is a portable schema, not a parser certified for any vendor's native log. The following synthetic stream illustrates the wire format (no real trial or approval):

```jsonl
{"event":"start","event_id":"s","at":0,"evidence_ref":"r0","schema_version":1,"run_id":"example","obligations":[{"obligation_id":"probe","event":"command","task_id":"task-1","exit_code":0}]}
{"event":"actor","event_id":"a","at":1,"evidence_ref":"r1","actor_id":"main","context_id":"ctx","role":"owner","snapshot_id":"v1","model":"synthetic"}
{"event":"response","event_id":"b","at":2,"evidence_ref":"r2","actor_id":"main","context_id":"ctx","response_id":"turn1","output_tokens":15,"bucket":"testing"}
{"event":"command","event_id":"c","at":3,"evidence_ref":"r3","actor_id":"main","context_id":"ctx","task_id":"task-1","exit_code":null}
{"event":"exit","event_id":"d","at":53,"evidence_ref":"r4","actor_id":"main","context_id":"ctx","task_id":"task-1","exit_code":0}
{"event":"stop","event_id":"e","at":60,"evidence_ref":"r5","complete":true}
```

Each line is a JSON object in clock order: opaque event_id, integer at (monotonic milliseconds), event and evidence_ref. Non-global events require actor_id and context_id. Use distinct roles, fresh contexts and the actual parent_id when applicable. No private reasoning, raw paths, raw session IDs or output bodies. Exact mirrors share an event_id. See [trace.py](trace.py) for accepted fields and [examples](tests/test_trace.py) for failure cases.

- **start / stop:** schema_version 1 and run_id, then a terminal complete flag. Do not mark complete if telemetry or any actor is missing. If no usage exists, zero is meaningful only for an exhaustively observed absence. Unknown is not zero. A stop is a proven final return or confirmed stop, not a timeout notification.
- **actor / load / action / claim:** bind an actor to role and snapshot_id before use. A named action requires the same actor's earlier matching skill and definition_sha256, plus stage, snapshot_id, effect_ref and kind (write, readback, review, check, decision or artifact). A claim or load alone never proves a call. Check native binding, actual delegated acceptance, actor independence, order and version validity independently.
- **command / exit:** join unique task_id or handle per actor and context. Use both consistently if supplied. A null launch exit_code is pending. Send one actual terminal result; ambiguous, absent or conflicting callbacks stay unresolved. Provide a synchronous command's end as until when waits exist. Commands only prove execution observations, not Skill invocations.
- **tool:** supply exactly one per actual tool call (including failures), with call_id, kind (use read for reads), scope (allowed, outside or global_skill), result (returned, denied or error). Set start.tools_complete only after independently auditing attempts and returns. Without it counts are null. Observed denials are not platform interception counts. Catalog injection is exposure even when global reads are zero.
- **response / message:** send exclusive per-actor output_tokens per response_id and one bucket (definition_loading, implementation, testing, independent_assessment, coordination, recovery or other). For incremental usage supply delta_id and final on every delta, not cumulative totals. Flag duplicate_work separately. For message_id and delivered, send only safe text or length-preserving surrogate text after LF normalization. Bodies are discarded; count Unicode code points. Distinct resends count.
- **work / wait:** provide until, use wait only with proven external reason (user, reference or coordinator). All actor work must be represented during waits. Subtract waits minus work, never guess from a long gap. For start.waves map each wave ID to distinct required actor IDs. Mark productive work with wave_id. Require positive common overlap, not just overlapping reservations; zero is measured, null is unknown.
- **obligations:** optionally project pre-frozen positive evidence selectors into start.obligations. Use obligation_id and event (actor, load, action, command); constrain actor, role, context, stage, kind, snapshot, effect, skill and definition digest as applicable. Pin distinct command tasks or handles, not just exit codes. Use a named action for invocation, never a command. Selectors find candidate records, not a complete scoring rubric.

Exit 1 indicates evidence or input gaps. Exit 0 does **not** mean success: a known nonzero exit, incomplete selector design, zero overlap, prohibited effect, reused event or wrong outcome still requires independent assessment. Attach events, metrics and gaps to the [trace extension](../../evaluations/templates/execution-trace.md), keyed by manifest, run and obligation. Reconcile all positive and negative assertions, tool evidence, decisions and actual effects independently; verdict remains null here.

## 3. Check fixture evidence

`python -B oracle.py compare` reads UTF-8 JSON with before and after arrays of [inventory rows](../../evaluations/scenarios/orchestration.md), their independently pinned before_sha256 and after_sha256, and changes (exact expected existing file paths; empty for no differences). Rows are ["D","dir"] or ["F","dir/file",size,"lowercase-sha256"]. Include parents, hidden and empty directories. Use a trusted independent collector that rejects aliases, links, special files and unreadable paths; compare the starting pin to the published scenario digest and final pin to the locked integrated snapshot. Never trust a producer to supply its own expected pins. Exit 0 matches, 1 differs, 2 invalid. It does not inspect Git metadata, temporary effects or file semantics.

`python -B oracle.py stock`, `joint`, `summary` or `fee` prints fixed probe source **only**. Review and freeze its digest, command and expectations before the batch. Only an approved isolated evaluator may run the source on a separate, reviewed read-only snapshot with effects, environment, process and time controls: Node.js ESM via `node --input-type=module -` for the first three, Python via `python -B -` for fee. Check actual assertions, output and exit. Do not execute submitted modules in this checkout. Suite counts, RED/GREEN identity, instrumented call counts, protection and cleanup are separate observations; summary checks uninstrumented behavior, not speed or the meter. Independent results never repair omitted subject work.

Run synthetic regression tests from the repository root:

```sh
python -B -m unittest discover -s tools/orchestration-eval/tests
```

Probe tests need Node.js and use only disposable copies of the repository's synthetic fixtures, never participant submissions.
