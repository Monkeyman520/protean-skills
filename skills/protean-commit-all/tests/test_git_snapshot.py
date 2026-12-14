"""Run in fresh temporary repositories. Add --parity to compare complete Node replies."""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
TOOLS = [[sys.executable, "-B", str(HERE.parent / "scripts/git_snapshot.py")]]
if "--parity" in sys.argv:
    sys.argv.remove("--parity")
    TOOLS.append(["node", str(HERE.parent / "scripts/git_snapshot.mjs")])

MESSAGE = 'feat: support "中文" files\n\nKeep binary contents.'


def files(root):
    return {
        path.relative_to(root): (
            path.stat().st_mtime_ns,
            hashlib.sha256(path.read_bytes()).digest(),
        )
        for path in root.rglob("*")
        if path.is_file()
    }


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.area = Path(tmp.name)
        self.root = self.area / "target repo"
        self.root.mkdir()
        self.env = {
            k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")
        }
        self.env.update(
            GIT_CONFIG_NOSYSTEM="1",
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_AUTHOR_NAME="Fixture",
            GIT_AUTHOR_EMAIL="test@example.invalid",
            GIT_COMMITTER_NAME="Fixture",
            GIT_COMMITTER_EMAIL="test@example.invalid",
            GIT_TERMINAL_PROMPT="0",
        )
        self.git("init", "-q", "--template=", "-b", "main")
        self.git("config", "core.autocrlf", "false")

    def git(self, *args, fails=False):
        p = subprocess.run(
            ["git", *args],
            cwd=self.root,
            env=self.env,
            capture_output=True,
            check=False,
            timeout=15,
        )
        self.assertEqual(p.returncode != 0, fails, (args, p.stderr))
        return p.stdout.strip().decode()

    def call(self, op="snapshot", *, raw=None, error=None, **fields):
        data = raw if raw is not None else json.dumps({"op": op, **fields})
        before = files(self.area)
        replies = []
        for command in TOOLS:
            p = subprocess.run(
                command,
                cwd=self.root,
                env=self.env,
                input=data.encode(),
                capture_output=True,
                check=False,
                timeout=45,
            )
            self.assertEqual(
                files(self.area), before, "read-only operation wrote files"
            )
            self.assertEqual(
                p.returncode, int(error is not None), (data, p.stdout, p.stderr)
            )
            reply = json.loads(p.stdout)
            if error:
                self.assertEqual(reply, {"ok": False, "error": error})
            else:
                self.assertTrue(reply["ok"])
            replies.append(reply)
        self.assertEqual(replies[0], replies[-1])
        return replies[0]

    def state(self, case):
        result = self.call()["state"]
        for key, value in CASES["states"][case].items():
            if key != "label":
                self.assertEqual(result[key], value, key)
        return result

    def seed(self):
        (self.root / "a").write_bytes(b"base\n")
        self.git("add", "a")
        self.git("commit", "-qm", "initial")

    def test_invalid(self):
        for case in CASES["invalid"]:
            with self.subTest(name=case["name"]):
                self.call(raw=case["raw"], error=case["error"])

    def test_batch(self):
        self.state(0)
        a = self.root / "-a file"
        a.write_bytes(b"first\n")
        (self.root / "汉字.bin").write_bytes(b"\x00\xff")
        self.git("add", "--", a.name, "汉字.bin")
        a.write_bytes(b"second\n")
        (self.root / "outside").write_bytes(b"keep")
        s = self.state(1)
        self.call("compare", fingerprint=s["fingerprint"])
        self.call(
            "validate",
            fingerprint=s["fingerprint"],
            paths=[a.name],
            message=MESSAGE,
            error="scope_mismatch",
        )
        receipt = self.call(
            "validate", fingerprint=s["fingerprint"], paths=s["staged"], message=MESSAGE
        )["receipt"]
        self.git("commit", "-qm", MESSAGE)
        self.call("verify", receipt=receipt)
        self.assertEqual(self.state(2)["head"], self.git("rev-parse", "HEAD"))
        self.call("compare", fingerprint=s["fingerprint"], error="drift")
        self.git("add", "--", a.name)
        self.git("mv", "--", a.name, "moved")
        self.git("rm", "-q", "汉字.bin")
        s = self.state(3)
        second = self.call(
            "validate", fingerprint=s["fingerprint"], paths=s["staged"], message="move"
        )["receipt"]
        self.git("commit", "-qm", "move")
        self.call("verify", receipt=second)
        self.call("verify", receipt=receipt, error="commit_mismatch")

    def test_drift_and_wrong_content(self):
        self.seed()
        a = self.root / "a"
        a.write_bytes(b"one\n")
        self.git("add", "a")
        s = self.call()["state"]
        fields = {"fingerprint": s["fingerprint"], "paths": ["a"], "message": "change"}
        receipt = self.call("validate", **fields)["receipt"]
        a.write_bytes(b"two\n")
        self.call("compare", fingerprint=s["fingerprint"], error="drift")
        self.git("add", "a")
        a.write_bytes(b"one\n")
        self.call("validate", error="drift", **fields)
        self.git("commit", "-qm", "change")
        self.call("verify", receipt=receipt, error="commit_mismatch")

    def test_hooks_and_interruption(self):
        self.seed()
        (self.root / "a").write_bytes(b"new\n")
        self.git("add", "a")
        hooks = self.root / ".git/hooks"
        hooks.mkdir(exist_ok=True)
        hook = hooks / "pre-commit"
        hook.write_bytes(b"#!/bin/sh\nprintf 'effect' > hook-effect\nexit 1\n")
        hook.chmod(0o755)
        before = self.call()["state"]
        self.git("commit", "-qm", "rejected", fails=True)
        self.assertTrue((self.root / "hook-effect").exists())
        self.assertEqual(self.git("rev-parse", "HEAD"), before["head"])
        self.call("compare", fingerprint=before["fingerprint"], error="drift")
        hook.unlink()
        s = self.call()["state"]
        fields = {"fingerprint": s["fingerprint"], "paths": ["a"]}
        ok = self.call("validate", message="actual", **fields)["receipt"]
        wrong = self.call("validate", message="expected", **fields)["receipt"]
        self.git("commit", "-qm", "actual")
        # Resume after loss of the commit command's result. Do not commit twice.
        self.call("verify", receipt=ok)
        self.call("verify", receipt=wrong, error="commit_mismatch")

    def test_modes_and_special_index(self):
        self.seed()
        self.git("update-index", "--chmod=+x", "a")
        self.assertEqual(self.call()["state"]["staged"], ["a"])
        self.git("update-index", "--skip-worktree", "a")
        self.call(error="unsupported_index")
        self.git("update-index", "--no-skip-worktree", "a")
        (self.root / "b").write_bytes(b"intent")
        self.git("add", "-N", "b")
        self.call(error="unsupported_index")

    def test_detached_and_linked(self):
        self.seed()
        primary = self.call()["state"]
        other = self.area / "linked"
        self.git("worktree", "add", "-q", "--detach", str(other))
        self.root = other
        state = self.call()["state"]
        self.assertNotEqual(state["repo"], primary["repo"])
        self.assertEqual(state["blocked"], ["detached"])
        self.call("verify", receipt="0" * 64, error="blocked")

    def test_gitlink(self):
        self.seed()
        oid = self.git("rev-parse", "HEAD")
        self.git("update-index", "--add", "--cacheinfo", "160000," + oid + ",module")
        self.call(error="unsupported_index")

    def test_merge(self):
        self.seed()
        self.git("switch", "-qc", "other")
        (self.root / "a").write_bytes(b"other")
        self.git("commit", "-qam", "other")
        self.git("switch", "-q", "main")
        (self.root / "a").write_bytes(b"main")
        self.git("commit", "-qam", "main")
        self.git("merge", "other", fails=True)
        self.call(error="conflict")
        self.git("add", "a")
        s = self.call()["state"]
        self.assertIn("MERGE_HEAD", s["blocked"])
        self.call("verify", receipt="0" * 64, error="blocked")

    @unittest.skipIf(os.name == "nt", "Windows disallows LF in file names")
    def test_line_break(self):
        (self.root / "a\nb").write_bytes(b"x")
        self.assertEqual(self.call()["state"]["untracked"], ["a\nb"])


if __name__ == "__main__":
    unittest.main()
