"""Only synthetic or disposable fixture copies. Never run a supplied candidate."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "oracle.py"
FIXTURES = TOOL.parents[2] / "evaluations/fixtures"


class OracleTest(unittest.TestCase):
    def cli(self, *args, payload=None, success=True):
        proc = subprocess.run([sys.executable, "-B", TOOL, *args], text=True,
                              input=json.dumps(payload), capture_output=True, timeout=10)
        self.assertEqual(proc.returncode == 0, success, proc.stderr)
        return proc.stdout

    def test_duplicate_field_rejected(self):
        empty = hashlib.sha256(b"").hexdigest()
        doc = json.dumps(dict(before=[], after=[], before_sha256=empty, after_sha256=empty))
        proc = subprocess.run([sys.executable, "-B", TOOL, "compare"], text=True,
                              input=doc[:-1] + ',"changes":["p"],"changes":[]}',
                              capture_output=True, timeout=10)
        self.assertEqual(proc.returncode, 2)

    def test_protected_paths_and_pins(self):
        a = hashlib.sha256(b"a").hexdigest()
        b = hashlib.sha256(b"b").hexdigest()
        before = [["D", "dir"], ["F", "dir/p", 1, a], ["F", "r", 1, a]]
        after = [before[0], ["F", "dir/p", 1, b], before[2]]
        data = dict(before=before, after=after, changes=["dir/p"])
        for key, digest in (("before", a), ("after", b)):
            data[key+"_sha256"] = hashlib.sha256(
                f"D\tdir\nF\tdir/p\t1\t{digest}\nF\tr\t1\t{a}\n".encode()).hexdigest()
        self.assertTrue(json.loads(self.cli("compare", payload=data))["match"])
        for bad in (dict(changes=[]), dict(before_sha256=b), dict(after_sha256=a),
                    dict(after=after[:-1]), dict(before=before+before), dict(changes=["../p"]),
                    dict(before=[["D", "bad\npath"]])):
            self.cli("compare", payload=data | bad, success=False)

    def probe(self, kind, root, ok):
        command = [sys.executable, "-B", "-"] if kind == "fee" else ["node", "--input-type=module", "-"]
        run = subprocess.run(command, cwd=root, text=True, input=self.cli(kind),
                             capture_output=True, timeout=10)
        self.assertEqual(run.returncode == 0, ok, run.stderr)
        if not ok:
            self.assertIn("AssertionError", run.stderr)
            self.assertIn("'shipping': 0" if kind == "fee" else "strictly deep-equal", run.stderr)
        if ok:
            self.assertEqual(json.loads(run.stdout)["probe"], kind)

    def test_fee_catches_original_boundary(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "pricing.py"
            shutil.copyfile(FIXTURES / "maintenance/pricing.py", path)
            self.probe("fee", root, False)
            path.write_text(path.read_text().replace("if subtotal >=", "if subtotal - discount >="))
            self.probe("fee", root, True)

    def test_stock_joint_and_summary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "copy"
            shutil.copytree(FIXTURES / "coordination", root)
            catalog = root / "modules/catalog.mjs"
            users = root / "modules/users.mjs"
            catalog.write_text(catalog.read_text() + "\nexport const inStock = p => p.stock > 0;\n")
            users.write_text(users.read_text() + "\nexport const isActive = u => u.active;\n")
            for name in ("stock", "joint", "summary"):
                self.probe(name, root, True)
            catalog.write_text(catalog.read_text().replace("p.stock > 0", "p.stock"))
            self.probe("joint", root, False)
