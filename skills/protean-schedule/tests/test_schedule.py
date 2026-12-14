"""Run with python -B tests/test_schedule.py. No installation or file writes."""

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "scripts"))
from schedule import schedule

CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))


class ScheduleTests(unittest.TestCase):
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
                    [sys.executable, "-B", HERE.parent / "scripts" / "schedule.py"],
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
            with self.subTest(case=case["name"]):
                data = case["input"]
                result = schedule(data)
                for key, value in case["expect"].items():
                    self.assertEqual(result[key], value, key)
                if not result["valid"]:
                    continue
                replay = dict(
                    data,
                    operation="validate",
                    waves=result["waves"],
                    source_fingerprint=result["source_fingerprint"],
                )
                self.assertTrue(schedule(replay)["valid"])
                replay["source"] = "revised task definition"
                self.assertEqual(schedule(replay)["errors"], ["stale fingerprint"])


if __name__ == "__main__":
    print(f"{len(CASES)} shared cases")
    unittest.main()
