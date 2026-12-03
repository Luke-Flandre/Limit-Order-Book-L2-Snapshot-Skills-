#!/usr/bin/env python3
"""Exercise portable CLI use, freshness checks, and invalid reference handling."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class ExportSkillTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="snapshot-skill-test-")
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / "snapshot-building"
        (self.root / "scripts").mkdir(parents=True)
        (self.root / "references").mkdir()
        self.script = self.root / "scripts" / "export_skill.py"
        shutil.copyfile(Path(__file__).with_name("export_skill.py"), self.script)
        self.entry = self.root / "SKILL.md"
        self.entry.write_text(
            '---\nname: snapshot-building\ndescription: "A portable fixture."\n---\n'
            '\n# Fixture\n\nRead [Rules](references/rules.md).\n', encoding="utf-8"
        )
        self.reference = self.root / "references" / "rules.md"
        self.reference.write_text("# Rules\n\nUse the supplied protocol.\n", encoding="utf-8")
        self.cwd = self.base / "unrelated-working-directory"
        self.cwd.mkdir()
        self.output = self.base / "Snapshot_building.skills"

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(self.script), *map(str, args)],
            cwd=self.cwd, capture_output=True, text=True, encoding="utf-8"
        )

    def test_relocated_cli_includes_references_and_checks_without_writing(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        content = self.output.read_bytes()
        self.assertIn(b"Use the supplied protocol.", content)
        self.assertNotIn(b"(references/rules.md)", content)
        before = self.output.stat().st_mtime_ns
        self.assertEqual(self.run_cli("--check").returncode, 0)
        self.assertEqual(self.output.read_bytes(), content)
        self.assertEqual(self.output.stat().st_mtime_ns, before)

    def test_custom_destination_and_stale_check(self):
        output = self.base / "custom.skills"
        self.assertEqual(self.run_cli("--output", output).returncode, 0)
        output.write_bytes(b"Outdated export\n")
        self.assertNotEqual(self.run_cli("--output", output, "--check").returncode, 0)
        self.assertEqual(output.read_bytes(), b"Outdated export\n")

    def test_missing_reference_preserves_previous_export(self):
        self.output.write_bytes(b"Previous export\n")
        self.reference.unlink()
        result = self.run_cli()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing reference", result.stderr)
        self.assertEqual(self.output.read_bytes(), b"Previous export\n")

    def test_outside_reference_and_source_overwrite_are_rejected(self):
        original = self.entry.read_text(encoding="utf-8")
        self.entry.write_text(
            original.replace("references/rules.md", "references/../../outside.md"),
            encoding="utf-8"
        )
        (self.base / "outside.md").write_text("External material\n", encoding="utf-8")
        self.assertNotEqual(self.run_cli().returncode, 0)
        self.assertFalse(self.output.exists())
        self.entry.write_text(original, encoding="utf-8")
        self.assertNotEqual(self.run_cli("--output", self.entry).returncode, 0)
        self.assertEqual(self.entry.read_text(encoding="utf-8"), original)


if __name__ == "__main__":
    unittest.main()
