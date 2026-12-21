"""Check the local Protean collection without loading or executing any Skill."""

import json
import os
import posixpath
import re
import sys
from pathlib import Path

MANAGER = "skill-manager"
CHILD = re.compile(r"\x60(protean-[a-z0-9-]+)\x60")
SECTIONS = ("Inputs", "Scope", "Workflow", "Outputs")
GATES = ("test", "review", "check", "verify")
CORE = {
    "protean-genesis": ("work", *GATES),
    "protean-work": ("implement", "loop", *GATES),
    "protean-loop": ("implement", *GATES),
}
CONTRACTS = {
    "execution.md": ("Execution contract and handoffs",),
    "orchestration.md": (
        "Classify before editing",
        "Assign gates once",
        "Invoke real Skills",
        "Preserve the route",
        "Report evidence once",
    ),
}
PREFIX = "_protean__skills__"


def structure(lines):
    """Exclude HTML comments and fenced examples from contract declarations."""
    text = re.sub(r"<!--.*?(?:-->|\Z)", " ", "\n".join(lines), flags=re.S)
    fence = ""
    for line in text.split("\n"):
        marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if fence:
            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = ""
        elif marker:
            fence = marker[1]
        elif not line.startswith(("    ", "\t")):
            yield line


def has_link(lines, expected):
    for line in lines:
        prose = re.sub(r"\x60+[^\x60]*\x60+", " ", line)
        for link in re.findall(r"(?<![!\\])\[[^\[\]]+\]\(([^)]+)\)", prose):
            if link.partition("#")[0] == expected:
                return True
    return False


def header(lines, report):
    """Recognize only the collection's small metadata profile, not arbitrary YAML."""
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        report("invalid-header")
        return None
    fields = {}
    nested = False
    for line in lines[1 : lines.index("---", 1)]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line == "metadata:":
            key, value = "metadata", ""
            nested = True
        else:
            match = re.fullmatch(r"(name|description|  type): +(.*)", line)
            if not match or (match[1] == "  type" and not nested):
                report("unsupported-yaml", level="unverified")
                return None
            key, value = match[1].strip(), match[2].strip()
            nested = key == "type"
            if value.startswith('"'):
                try:
                    value = json.loads(value)
                    value.encode()
                except (ValueError, AttributeError):
                    report("unsupported-yaml", level="unverified")
                    return None
            elif value and (
                not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9 .,;_()/+-]*", value)
                or value.lower() in {"null", "true", "false", "yes", "no", "on", "off"}
                or value[0].isdigit()
            ):
                report("unsupported-yaml", level="unverified")
                return None
        if key in fields:
            report("duplicate-field", key)
            return None
        fields[key] = value
    return fields


def cycles(graph, locations, add):
    # Iterative DFS: report a back edge without following missing dependencies.
    visited, active = set(), set()
    for start in sorted(graph):
        stack = [(start, False)]
        while stack:
            k, leaving = stack.pop()
            if leaving:
                active.remove(k)
            elif k in active:
                add(locations[k] + "/SKILL.md", "cycle", k)
            elif k not in visited:
                visited.add(k)
                active.add(k)
                stack.append((k, True))
                stack.extend((dep, False) for dep in sorted(graph.get(k, ())))


def validate(root, packages=False):
    base = Path(os.path.abspath(root))
    if not packages:
        base /= "skills"
    shared = "references/shared/" if packages else "_shared/references/"
    contracts = {shared + file: sections for file, sections in CONTRACTS.items()}
    orchestration = ("" if packages else "../") + shared + "orchestration.md"
    findings = []
    summary = {
        "skills": 0,
        "atomic": 0,
        "orchestrators": 0,
        "managers": 0,
        "errors": 0,
        "warnings": 0,
        "unverified": 0,
    }

    def add(path, code, detail="", level="error"):
        findings.append({"path": path, "code": code, "detail": detail, "level": level})
        summary[
            {"error": "errors", "warning": "warnings", "unverified": "unverified"}[
                level
            ]
        ] += 1

    files, folders, docs, referenced = set(), set(), {}, set()

    def logical_name(folder):
        return folder.removeprefix(PREFIX) if packages else folder

    def walk(folder):
        rel = folder.relative_to(base).as_posix()
        try:
            entries = sorted(folder.iterdir(), key=lambda entry: entry.name)
        except OSError:
            add(rel, "unreadable")
            return
        if not entries and "/" in rel:
            add(rel, "empty-directory", level="warning")
        seen = set()
        for entry in entries:
            key = entry.relative_to(base).as_posix()
            if entry.name.lower() in seen:
                add(key, "name-collision")
            seen.add(entry.name.lower())
            try:
                if entry.is_symlink() or entry.is_junction():
                    add(key, "unsafe-path")
                elif entry.is_dir():
                    if packages and key == "_shared":
                        add(key, "unexpected-shared")
                        continue
                    if folder == base and entry.name != "_shared":
                        folders.add(entry.name)
                    walk(entry)
                elif entry.is_file():
                    if packages and entry.name == "SKILL.md" and key.count("/") != 1:
                        add(key, "unexpected-entrypoint")
                    files.add(key)
                    if key.endswith(".md"):
                        docs[key] = entry.read_text(encoding="utf-8").splitlines()
                else:
                    add(key, "unsafe-path")
            except UnicodeError:
                add(key, "invalid-utf8")
            except OSError:
                add(key, "unreadable")

    if any(p.is_symlink() or p.is_junction() for p in [*reversed(base.parents), base]):
        add(".", "unsafe-path")
    elif not base.is_dir():
        add(".", "missing-packages" if packages else "missing-skills")
    else:
        walk(base)
        if packages and not folders:
            add(".", "missing-packages")
        if not packages and MANAGER not in folders:
            add(MANAGER, "missing-manager")
    graph, locations, names = {}, {}, set()
    for folder in sorted(folders):
        name = logical_name(folder)
        path = folder + "/SKILL.md"
        manager = name == MANAGER
        if not manager and (
            len(name) > 64
            or not re.fullmatch(r"protean-[a-z0-9]+(?:-[a-z0-9]+)*", name)
        ):
            add(path, "invalid-name")
        if path not in files:
            add(path, "missing-skill")
            continue
        summary["skills"] += 1
        if path not in docs:
            continue
        lines = docs[path]
        fields = header(
            lines, lambda *args, target=path, **kwargs: add(target, *args, **kwargs)
        )
        if fields is None:
            continue
        declared = fields.get("name", "")
        if name != declared:
            add(path, "name-mismatch")
        if declared in names:
            add(path, "name-collision")
        names.add(declared)
        desc = fields.get("description", "")
        if not desc.strip() or len(desc) > 1024:
            add(path, "invalid-description")
        if manager:
            summary["managers"] += 1
            continue
        kind = fields.get("type")
        if kind not in ("atomic", "orchestrator"):
            add(path, "invalid-type")
            continue
        if name in CORE and kind != "orchestrator":
            add(path, "invalid-type", "expected orchestrator")
        summary["atomic" if kind == "atomic" else "orchestrators"] += 1
        if len(lines) > (60 if kind == "atomic" else 100):
            add(path, "length", level="warning")
        for section in SECTIONS:
            if "## " + section not in lines:
                add(path, "missing-section", section)
        body = lines[lines.index("---", 1) + 1 :]
        children = set(CHILD.findall("\n".join(body)))
        locations[name] = folder
        graph[name] = children
        if kind == "atomic" and children:
            add(path, "atomic-child")
        if kind == "orchestrator":
            visible = list(structure(body))
            if not has_link(visible, orchestration):
                add(path, "missing-orchestration-link", orchestration)
            declared_children = set(CHILD.findall("\n".join(visible)))
            if not declared_children:
                add(path, "no-children")
            for child in CORE.get(name, ()):
                if "protean-" + child not in declared_children:
                    add(path, "missing-core-child", "protean-" + child)
        for dep in children:
            if not packages and dep + "/SKILL.md" not in files:
                add(path, "missing-child", dep)
    cycles(graph, locations, add)
    for path, lines in docs.items():
        folder, _, local = path.partition("/")
        source = local if packages else path
        scope = folder + "/" if packages else ""
        manager = logical_name(folder) == MANAGER
        if source in contracts:
            headings = set(structure(lines))
            for section in contracts[source]:
                if "## " + section not in headings:
                    add(path, "missing-section", section)
        for line in lines:
            if not manager and "/assets/" not in path:
                if re.search(r"\{\{[^}]+\}\}|\b(?:TODO|FIXME|TBD)\b", line):
                    add(path, "placeholder")
                if re.search(
                    r"(?:^\s*(?:[-*] |\d+\. )?(?:(?:always|automatically) )?(?:call|invoke|use|run|dispatch) |(?:->|\u2192)\s*|^\|[^|]*\|\s*)\x60?skill-manager\b",
                    line,
                    re.IGNORECASE,
                ):
                    add(path, "manager-call")
            # A partial example earlier on the line must not swallow the next link.
            for tail in line.split("](")[1:]:
                destination, close, _ = tail.partition(")")
                if not close:
                    continue
                link = destination.partition("#")[0]
                if not link or re.match(r"^(?:https?://|mailto:)", link):
                    continue
                target = posixpath.normpath(
                    posixpath.join(posixpath.dirname(source), link)
                )
                if (
                    "\\" in link
                    or ":" in link
                    or target.startswith(("/", "../"))
                    or target == ".."
                ):
                    add(path, "outside-package" if packages else "outside-skills", link)
                elif scope + target not in files:
                    add(path, "broken-link", link)
                else:
                    referenced.add(scope + target)
    for path in files - referenced:
        if "/" in path and not path.endswith("/SKILL.md"):
            add(path, "unused-file", level="warning")
    if "protean-loop" in graph:
        path = locations["protean-loop"] + "/references/workflow.md"
        mapped = set()
        actions = set()
        for line in docs.get(path, []):
            if not line.startswith("| \x60"):
                continue
            cols = line.split("|")
            if len(cols) < 3:
                add(path, "action-mismatch")
                continue
            keys = re.findall(r"\x60([a-z0-9-]+)\x60", cols[1])
            deps = set(CHILD.findall(cols[2]))
            expected = {
                "protean-" + ("implement" if k == "repair" else k)
                for k in keys
                if k != "human"
            }
            if (
                expected != deps
                or actions.intersection(keys)
                or len(set(keys)) != len(keys)
            ):
                add(path, "action-mismatch", cols[1].strip())
            actions.update(keys)
            mapped.update(deps)
        if mapped != graph["protean-loop"]:
            add(path, "action-mismatch")
    findings.sort(key=lambda f: (f["path"], f["code"], f["detail"]))
    return {
        "valid": not (summary["errors"] or summary["unverified"]),
        "summary": summary,
        "findings": findings,
    }


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--packages" and args[1]:
        result = validate(args[1], packages=True)
    elif not args or (len(args) == 1 and not args[0].startswith("--")):
        result = validate(args[0] if args else Path(__file__).absolute().parents[2])
    else:
        sys.exit("usage: validate.py [repository | --packages DIR]")
    print(json.dumps(result))
    sys.exit(0 if result["valid"] else 1)
