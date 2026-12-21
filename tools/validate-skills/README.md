# Validate the Protean collection

This is a read-only repository maintenance check, not a Skill, installer, or execution engine. Run either command from the repository root (Python 3.12+ preferred; Node.js 22+ alternative):

```sh
python -B tools/validate-skills/validate.py
node tools/validate-skills/validate.mjs
```

Pass an optional repository directory, not its `skills/` directory, to check another authorized checkout. By default the checker inventories `skills/` in this tool's repository. Repository mode requires `skill-manager` and resolves declared children against the collection.

## Standalone packages

```sh
python -B tools/validate-skills/validate.py --packages DIR
node tools/validate-skills/validate.mjs --packages DIR
```

Point `DIR` at the output **parent**, not an individual package. Each immediate directory needs one `<name>/SKILL.md`. The optional folder prefix `_protean__skills__` is stripped for name checks only; front matter and child declarations still use the original names. Empty outputs, nested entrypoints, duplicate names and a top-level `_shared/` tree are errors.

One package is enough, including `skill-manager` alone. The checker does not require sibling packages, but still checks declarations, cycles among available definitions and Loop mappings. Local links in each package's Markdown must resolve to files **inside that package**, including links from copied references. Use `references/shared/orchestration.md` in an orchestrator entrypoint instead of the repository path. The checker examines the output as supplied; it does not build packages, compare copies against sources or prove that the output collection is complete.

In either mode, use a stable local tree. The checker reads UTF-8 Markdown and does not follow symbolic links or junctions, fetch URLs, run examples, or load Skill code. It does not lock files against concurrent changes.

## Results

Both entry points emit one JSON object. The summary provides informational counts. Each finding has a relative path, level, code, and detail. Exit 0 means valid for the supported checks, including possible warnings. Exit 1 means an error or unverified input; inspect all findings before acting.

- **error**: invalid directory, missing definition, invalid required metadata, ambiguous name, unsafe path, missing section, placeholder, broken link, dependency violation, obvious manager invocation, or inconsistent Loop mapping.
- **warning**: an empty support directory, a file without an incoming inline link, or a definition over 60 atomic or 100 orchestration lines. Review rather than delete automatically.
- **unverified**: unsupported YAML. Inspect with a trusted parser before accepting the metadata. A partial check is not success.

## Supported conventions

Use a front matter block between lines containing three hyphens. The collection profile recognizes name, description, and metadata with a two-space indented type. Use simple English plain strings or JSON double-quoted strings. Block scalars, aliases, extra fields and complex YAML need separate review. The manager is exempt from business naming, type and section rules.

A backtick-quoted full business Skill name in the main body declares a child. Atomic definitions cannot declare children. Orchestrators must declare at least one and include a direct inline link such as `[Guide](../_shared/references/orchestration.md)` after front matter. The label is arbitrary. A bare path, an image or a link in another file does not count.

These three definitions must be orchestrators when present. Their minimum children are listed without the `protean-` prefix:

| Orchestrator | Required children |
| --- | --- |
| protean-genesis | work, test, review, check, verify |
| protean-work | implement, loop, test, review, check, verify |
| protean-loop | implement, test, review, check, verify |

Loop table actions must match declared names except for repair (implement) and human (no Skill). Keep names and action keys literal. Manager calls are checked by common imperative, arrow, and table patterns, not full natural-language interpretation.

The checker looks for these exact level-two headings in `_shared/references/` (or each package's `references/shared/`) when the files exist:

- `execution.md`: `## Execution contract and handoffs`.
- `orchestration.md`: `## Classify before editing`, `## Assign gates once`, `## Invoke real Skills`, `## Preserve the route`, `## Report evidence once`.

## Limits

Use simple one-line inline Markdown links in `.md` files with literal relative POSIX paths. Fragments are ignored; HTTP(S) and mailto targets are skipped. The scanner is not a Markdown renderer: it does not validate anchors, decode URLs or support reference-style links, titles, complex nesting or multiline syntax. Contract declarations exclude ordinary fenced examples and HTML comments. General link and dependency scans can also flag examples. Headings and child names establish structure, not what the prose says.

These checks cannot prove runtime permissions, delegation behavior, adequate coverage, or freedom from semantic overlap. Do not switch engines to override a finding.

## Tests

```sh
python -B tools/validate-skills/tests/test_validate.py --parity
node tools/validate-skills/tests/test_validate.mjs
```

Both suites build and remove disposable repository and package trees from `tests/cases.json`. The Python parity run compares complete reports and checks the Node CLI exit status. Omit the parity flag for Python alone. Directory link creation can require host permission; the Python suite reports a skip if unavailable. No installation or agent execution is needed.
