"""Restricted v1 evidence, not raw logs, authority, or an evaluator.

emit --retain --grant-ref ALIAS NEW_DIR < minimized.json
verify --sha256 EXTERNAL_PIN DIR

Use a private, stable parent directory. Keep the grant, alias map, reviewed
source manifest and trusted inventory pin outside the bundle.
"""

import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True

import trace  # Sibling v1 wire validator, not the reducer.


MANIFEST = "run-manifest.json"
ASSERTIONS = "assertions.json"
EVENTS = "execution-trace.jsonl"
INDEX = "evidence-index.json"
RESULT = "evaluation-result.json"
INTEGRITY = "integrity.json"
NAMES = {MANIFEST, ASSERTIONS, EVENTS, INDEX, RESULT, INTEGRITY}


def require(ok):
    if not ok:
        raise ValueError


def decode(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=trace.unique_object)


def encode(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False)
            + "\n").encode("ascii")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def alias(value):
    require(isinstance(value, str) and re.fullmatch("[a-z][0-9]{1,12}", value))
    return value


def fields(obj, keys):
    require(isinstance(obj, dict) and obj.keys() == set(keys.split()))


def restricted(row):
    # validate() has checked the wire types and closed enums. Narrow all
    # remaining strings, including those inside start selectors, to aliases.
    require("text" not in row)
    for key, value in row.items():
        if key == "kind":
            kinds = ("read", "write", "execute", "other") if row["event"] == "tool" else trace.KINDS
            require(value in kinds)
        elif isinstance(value, str) and key not in (
                "event", "clock", "definition_sha256", "reason", "scope", "result", "bucket"):
            alias(value)


def evidence(events, run, ids):
    require(isinstance(events, list) and len(events) >= 2)
    refs = {}
    previous = 0
    for i, row in enumerate(events):
        trace.validate(row)
        restricted(row)
        require((row["event"] == "start") == (i == 0))
        require((row["event"] == "stop") == (i == len(events) - 1))
        require(previous <= row["at"] and row["event_id"] not in refs)
        previous = row["at"]
        refs[row["event_id"]] = row["evidence_ref"]
    start = events[0]
    require(start["run_id"] == run and "complete" in events[-1])
    for wave, actors in start.get("waves", {}).items():
        alias(wave)
        for actor in actors:
            alias(actor)
    for selector in start.get("obligations", []):
        restricted(selector)
        require(selector["obligation_id"] in ids)
    return refs


def build(doc, grant):
    fields(doc, "run_manifest assertions events evaluation_result")
    manifest = doc["run_manifest"]
    fields(manifest, "schema_version run_id source_manifest_sha256 assertion_ids")
    require(type(manifest["schema_version"]) is int and manifest["schema_version"] == 1)
    require(re.fullmatch("[a-f0-9]{64}", manifest["source_manifest_sha256"]))
    run = alias(manifest["run_id"])
    ids = manifest["assertion_ids"]
    require(isinstance(ids, list) and ids and len(set(map(alias, ids))) == len(ids))
    refs = evidence(doc["events"], run, ids)

    for name, key in (("assertions", "id"), ("evaluation_result", "assertion_id")):
        section = doc[name]
        fields(section, "run_id rows")
        rows = section["rows"]
        require(section["run_id"] == run and isinstance(rows, list))
        require([row[key] for row in rows] == ids)
    for row in doc["assertions"]["rows"]:
        fields(row, "id group kind oracle_ref" + (" when" if "when" in row else ""))
        require(row["group"] in ("invocation", "gates", "independence", "continuity", "claims"))
        require(row["kind"] in ("require", "forbid"))
        alias(row["oracle_ref"])
        if "when" in row:
            alias(row["when"])
    for row in doc["evaluation_result"]["rows"]:
        fields(row, "assertion_id status event_ids")
        require(row["status"] in ("pass", "fail", "unknown", "not_applicable"))
        links = row["event_ids"]
        require(isinstance(links, list) and (links or row["status"] == "unknown"))
        require(len(set(links)) == len(links) and set(links) <= refs.keys())

    files = {
        MANIFEST: encode(dict(manifest, retention_grant_ref=alias(grant))),
        ASSERTIONS: encode(doc["assertions"]),
        EVENTS: b"".join(map(encode, doc["events"])),
        INDEX: encode(dict(run_id=run, events=refs)),
        RESULT: encode(doc["evaluation_result"]),
    }
    files[INTEGRITY] = encode(dict(schema_version=1, files={
        name: digest(data) for name, data in files.items()}))
    return files


def checked(path, directory):
    info = path.lstat()
    require(not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT)
    if directory:
        require(stat.S_ISDIR(info.st_mode))
    else:
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1)
    return info


def directory(arg, create):
    path = Path(arg)
    require(arg and path.name and ".." not in path.parts)
    if os.name == "nt":
        require(not path.anchor or re.fullmatch(r"[A-Za-z]:\\", path.anchor))
        for part in path.parts:
            if part != path.anchor:
                require(":" not in part and not part.endswith((" ", ".")))
    path = path.absolute()
    for parent in reversed(path.parents):
        checked(parent, True)
    if create:
        path.mkdir(mode=0o700)
    checked(path, True)
    return path


def read_files(path):
    require(set(os.listdir(path)) == NAMES)
    files = {}
    for name in NAMES:
        member = path / name
        info = checked(member, False)
        with member.open("rb") as stream:
            require(os.path.samestat(info, os.fstat(stream.fileno())))
            files[name] = stream.read()
    return files


def verify(path, pin):
    files = read_files(path)
    require(digest(files[INTEGRITY]) == pin)
    manifest = decode(files[MANIFEST])
    require(isinstance(manifest, dict))
    grant = manifest.pop("retention_grant_ref")
    doc = dict(run_manifest=manifest, assertions=decode(files[ASSERTIONS]),
               events=[decode(line) for line in files[EVENTS].splitlines()],
               evaluation_result=decode(files[RESULT]))
    # Byte equality also checks canonical framing and both derived files,
    # without ever interpreting inventory keys as paths or repairing anything.
    require(files == build(doc, grant))


def main(args):
    try:
        if len(args) == 5 and args[:3] == ["emit", "--retain", "--grant-ref"]:
            grant = alias(args[3])
            files = build(decode(sys.stdin.buffer.read()), grant)
            path = directory(args[4], create=True)
            for name, data in files.items():
                with (path / name).open("xb") as stream:
                    stream.write(data)
            require(read_files(path) == files)
            pin = digest(files[INTEGRITY])
            status = "emitted"
        else:
            require(len(args) == 4 and args[:2] == ["verify", "--sha256"])
            pin = args[2]
            require(re.fullmatch("[a-f0-9]{64}", pin))
            verify(directory(args[3], create=False), pin)
            status = "verified"
    except (OSError, ValueError, KeyError, TypeError, RecursionError):
        print('{"status":"rejected"}')
        return 1
    print(json.dumps(dict(status=status, sha256=pin)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
