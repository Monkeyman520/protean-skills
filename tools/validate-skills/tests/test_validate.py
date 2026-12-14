"""Exercise the validator on temporary repositories, optionally comparing Node output."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from validate import validate


def check(case, root):
    skills = root / "skills"
    for name, content in case["files"].items():
        path = skills / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if content is not None:
            path.write_text(content, encoding="utf-8")
    if case.get("bytes"):
        (skills / "protean-alpha/SKILL.md").write_bytes(bytes([255]))
    if case.get("link"):
        try:
            (skills / "linked").symlink_to(root, target_is_directory=True)
        except OSError as exc:
            print("skipped directory link:", exc)
            return False
    report = validate(root)
    codes = {item["code"] for item in report["findings"]}
    assert codes == set(case["codes"]), (case["name"], report)
    assert report["valid"] == (
        not codes or codes <= {"unused-file", "length", "empty-directory"}
    ), case["name"]
    if "--parity" in sys.argv:
        proc = subprocess.run(
            ["node", HERE.parent / "validate.mjs", root],
            capture_output=True,
            check=False,
            timeout=15,
        )
        assert proc.returncode == (0 if report["valid"] else 1)
        assert json.loads(proc.stdout) == report, (case["name"], proc.stdout, report)
    return True


if __name__ == "__main__":
    count = 0
    for case in json.loads((HERE / "cases.json").read_text(encoding="utf-8")):
        with TemporaryDirectory() as folder:
            count += check(case, Path(folder).resolve())
    print(count, "repository checks passed")
