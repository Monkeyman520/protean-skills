"""Read a local Git candidate without refreshing the index or running worktree filters."""

import hashlib
import json
import os
import re
import stat
import subprocess
import sys
from pathlib import Path


class Refusal(ValueError):
    pass


def require(ok, reason="invalid_input"):
    if not ok:
        raise Refusal(reason)


def git(*args, optional=False):
    proc = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "--no-replace-objects",
            "--no-lazy-fetch",
            "-c",
            "core.fsmonitor=false",
            "-c",
            "core.untrackedCache=false",
            *args,
        ],
        check=False,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        timeout=30,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    )
    if optional and proc.returncode == 1:
        return None
    require(proc.returncode == 0, "git_error")
    return proc.stdout


def records(*args):
    data = git(*args).decode()
    require(not data or data.endswith("\0"), "unsupported_state")
    return data.split("\0")[:-1]


def digest(*fields):
    h = hashlib.sha256()
    for field in fields:
        h.update(field.encode() + b"\0")
    return h.hexdigest()


def fingerprint(entries):
    return digest(*(item for p in sorted(entries) for item in (p, entries[p])))


def legal(path):
    return (
        isinstance(path, str)
        and path
        and "\0" not in path
        and "\\" not in path
        and not re.match(r"^[a-zA-Z]:", path)
        and all(
            part not in ("", ".", "..") and part.lower() != ".git"
            for part in path.split("/")
        )
    )


def disk_entry(name, algo, tracked_mode):
    path = Path(name)
    try:
        for parent in path.parents:
            require(
                not parent.is_symlink()
                and not getattr(parent, "is_junction", lambda: False)(),
                "unsupported_path",
            )
        info = path.lstat()
        require(stat.S_ISREG(info.st_mode), "unsupported_path")
        require(info.st_size <= 64 * 1024 * 1024, "file_too_large")
        data = path.read_bytes()
    except (FileNotFoundError, NotADirectoryError):
        return None
    require(info.st_size == len(data), "drift")
    mode = "100755" if info.st_mode & stat.S_IXUSR else "100644"
    if os.name == "nt":
        mode = tracked_mode or "100644"
    blob = hashlib.new(algo, f"blob {len(data)}\0".encode() + data).hexdigest()
    return mode + ":" + blob


def identity():
    branch = git("symbolic-ref", "--quiet", "HEAD", optional=True)
    head = git("rev-parse", "--verify", "--quiet", "HEAD", optional=True)
    return (
        branch.decode().rstrip("\n") if branch else None,
        head.decode().strip() if head else None,
    )


def snapshot():
    require(
        not any(
            k in os.environ
            for k in (
                "GIT_DIR",
                "GIT_WORK_TREE",
                "GIT_INDEX_FILE",
                "GIT_COMMON_DIR",
                "GIT_OBJECT_DIRECTORY",
                "GIT_ALTERNATE_OBJECT_DIRECTORIES",
            )
        ),
        "repository_override",
    )
    root, directory, algo = (
        git(
            "rev-parse", "--show-toplevel", "--absolute-git-dir", "--show-object-format"
        )
        .decode()
        .rstrip("\n")
        .split("\n")
    )
    require(
        Path(root).resolve() == Path.cwd().resolve() and algo in ("sha1", "sha256"),
        "wrong_root",
    )
    branch, head = identity()
    require(branch or head, "git_error")
    markers = [
        "MERGE_HEAD",
        "REBASE_HEAD",
        "CHERRY_PICK_HEAD",
        "REVERT_HEAD",
        "BISECT_START",
        "rebase-merge",
        "rebase-apply",
        "sequencer",
        "index.lock",
        "HEAD.lock",
    ]
    blocked = [m for m in markers if (Path(directory) / m).exists()]
    if not branch:
        blocked.append("detached")
    base, index, work = {}, {}, {}
    if head:
        for row in records("ls-tree", "-r", "-z", head):
            meta, name = row.split("\t", 1)
            mode, kind, oid = meta.split()
            require(kind == "blob" and legal(name), "unsupported_tree")
            base[name] = mode + ":" + oid
    untracked = []
    for row in records(
        "ls-files", "-v", "--stage", "-z", "--cached", "--others", "--exclude-standard"
    ):
        if row.startswith("? "):
            name = row[2:]
            untracked.append(name)
        else:
            meta, name = row.split("\t", 1)
            flag, mode, oid, stage = meta.split()
            require(stage == "0", "conflict")
            require(flag == "H" and mode in ("100644", "100755"), "unsupported_index")
            index[name] = mode + ":" + oid
        require(legal(name), "unsupported_path")
        entry = disk_entry(name, algo, index.get(name, "")[:6])
        if entry is not None:
            work[name] = entry
        elif name not in index:
            raise Refusal("drift")
    staged = sorted(
        p for p in base.keys() | index.keys() if base.get(p) != index.get(p)
    )
    # Intent-to-add appears as an empty entry, not a real staged addition.
    selected = records(
        "diff",
        "--cached",
        "--no-ext-diff",
        "--no-textconv",
        "--no-renames",
        "--ita-invisible-in-index",
        "--ignore-submodules=none",
        "--name-only",
        "-z",
        "--",
    )
    require(staged == sorted(selected), "unsupported_index")
    unstaged = sorted(p for p in index if index[p] != work.get(p))
    partial = sorted(set(staged) & (set(unstaged) | set(untracked)))
    require((branch, head) == identity(), "drift")
    repo, tree, disk = digest(root, directory), fingerprint(index), fingerprint(work)
    token = digest(repo, branch or "", head or "", tree, disk, *blocked)
    return {
        "repo": repo,
        "branch": branch,
        "head": head,
        "blocked": blocked,
        "index": tree,
        "work": disk,
        "fingerprint": token,
        "staged": staged,
        "unstaged": unstaged,
        "untracked": sorted(untracked),
        "partial": partial,
    }


def run(request):
    require(isinstance(request, dict))
    op = request.get("op")
    shapes = {
        "snapshot": set(),
        "compare": {"fingerprint"},
        "validate": {"fingerprint", "paths", "message"},
        "verify": {"receipt"},
    }
    require(
        isinstance(op, str) and op in shapes and set(request) == shapes[op] | {"op"}
    )
    for key in ("fingerprint", "receipt"):
        if key in request:
            require(
                isinstance(request[key], str)
                and re.fullmatch("[0-9a-f]{64}", request[key])
            )
    if op == "validate":
        paths, message = request["paths"], request["message"]
        require(
            isinstance(paths, list)
            and paths
            and all(map(legal, paths))
            and len(set(paths)) == len(paths)
        )
        require(
            isinstance(message, str)
            and message.strip()
            and "\0" not in message
            and "\r" not in message
            and not message.endswith("\n")
        )
    state = snapshot()
    if op == "compare":
        require(state["fingerprint"] == request["fingerprint"], "drift")
    if op in ("validate", "verify"):
        require(not state["blocked"], "blocked")
    if op == "validate":
        require(state["fingerprint"] == request["fingerprint"], "drift")
        require(sorted(paths) == state["staged"], "scope_mismatch")
        return {
            "ok": True,
            "receipt": digest(state["fingerprint"], message),
            "state": state,
        }
    if op == "verify":
        require(state["head"] and not state["staged"], "commit_mismatch")
        raw = git("cat-file", "commit", state["head"]).decode()
        headers, body = raw.split("\n\n", 1)
        parents = [
            line[7:] for line in headers.split("\n") if line.startswith("parent ")
        ]
        require(len(parents) <= 1, "commit_mismatch")
        prior = digest(
            state["repo"],
            state["branch"],
            parents[0] if parents else "",
            state["index"],
            state["work"],
        )
        require(
            digest(prior, body.removesuffix("\n")) == request["receipt"],
            "commit_mismatch",
        )
        require(identity() == (state["branch"], state["head"]), "drift")
    return {"ok": True, "state": state}


def unique_object(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs))
    return obj


def main():
    try:
        request = json.loads(
            sys.stdin.buffer.read().decode(), object_pairs_hook=unique_object
        )
        result = run(request)
    except Refusal as error:
        result = {"ok": False, "error": str(error)}
    except (UnicodeError, ValueError, RecursionError):
        result = {"ok": False, "error": "invalid_input"}
    except (OSError, subprocess.SubprocessError):
        result = {"ok": False, "error": "io_error"}
    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
