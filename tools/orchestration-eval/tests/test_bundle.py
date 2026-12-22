"""Offline bundle contract: invented aliases and temporary directories only."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "bundle.py"
EMIT = ("emit", "--retain", "--grant-ref", "g1")
FILES = {"run-manifest.json", "assertions.json", "execution-trace.jsonl",
         "evidence-index.json", "evaluation-result.json", "integrity.json"}


def sample():
    actor = dict(actor_id="a1", context_id="c1")
    events = [
        dict(event="start", schema_version=1, run_id="r1", clock="monotonic_ms",
             tools_complete=True, usage_complete=True, messages_complete=True,
             buckets_complete=False, obligations=[
                 dict(obligation_id="o1", event="command", task_id="t1")]),
        dict(event="actor", **actor, role="p1", snapshot_id="s1"),
        dict(event="command", **actor, task_id="t1", exit_code=None),
        dict(event="exit", **actor, task_id="t1", exit_code=0, shell_exit_code=0),
        dict(event="response", **actor, response_id="u1", output_tokens=2),
        dict(event="message", **actor, message_id="m1", delivered=True, chars=4),
        dict(event="stop", complete=True),
    ]
    for i, row in enumerate(events):
        row.update(event_id=f"e{i}", evidence_ref=f"v{i}", at=i)
    return dict(
        run_manifest=dict(schema_version=1, run_id="r1", source_manifest_sha256="a" * 64,
                          assertion_ids=["o1"]),
        assertions=dict(run_id="r1", rows=[
            dict(id="o1", group="gates", kind="require", oracle_ref="k1")]),
        events=events,
        evaluation_result=dict(run_id="r1", rows=[
            dict(assertion_id="o1", status="pass", event_ids=["e2", "e3"])]))


def encode(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class BundleTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.dest = self.root / "bundle"

    def cli(self, *args, data=b"", status="rejected"):
        p = subprocess.run([sys.executable, "-B", SCRIPT, *args], input=data,
                           cwd=self.root, capture_output=True, timeout=10)
        self.assertEqual(p.stderr, b"")
        self.assertEqual(p.returncode, int(status == "rejected"), p.stdout)
        reply = json.loads(p.stdout)
        self.assertEqual(reply["status"], status)
        if status == "rejected":
            self.assertEqual(reply, {"status": status})
        return reply.get("sha256")

    def emit(self, doc=None):
        return self.cli(*EMIT, self.dest, data=encode(doc or sample()), status="emitted")

    def verify(self, pin, status="rejected"):
        self.cli("verify", "--sha256", pin, self.dest, status=status)

    def test_round_trip_inventory_and_determinism(self):
        pin = self.emit()
        self.assertEqual(set(self.root.iterdir()), {self.dest})
        self.assertEqual({p.name for p in self.dest.iterdir()}, FILES)
        inventory = self.dest / "integrity.json"
        self.assertEqual(pin, digest(inventory))
        self.assertEqual(json.loads(inventory.read_bytes())["files"],
                         {f: digest(self.dest / f) for f in FILES - {inventory.name}})
        manifest = json.loads((self.dest / "run-manifest.json").read_bytes())
        self.assertEqual(manifest, dict(sample()["run_manifest"], retention_grant_ref="g1"))
        events = sample()["events"]
        self.assertEqual((self.dest / "execution-trace.jsonl").read_bytes(),
                         b"".join(map(encode, events)))
        index = json.loads((self.dest / "evidence-index.json").read_bytes())
        self.assertEqual(index, dict(run_id="r1", events={
            e["event_id"]: e["evidence_ref"] for e in events}))
        self.verify(pin, "verified")
        self.dest = self.root / "second"
        self.assertEqual(pin, self.emit())

    def test_no_implicit_retention_overwrite_or_parent_creation(self):
        for args in [(), ("emit", self.dest), ("emit", "--grant-ref", "g1", self.dest),
                     ("emit", "--retain", self.dest), (*EMIT[:-1], "", self.dest),
                     (*EMIT[:-1], "private", self.dest), (*EMIT, self.dest / "nested")]:
            self.cli(*args, data=encode(sample()))
            self.assertFalse(self.dest.exists())
        self.dest.mkdir()
        self.cli(*EMIT, self.dest, data=encode(sample()))
        self.assertFalse(list(self.dest.iterdir()))

    def test_reject_bad_schema_and_cross_links_before_writing(self):
        for path, value in [
            ("private", "secret"), ("run_manifest.source_manifest_sha256", "bad"),
            ("run_manifest.retention_grant_ref", "g1"), ("run_manifest.schema_version", True),
            ("run_manifest.assertion_ids", ["o1", "o1"]), ("assertions.run_id", "r2"),
            ("assertions.rows.0.id", "o2"), ("assertions.rows.0.oracle_ref", "secret"),
            ("assertions.rows.0.kind", "secret"), ("evaluation_result.run_id", "r2"),
            ("evaluation_result.rows.0.status", "secret"), ("evaluation_result.rows", []),
            ("evaluation_result.rows.0.assertion_id", "o2"),
            ("evaluation_result.rows.0.event_ids", ["e9"]),
            ("evaluation_result.rows.0.event_ids", ["e1", "e1"]),
            ("evaluation_result.rows.0.event_ids", []), ("events.0.run_id", "r2"),
            ("events.0.obligations.0.obligation_id", "o2"),
            ("events.0.obligations.0.stage", "private"), ("events.0.clock", "private"),
            ("events.0.waves", {"private": ["a1", "a2"]}),
            ("events.1.event_id", "e0"), ("events.1.evidence_ref", "../secret"),
            ("events.1.model", "private"), ("events.1.reasoning", "private"),
            ("events.2.handle", "user.name"), ("events.3.shell_exit_code", False),
            ("events.4.bucket", None), ("events.5.chars", -1), ("events.5.text", "secret"),
            ("events.6.at", 0), ("events", sample()["events"][:-1]),
        ]:
            with self.subTest(path=path):
                doc = sample()
                row = doc
                *parts, last = path.split(".")
                for key in parts:
                    row = row[int(key)] if key.isdigit() else row[key]
                row[last] = value
                self.cli(*EMIT, self.dest, data=encode(doc))
                self.assertFalse(self.dest.exists())

    def test_duplicate_keys_rows_and_text_only_message(self):
        doc = sample()
        msg = doc["events"][5]
        del msg["chars"]
        msg["text"] = "private"
        raw = encode(sample())
        for data in (encode(doc), raw.replace(b'"at":0', b'"at":0,"at":0'), raw + raw):
            self.cli(*EMIT, self.dest, data=data)
        for name in ("assertions", "evaluation_result"):
            doc = sample()
            doc[name]["rows"] *= 2
            self.cli(*EMIT, self.dest, data=encode(doc))
        self.assertFalse(self.dest.exists())

    def test_gaps_preserved_without_filling_unknowns(self):
        doc = sample()
        doc["events"][0].update(clock="wall_seconds", messages_complete=False)
        del doc["events"][0]["usage_complete"]
        doc["evaluation_result"]["rows"][0].update(status="unknown", event_ids=[])
        self.verify(self.emit(doc), "verified")

    def test_ordered_assertion_roster_and_shared_event(self):
        doc = sample()
        doc["run_manifest"]["assertion_ids"].append("o2")
        doc["assertions"]["rows"].append(
            dict(id="o2", group="claims", kind="forbid", oracle_ref="k2", when="w1"))
        doc["evaluation_result"]["rows"].append(
            dict(assertion_id="o2", status="not_applicable", event_ids=["e3"]))
        self.verify(self.emit(doc), "verified")
        doc["evaluation_result"]["rows"].reverse()
        self.cli(*EMIT, self.root / "second", data=encode(doc))

    def test_missing_extra_tampered_and_unpinned_no_repair(self):
        pin = self.emit()
        self.cli("verify", self.dest)
        self.verify("b" * 64)
        extra = self.dest / "extra"
        extra.mkdir()
        self.verify(pin)
        extra.rmdir()
        for path in list(self.dest.iterdir()):
            original = path.read_bytes()
            path.unlink()
            self.verify(pin)
            self.assertFalse(path.exists())
            path.write_bytes(original + b" ")
            self.verify(pin)
            self.assertEqual(path.read_bytes(), original + b" ")
            path.write_bytes(original)

    def test_repinning_does_not_bypass_validation(self):
        self.emit()
        inventory = self.dest / "integrity.json"
        obj = json.loads(inventory.read_bytes())
        for name, before, after in [
            ("evidence-index.json", b'"v1"', b'"v2"'),
            ("evaluation-result.json", b'"e2"', b'"e9"'),
            ("execution-trace.jsonl", b'"chars":4', b'"text":"private"'),
            ("assertions.json", b'"id":"o1"', b'"id":"o1","id":"o1"'),
        ]:
            path = self.dest / name
            original = path.read_bytes()
            path.write_bytes(original.replace(before, after))
            obj["files"][name] = digest(path)
            inventory.write_bytes(encode(obj))
            self.verify(digest(inventory))
            path.write_bytes(original)
            obj["files"][name] = digest(path)
        del obj["files"]["assertions.json"]
        inventory.write_bytes(encode(obj))
        self.verify(digest(inventory))

        obj["files"]["assertions.json"] = digest(self.dest / "assertions.json")
        manifest = self.dest / "run-manifest.json"
        manifest.write_bytes(b"null\n")
        obj["files"][manifest.name] = digest(manifest)
        inventory.write_bytes(encode(obj))
        self.verify(digest(inventory))

    def test_traversal_and_hard_links(self):
        (self.root / "sub").mkdir()
        indirect = self.root / "sub" / ".." / "bundle"
        self.cli(*EMIT, indirect, data=encode(sample()))
        pin = self.emit()
        self.cli("verify", "--sha256", pin, indirect)
        os.link(self.dest / "integrity.json", self.root / "alias")
        self.verify(pin)

    def test_linked_parent_directory_and_member(self):
        parent = self.root / "alias"
        try:
            parent.symlink_to(self.root, target_is_directory=True)
        except OSError as exc:
            self.skipTest(f"symlinks unavailable: {exc}")
        self.cli(*EMIT, parent / "bundle", data=encode(sample()))
        pin = self.emit()
        self.cli("verify", "--sha256", pin, parent / "bundle")
        path = self.dest / "assertions.json"
        saved = path.rename(self.root / "saved")
        path.symlink_to(saved)
        self.verify(pin)
