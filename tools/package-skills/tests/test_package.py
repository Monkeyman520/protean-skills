"""Exercise the real CLI on temporary, synthetic sources only."""

import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile


CLI = Path(__file__).resolve().parents[1] / "package.py"


def tree(root):
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in root.rglob("*") if p.is_file()}


class PackageTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.source = self.root / "skills"
        self.output = self.root / "packages"
        self.put("protean-one/SKILL.md", "# One")
        self.put("skill-manager/SKILL.md", "# Manager")

    def put(self, name, data):
        path = self.source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode() if isinstance(data, str) else data)
        return path

    def invoke(self, *flags, output=None, error=None):
        output = output or self.output
        result = subprocess.run(
            [sys.executable, "-B", CLI, "--source", self.source, "--output", output, *flags],
            cwd=self.root, capture_output=True, text=True, timeout=15,
        )
        if error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            self.assertIn(error, result.stderr)
        return output

    def test_flat_renames_nested_files_and_zip(self):
        self.put("protean-one/SKILL.md",
                 "# One\r\n`[example](../_shared/references/flat.md#part)`\r\n"
                 "[local](./references/mine.md) [up](#one)")
        self.put("protean-one/references/mine.md", "[web](https://example.org/a#b)")
        self.put("protean-one/scripts/sub/main.py", "print('untouched')")
        self.put("protean-one/tests/data/blob", b"\x00\xfe\xff")
        self.put("skill-manager/assets/a.bin", b"\xf0\x00")
        self.put("skill-manager/references/nested/doc.md",
                 "[flat](../../../_shared/references/flat.md)")
        self.put("_shared/references/flat.md", "## Part")
        self.put("_shared/references/unused.md", "unused")
        original = tree(self.source)
        expected = {k: v for k, v in original.items() if not k.startswith("_shared/")}
        expected["protean-one/SKILL.md"] = expected["protean-one/SKILL.md"].replace(
            b"../_shared/references/", b"references/shared/")
        expected["skill-manager/references/nested/doc.md"] = b"[flat](../shared/flat.md)"
        for owner in ("protean-one", "skill-manager"):
            expected[f"{owner}/references/shared/flat.md"] = b"## Part"
        self.assertEqual(tree(self.invoke()), expected)
        archive = self.invoke("--zip", output=self.root / "result.zip")
        with ZipFile(archive) as z:
            self.assertCountEqual(z.namelist(), expected)
            self.assertEqual({n: z.read(n) for n in z.namelist()}, expected)
        self.assertEqual(tree(self.source), original)

    def test_transitive_cycle_and_distinct_provenance(self):
        self.put("protean-one/references/doc.md",
                 "[run](../../protean-test-run/references/performance.md#cpu)")
        self.put("protean-one/references/performance.md", "local")
        self.put("protean-test-run/SKILL.md", "# Run")
        self.put("protean-test-run/references/performance.md",
                 "[see](../../_shared/references/performance.md) ![plot](../assets/plot.png)")
        self.put("protean-test-run/assets/plot.png", b"\xff\x00")
        self.put("_shared/references/performance.md",
                 "[back](../../protean-test-run/references/performance.md)")
        files = tree(self.invoke() / "protean-one")
        prefix = "references/protean-test-run/"
        self.assertEqual(files["references/doc.md"],
                         b"[run](protean-test-run/references/performance.md#cpu)")
        self.assertEqual(files["references/performance.md"], b"local")
        self.assertEqual(files[prefix + "references/performance.md"],
                         b"[see](../../shared/performance.md) ![plot](../assets/plot.png)")
        self.assertEqual(files[prefix + "assets/plot.png"], b"\xff\x00")
        self.assertEqual(files["references/shared/performance.md"],
                         b"[back](../protean-test-run/references/performance.md)")
        self.assertEqual(len(files), 6)

    def test_partial_example_cannot_mask_a_link(self):
        self.put("protean-one/SKILL.md", "`](https://` [guide](../_shared/references/a.md)")
        self.put("_shared/references/other.md", "unrelated")
        self.invoke(error="missing dependency")
        self.put("_shared/references/a.md", "guide")
        files = tree(self.invoke() / "protean-one")
        self.assertEqual(files["SKILL.md"], b"`](https://` [guide](references/shared/a.md)")

    def test_missing_dependency_in_code_block(self):
        self.put("protean-one/SKILL.md", "[a](../_shared/references/a.md)")
        self.put("_shared/references/a.md", "```\n[missing](no.md#x)\n```")
        self.invoke(error="no.md")
        self.assertFalse(self.output.exists())

    def test_missing_entrypoint(self):
        self.put("protean-empty/references/a.md", "x")
        self.invoke(error="protean-empty/SKILL.md")

    def test_unsafe_or_nonlocal_file_targets(self):
        for link in ("../skill-manager/SKILL.md#section", "../../skills/protean-one/SKILL.md",
                     "/etc/passwd", r"C:\temp\file", "//host/share", r"..\other",
                     "file:///tmp/x", "%2e%2e/skill-manager/SKILL.md", "a%2fb.md",
                     "javascript:alert(1)", "references", "wrong.md"):
            with self.subTest(link=link):
                self.put("protean-one/SKILL.md", f"[bad]({link})")
                self.invoke("--zip", error="protean-one/SKILL.md")
                self.assertFalse(self.output.exists())

    def test_missing_or_non_directory_component(self):
        for bad in ("missing/../SKILL.md", "SKILL.md/.", "SKILL.md/../SKILL.md"):
            with self.subTest(bad=bad):
                self.put("protean-one/SKILL.md", f"[bad]({bad})")
                self.invoke(error=bad)
                self.assertFalse(self.output.exists())

    def test_flat_rename_requires_current_target(self):
        self.put("_shared/references/test-checks.md", "# Checks")
        self.put("protean-one/references/nested/page.md",
                 "[checks](../../../_shared/references/test/checks.md)")
        self.invoke(error="test/checks.md")
        self.put("protean-one/references/nested/page.md",
                 "[checks](../../../_shared/references/test-checks.md#checks)")
        files = tree(self.invoke() / "protean-one")
        self.assertEqual(files["references/nested/page.md"],
                         b"[checks](../shared/test-checks.md#checks)")
        self.assertEqual(files["references/shared/test-checks.md"], b"# Checks")

    def test_collision_with_own_file_or_directory(self):
        for dest in ("shared/file.md", "SHARED/file.md", "shared", "shared/file.md/x"):
            with self.subTest(dest=dest), TemporaryDirectory(dir=self.root) as folder:
                self.source = Path(folder)
                self.put("protean-one/SKILL.md", "[x](../_shared/references/file.md)")
                self.put("_shared/references/file.md", "copy")
                self.put("protean-one/references/" + dest, "mine")
                self.invoke(error="collision")
                self.assertFalse(self.output.exists())

    def test_refuses_existing_output_and_source_overlap(self):
        self.output.mkdir()
        self.invoke(error="exists")
        self.assertEqual(list(self.output.iterdir()), [])
        archive = self.root / "result.zip"
        archive.write_bytes(b"keep")
        self.invoke("--zip", output=archive, error="exists")
        self.assertEqual(archive.read_bytes(), b"keep")
        before = tree(self.source)
        self.invoke(output=self.source / "inside", error="source")
        self.assertEqual(tree(self.source), before)

    def test_reject_hard_link_before_packaging(self):
        secret = self.root / "outside"
        secret.write_bytes(b"private")
        try:
            (self.source / "protean-one" / "alias").hardlink_to(secret)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(str(exc))
        self.invoke(error="hard link")
        self.assertFalse(self.output.exists())

    def test_cross_package_links_keep_literal_portable_paths(self):
        self.put("protean-one/SKILL.md", "[note](../_shared/references/café.md)")
        self.put("_shared/references/café.md", "note")
        files = tree(self.invoke() / "protean-one")
        self.assertEqual(files["SKILL.md"], "[note](references/shared/café.md)".encode())

    def test_symlink_in_input_and_output_parent(self):
        link = self.source / "protean-one/link"
        try:
            link.symlink_to(self.source / "skill-manager", target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(str(exc))
        self.invoke(error="link")
        link.unlink()
        alias = self.root / "alias"
        alias.symlink_to(self.source, target_is_directory=True)
        self.invoke(output=alias / "out", error="link")
        self.assertFalse((self.source / "out").exists())

    @unittest.skipUnless(os.name == "nt", "Windows junctions")
    def test_junction(self):
        link = self.source / "protean-one/junction"
        subprocess.run(["cmd", "/d", "/c", "mklink", "/J", link, self.source / "skill-manager"],
                       check=True, capture_output=True)
        self.addCleanup(link.rmdir)
        self.invoke(error="junction")
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
