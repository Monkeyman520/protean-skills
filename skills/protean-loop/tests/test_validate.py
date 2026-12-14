"""Run with python -B tests/test_validate.py; actions remain inert."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "scripts"))
from validate import validate

CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))


class WorkflowTests(unittest.TestCase):
    def test_raw_input(self):
        cases = json.loads((HERE / "cli-cases.json").read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(case=case["name"]):
                raw = (
                    bytes.fromhex(case["hex"])
                    if "hex" in case
                    else case["raw"].encode()
                )
                result = subprocess.run(
                    [sys.executable, "-B", HERE.parent / "scripts" / "validate.py"],
                    input=raw,
                    capture_output=True,
                    check=False,
                    timeout=10,
                )
                self.assertEqual(result.returncode, 0 if case["valid"] else 1)
                data = json.loads(result.stdout)
                self.assertEqual(data["valid"], case["valid"])
                if not case["valid"]:
                    self.assertEqual(data["errors"], ["invalid JSON"])

    def test_shared_cases(self):
        for case in CASES:
            with self.subTest(name=case["name"]):
                result = validate(case["input"])
                for key, expected in case["expect"].items():
                    self.assertEqual(result[key], expected, key)

    def test_long_chain(self):
        steps = [
            {"id": str(i), "action": "inspect", "on_success": str(i + 1)}
            for i in range(1500)
        ]
        steps[-1].pop("on_success")
        flow = {"entry": "0", "steps": steps, "max_steps": len(steps)}
        self.assertTrue(validate(flow)["valid"])
        steps[-1]["on_failure"] = "0"
        self.assertEqual(validate(flow)["errors"], ["unbounded cycle"])


if __name__ == "__main__":
    print(f"{len(CASES)} shared cases plus long-chain checks")
    unittest.main()
