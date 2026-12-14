# Validate the Protean collection

This is a read-only repository maintenance check, not a Skill, installer, or execution engine. Run either command from the repository root (Python 3.12+ preferred; Node.js 22+ alternative):

```sh
python -B tools/validate-skills/validate.py
node tools/validate-skills/validate.mjs
```

Pass an optional repository directory, not its skills directory, to check another authorized checkout. The default is this tool's repository. Use a stable local checkout. The checker inventories names under `skills/`, reads UTF-8 Markdown, and does not follow symbolic links or junctions, fetch URLs, run examples, or load Skill code. It does not lock files against concurrent changes.

## Results

Both entry points emit one JSON object. The summary provides informational counts. Each finding has a relative path, level, code, and detail. Exit 0 means valid for the supported checks, including possible warnings. Exit 1 means an error or unverified input; inspect all findings before acting.

- **error**: invalid directory, missing definition, invalid required metadata, ambiguous name, unsafe path, missing section, placeholder, broken link, dependency violation, obvious manager invocation, or inconsistent Loop mapping.
- **warning**: an empty support directory, a file without an incoming inline link, or a definition over 60 atomic or 100 orchestration lines. Review rather than delete automatically.
- **unverified**: unsupported YAML. Inspect with a trusted parser before accepting the metadata. A partial check is not success.

## Supported conventions

Use a front matter block between lines containing three hyphens. The collection profile recognizes name, description, and metadata with a two-space indented type. Use simple English plain strings or JSON double-quoted strings. Block scalars, aliases, extra fields and complex YAML need separate review. The standalone manager is required and exempt from business naming, type and section rules.

Inline Markdown links are checked against the inventory, without validating anchors. Use simple relative POSIX paths. A backtick-quoted full business Skill name in the main body declares a child. Loop table actions use the matching name except for repair (implement) and human (no Skill). Keep names and action keys literal. Manager calls are checked by common imperative, arrow, and table patterns, not full natural-language interpretation.

These checks cannot prove runtime permissions, delegation behavior, adequate coverage, or freedom from semantic overlap. Do not switch engines to override a finding.

## Tests

```sh
python -B tools/validate-skills/tests/test_validate.py --parity
node tools/validate-skills/tests/test_validate.mjs
```

The shared fixture tests build disposable directories and remove them afterward. Omit the parity flag for Python alone. Directory link creation can require host permission; the Python suite reports a skip if unavailable. No installation or agent execution is needed.
