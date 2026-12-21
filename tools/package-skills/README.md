# Package Skills

Build self-contained copies with Python 3.12 and the standard library.
Run from the repository root:

```sh
python -B tools/package-skills/package.py --output NEW_DIR [--source SKILLS_DIRECTORY] [--zip]
```

The default source is the repository's `skills/` directory, located relative
to the script. An explicit source points **at** the directory containing the
Skills, not its parent. Relative arguments use the current working directory.
Choose a new path outside the source with an existing parent. With `--zip`,
the output path is the **single ZIP file**, not a containing directory:

```sh
python -B tools/package-skills/package.py --source ./fixtures/skills --output ./packages
python -B tools/package-skills/package.py --source ./fixtures/skills --output ./packages.zip --zip
```

## Contents

Each `protean-*` directory and `skill-manager` must have a `SKILL.md`.
The directory and ZIP have identical file layouts, starting directly at
`<name>/SKILL.md`. There is no wrapper, root manifest or top-level
`_shared/`. Each package includes:

- All its own files at their original relative paths, including nested scripts,
  tests, references and binary assets.
  Build from a clean, trusted tree: untracked files under those directories are included too.
- Linked `_shared/references/<file>.md` documents at
  `references/shared/<file>.md`.
- Other linked support files under `references/<source-skill>/<original-path>`.
  For example, a link from `references/guide.md` to
  `../../protean-test-run/references/performance.md#cpu` becomes
  `protean-test-run/references/performance.md#cpu` in that guide.

Imports follow links transitively and reuse the same file on cycles. No other
Skill's entrypoint may be imported. Only linked shared documents are included.
The tool copies file contents, not empty directories or filesystem metadata.

## Link and safety rules

Scan UTF-8 Markdown for single-line inline destinations (including images
and examples in code). A partial example cannot hide the following link.
Use literal, slash-separated relative file paths with exact case, without
whitespace or percent encoding, as in the validators. Fragments are kept;
heading IDs are not checked. Fragment-only links, HTTP(S) and mailto links
are left alone. This is not a full Markdown parser: reference definitions,
link titles and balanced parentheses are not supported.

The tool indexes regular source files, builds in memory, then checks each
package's links against **only that package** before writing. Missing files,
root escapes, absolute or unsafe local links, hard links, symlinks, junctions, conflicting
destinations (including case variants) and existing outputs are errors.
Errors go to stderr with a nonzero exit status. Originals are not modified.

Use a stable source and output parent; do not change them concurrently.
Validation failures create no output. A write failure can leave a partial
output; inspect it and choose a fresh path before retrying.

## Tests

```sh
python -B -m unittest discover -s tools/package-skills/tests -v
```

Tests run the CLI against disposable synthetic directories. Junction coverage
is Windows-only; symlink tests require permission to create links.
