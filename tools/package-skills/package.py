"""Build self-contained Skill trees without following source links."""

import argparse
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import posixpath
import re
import stat
import unicodedata
from zipfile import ZipFile


DEFAULT_SOURCE = Path(__file__).absolute().parents[2] / "skills"
SKILL = re.compile(r"protean-[a-z0-9]+(?:-[a-z0-9]+)*|skill-manager")
# Like the validators, stop at the next link opener or line boundary.
LINK = re.compile(r"\]\(((?:(?!\]\()[^)\r\n])+)\)")
REMOTE = re.compile(r"(?:https?://|mailto:)", re.I)
SHARED = PurePosixPath("_shared/references")


def check_name(name):
    # Even archives built on Unix must be safe to extract on Windows.
    if (not name or name.endswith((" ", ".")) or PureWindowsPath(name).is_reserved()
            or re.search(r'[<>:"/\\|?*\x00-\x1f]', name)):
        raise ValueError(f"unsafe path component: {name!r}")


def checked_mode(path):
    info = path.lstat()
    if (stat.S_ISLNK(info.st_mode)
            or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise ValueError(f"symlink, junction or reparse point: {path}")
    if stat.S_ISREG(info.st_mode) and info.st_nlink > 1:
        raise ValueError(f"hard link: {path}")
    return info.st_mode


def checked_directory(path):
    for part in (*reversed(path.parents), path):
        if not stat.S_ISDIR(checked_mode(part)):
            raise ValueError(f"not a directory: {part}")
    return path.resolve(strict=True)


def inventory(root):
    """Index actual spellings; never open a path supplied by Markdown."""
    files = {}
    skills = []

    def visit(folder, base):
        for child in sorted(folder.iterdir()):
            check_name(child.name)
            name = base / child.name
            mode = checked_mode(child)
            if stat.S_ISDIR(mode):
                if not base.parts and child.name != "_shared":
                    if not SKILL.fullmatch(child.name):
                        raise ValueError(f"unexpected source directory: {name}")
                    skills.append(child.name)
                visit(child, name)
            elif not stat.S_ISREG(mode):
                raise ValueError(f"not a regular file: {name}")
            elif base.parts:
                if child.name.casefold() == "skill.md" and len(name.parts) != 2:
                    raise ValueError(f"nested entrypoint: {name}")
                files[name] = child.read_bytes()

    visit(root, PurePosixPath())
    if not skills:
        raise ValueError("no Skill directories found")
    for skill in skills:
        if PurePosixPath(skill, "SKILL.md") not in files:
            raise ValueError(f"missing {skill}/SKILL.md")
    return skills, files


def directories(files):
    return {folder for path in files for folder in path.parents}


def resolve_link(document, raw, files, folders):
    """Resolve against a virtual tree, refusing even temporary root escapes."""
    path, marker, fragment = raw.partition("#")
    if not path or REMOTE.match(path):
        return None
    target = document.parent
    try:
        for part in path.split("/"):
            if target not in folders:
                raise ValueError(f"not a directory: {target}")
            if part == "..":
                if not target.parts:
                    raise ValueError("escapes root")
                target = target.parent
            elif part != ".":
                check_name(part)
                if "%" in part or any(c.isspace() for c in part):
                    raise ValueError("use literal paths without encoding or whitespace")
                target /= part
        if target not in files:
            raise ValueError("missing dependency")
    except ValueError as exc:
        raise ValueError(f"{document}: {raw!r}: {exc}") from exc
    return target, marker + fragment


def destination(owner, source):
    if source.parts[0] == owner:
        return source.relative_to(owner)
    if source.parts[0] == "_shared":
        if source.parent != SHARED or source.suffix.lower() != ".md":
            raise ValueError(f"unsupported shared dependency: {source}")
        return PurePosixPath("references/shared", source.name)
    if source.name.casefold() == "skill.md":
        raise ValueError(f"cannot embed another entrypoint: {source}")
    return "references" / source


def build_skill(owner, files, folders):
    # Use source paths as work items so cycles and multiple incoming links
    # share one copy. Keep provenance until all collisions have been checked.
    pending = [p for p in files if p.parts[0] == owner]
    seen = set()
    paths = {}
    package = {}

    def rewrite(match):
        link = resolve_link(source, match[1], files, folders)
        if link is None:
            return match[0]
        target, fragment = link
        pending.append(target)
        try:
            mapped = destination(owner, target)
        except ValueError as exc:
            raise ValueError(f"{source}: {exc}") from exc
        relative = posixpath.relpath(str(mapped), str(dest.parent))
        if match[1].partition("#")[0].removeprefix("./") == relative:
            return match[0]
        return f"]({relative}{fragment})"

    while pending:
        source = pending.pop()
        if source in seen:
            continue
        seen.add(source)
        dest = destination(owner, source)
        for path in (*dest.parents, dest):
            key = unicodedata.normalize("NFC", str(path).casefold())
            if key in paths and (paths[key] != path or path == dest or path in package):
                raise ValueError(f"{owner}: path collision at {path}")
            paths[key] = path
        data = files[source]
        if dest.suffix.lower() == ".md":
            data = LINK.sub(rewrite, data.decode("utf-8")).encode("utf-8")
        package[dest] = data

    validate_package(package)
    return package


def validate_package(package):
    # Second pass has no access to source files or sibling packages.
    folders = directories(package)
    for path, data in package.items():
        if path.suffix.lower() == ".md":
            for match in LINK.finditer(data.decode("utf-8")):
                resolve_link(path, match[1], package, folders)


def package(source, output, zipped):
    source = checked_directory(source.absolute())
    parent = checked_directory(output.absolute().parent)
    check_name(output.name)
    output = parent / output.name
    if parent.is_relative_to(source):
        raise ValueError("output must be outside the source")
    if os.path.lexists(output):
        raise ValueError(f"output already exists: {output}")

    skills, files = inventory(source)
    folders = directories(files)
    tree = {}
    for owner in skills:
        for path, data in build_skill(owner, files, folders).items():
            tree[owner / path] = data

    if zipped:
        with ZipFile(output, "x") as archive:
            for path in sorted(tree):
                archive.writestr(str(path), tree[path])
    else:
        output.mkdir()
        for path in sorted(tree):
            file = output / path
            file.parent.mkdir(parents=True, exist_ok=True)
            with file.open("xb") as stream:
                stream.write(tree[path])


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--output", type=Path, required=True, help="new directory or ZIP path")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE, help="skills directory")
    parser.add_argument("--zip", action="store_true", help="write one ZIP instead of a directory")
    args = parser.parse_args()
    try:
        package(args.source, args.output, args.zip)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
