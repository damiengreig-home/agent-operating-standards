"""Adversarial fixtures for bounded upstream-repository dependency closure."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from skill_dependencies import audit_dependencies, enforce_selection
from sync_softaworks_skills import run
from validate import validate_vendor_snapshot


class RepoDependencyTests(unittest.TestCase):
    SHA = "a" * 40

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.upstream = self.root / "remote"
        (self.upstream / "skills" / "alpha" / "references").mkdir(parents=True)
        (self.upstream / "skills" / "beta").mkdir(parents=True)
        (self.upstream / "LICENSE").write_text("MIT fixture", encoding="utf-8")
        (self.upstream / "skills" / "alpha" / "SKILL.md").write_bytes(
            b"---\nname: alpha\ndescription: Test.\n---\n"
            b"Read [reference](references/guide.md) and \x60references/guide.md\x60.\n"
            b"[translations](references/README-ja-JP.md)\n"
            b"[External](https://example.com/not-collected.md)\n"
            b"\x60\x60\x60markdown\n[example](../../docs/example.md)\n\x60\x60\x60\n"
        )
        (self.upstream / "skills" / "alpha" / "references" / "guide.md").write_text(
            "A bundled reference.", encoding="utf-8"
        )
        (self.upstream / "skills" / "beta" / "SKILL.md").write_bytes(
            b"---\nname: beta\ndescription: Test.\n---\n"
            b"An independently selected skill.\n"
        )
        self.dest = self.root / "aos" / "skills" / "softaworks" / "agent-toolkit"

    def inventory(self):
        return {
            p.relative_to(self.root / "aos").as_posix()
            for p in self.dest.rglob("*") if p.is_file()
        } if self.dest.exists() else set()

    def test_local_dependencies_included_and_absent_remote_reported(self):
        report = audit_dependencies(self.upstream, ["alpha"])
        self.assertGreaterEqual(report["counts"]["included"], 1)
        self.assertEqual(report["counts"]["outside-selection"], 0)
        self.assertEqual(report["counts"]["absent-upstream"], 1)
        self.assertNotIn("example.com", json.dumps(report))
        self.assertNotIn("docs/example.md", json.dumps(report))
        enforce_selection(report)
        self.assertTrue(run(self.upstream, self.dest, "alpha", self.SHA))
        actual = json.loads((self.dest / "dependency-audit.json").read_text())
        self.assertEqual(actual, report)
        self.assertEqual(validate_vendor_snapshot(self.root / "aos", self.inventory()), [])
        self.assertFalse(run(self.upstream, self.dest, "alpha", "b" * 40))

    def test_existing_unselected_upstream_dependency_blocks_import(self):
        skill = self.upstream / "skills" / "alpha" / "SKILL.md"
        with skill.open("ab") as f:
            f.write(b"\n[other skill](../beta/SKILL.md)\n")
        report = audit_dependencies(self.upstream, ["alpha"])
        self.assertEqual(report["counts"]["outside-selection"], 1)
        with self.assertRaisesRegex(ValueError, "approved selection"):
            enforce_selection(report)
        with self.assertRaisesRegex(ValueError, "approved selection"):
            run(self.upstream, self.dest, "alpha", self.SHA)
        self.assertFalse(self.dest.exists())

    def test_owner_selecting_dependency_brings_complete_directory(self):
        skill = self.upstream / "skills" / "alpha" / "SKILL.md"
        with skill.open("ab") as f:
            f.write(b"\n[other skill](../beta/SKILL.md)\n")
        self.assertTrue(run(self.upstream, self.dest, "alpha,beta", self.SHA))
        self.assertTrue((self.dest / "beta" / "SKILL.md").exists())
        self.assertEqual(validate_vendor_snapshot(self.root / "aos", self.inventory()), [])

    def test_same_repo_root_dependency_requires_explicit_approval(self):
        (self.upstream / "docs").mkdir()
        (self.upstream / "docs" / "extra.md").write_text("Outside selected skill", encoding="utf-8")
        skill = self.upstream / "skills" / "alpha" / "SKILL.md"
        with skill.open("ab") as f:
            f.write(b"\n[remote docs](../../docs/extra.md)\n")
        report = audit_dependencies(self.upstream, ["alpha"])
        self.assertTrue(any(x["target"] == "docs/extra.md"
                            and x["status"] == "outside-selection"
                            for x in report["references"]))

    def test_modified_dependency_report_rejected(self):
        run(self.upstream, self.dest, "alpha", self.SHA)
        path = self.dest / "dependency-audit.json"
        report = json.loads(path.read_text(encoding="utf-8"))
        report["references"][0]["status"] = "outside-selection"
        path.write_text(json.dumps(report), encoding="utf-8")
        self.assertTrue(any("unapproved dependency" in message
                            for message in validate_vendor_snapshot(
                                self.root / "aos", self.inventory()
                            )))


if __name__ == "__main__":
    unittest.main()
