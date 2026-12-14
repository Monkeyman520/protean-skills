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


def cycles(graph, add):
    # Iterative DFS: report a back edge without following missing dependencies.
    visited, active = set(), set()
    for start in sorted(graph):
        stack = [(start, False)]
        while stack:
            k, leaving = stack.pop()
            if leaving:
                active.remove(k)
            elif k in active:
                add(k + "/SKILL.md", "cycle", k)
            elif k not in visited:
                visited.add(k)
                active.add(k)
                stack.append((k, True))
                stack.extend((dep, False) for dep in sorted(graph.get(k, ())))


def validate(root):
    base = Path(os.path.abspath(root)) / "skills"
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

    def walk(folder):
        rel = folder.relative_to(base).as_posix()
        try:
            entries = sorted(folder.iterdir())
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
                    if folder == base and entry.name != "_shared":
                        folders.add(entry.name)
                    walk(entry)
                elif entry.is_file():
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
        add(".", "missing-skills")
    else:
        walk(base)
        if MANAGER not in folders:
            add(MANAGER, "missing-manager")
    graph, names = {}, set()
    for name in sorted(folders):
        path = name + "/SKILL.md"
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
        summary["atomic" if kind == "atomic" else "orchestrators"] += 1
        if len(lines) > (60 if kind == "atomic" else 100):
            add(path, "length", level="warning")
        for section in SECTIONS:
            if "## " + section not in lines:
                add(path, "missing-section", section)
        body = "\n".join(lines[lines.index("---", 1) + 1 :])
        children = set(CHILD.findall(body))
        graph[name] = children
        if kind == "atomic" and children:
            add(path, "atomic-child")
        if kind == "orchestrator" and not children:
            add(path, "no-children")
        for dep in children:
            if dep + "/SKILL.md" not in files:
                add(path, "missing-child", dep)
    cycles(graph, add)
    for path, lines in docs.items():
        for line in lines:
            if not path.startswith(MANAGER + "/") and "/assets/" not in path:
                if re.search(r"\{\{[^}]+\}\}|\b(?:TODO|FIXME|TBD)\b", line):
                    add(path, "placeholder")
                if re.search(
                    r"(?:^\s*(?:[-*] |\d+\. )?(?:(?:always|automatically) )?(?:call|invoke|use|run|dispatch) |(?:->|\u2192)\s*|^\|[^|]*\|\s*)\x60?skill-manager\b",
                    line,
                    re.IGNORECASE,
                ):
                    add(path, "manager-call")
            for link in re.findall(r"\]\(([^)]+)\)", line):
                link = link.split("#")[0]
                if not link or re.match(r"^(?:https?://|mailto:)", link):
                    continue
                target = posixpath.normpath(
                    posixpath.join(posixpath.dirname(path), link)
                )
                if (
                    "\\" in link
                    or ":" in link
                    or target.startswith(("/", "../"))
                    or target == ".."
                ):
                    add(path, "outside-skills", link)
                elif target not in files:
                    add(path, "broken-link", link)
                else:
                    referenced.add(target)
    for path in files - referenced:
        if "/" in path and not path.endswith("/SKILL.md"):
            add(path, "unused-file", level="warning")
    if "protean-loop" in graph:
        path = "protean-loop/references/workflow.md"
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
    if len(sys.argv) > 2:
        sys.exit("usage: validate.py [repository]")
    result = validate(
        sys.argv[1] if len(sys.argv) == 2 else Path(__file__).absolute().parents[2]
    )
    print(json.dumps(result))
    sys.exit(0 if result["valid"] else 1)
