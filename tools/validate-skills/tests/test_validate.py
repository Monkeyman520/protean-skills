"""Exercise temporary repositories and packages, optionally comparing Node output."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from validate import validate


def check(case, root):
    packages = case.get("packages", False)
    skills = root / ("packages" if packages else "skills")
    skills.mkdir()
    for name, content in case["files"].items():
        path = skills / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if content is not None:
            path.write_text(content, encoding="utf-8")
    if case.get("bytes"):
        (skills / "protean-alpha/SKILL.md").write_bytes(bytes([255]))
    if case.get("link"):
        try:
            (skills / case["link"]).symlink_to(root, target_is_directory=True)
        except OSError as exc:
            print("skipped directory link:", exc)
            return False
    args = ["--packages", skills] if packages else [root]
    if packages:
        report = run([sys.executable, "-B", HERE.parent / "validate.py", *args])
    else:
        report = validate(root)
    codes = {item["code"] for item in report["findings"]}
    assert codes == set(case["codes"]), (case["name"], report)
    assert report["valid"] == (
        not codes or codes <= {"unused-file", "length", "empty-directory"}
    ), case["name"]
    if "details" in case:
        assert sorted(f["detail"] for f in report["findings"]) == sorted(case["details"]), case["name"]
    if "--parity" in sys.argv:
        other = run(["node", HERE.parent / "validate.mjs", *args])
        assert other == report, (case["name"], other, report)
    return True


def run(command):
    proc = subprocess.run(command, capture_output=True, check=False, timeout=15)
    assert proc.stdout, (command, proc.stderr)
    report = json.loads(proc.stdout)
    assert proc.returncode == (0 if report["valid"] else 1), command
    return report


if __name__ == "__main__":
    count = 0
    for case in json.loads((HERE / "cases.json").read_text(encoding="utf-8")):
        with TemporaryDirectory() as folder:
            count += check(case, Path(folder).resolve())
    print(count, "fixture checks passed")
