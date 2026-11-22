"""Offline regression tests for selectively importing third-party skills."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from sync_softaworks_skills import run, selections  # noqa: E402


class SyncTests(unittest.TestCase):
    SHA1 = "a" * 40
    SHA2 = "b" * 40

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.upstream = self.root / "upstream"
        (self.upstream / "skills" / "one" / "references").mkdir(parents=True)
        (self.upstream / "skills" / "one" / "SKILL.md").write_text(
            "---\nname: one\ndescription: Test\n---\n", encoding="utf-8"
        )
        (self.upstream / "skills" / "one" / "references" / "readme.md").write_text(
            "A", encoding="utf-8"
        )
        (self.upstream / "LICENSE").write_text("MIT fixture", encoding="utf-8")
        self.dest = self.root / "aos" / "skills" / "softaworks" / "agent-toolkit"
        (self.root / "aos" / "skills" / "custom" / "handoff").mkdir(parents=True)
        (self.root / "aos" / "skills" / "custom" / "handoff" / "SKILL.md").write_text(
            "untouched", encoding="utf-8"
        )

    def test_first_import_and_idempotence(self):
        self.assertTrue(run(self.upstream, self.dest, "one", self.SHA1))
        self.assertTrue((self.dest / "one" / "references" / "readme.md").exists())
        self.assertEqual(
            json.loads((self.dest / "manifest.json").read_text())["source_commit"],
            self.SHA1,
        )
        self.assertFalse(run(self.upstream, self.dest, "one", self.SHA2))
        self.assertEqual(
            json.loads((self.dest / "manifest.json").read_text())["source_commit"],
            self.SHA1,
        )
        self.assertEqual(
            (self.root / "aos" / "skills" / "custom" / "handoff" / "SKILL.md").read_text(),
            "untouched",
        )

    def test_changed_file_produces_new_manifest(self):
        run(self.upstream, self.dest, "one", self.SHA1)
        (self.upstream / "skills" / "one" / "references" / "readme.md").write_text("B")
        self.assertTrue(run(self.upstream, self.dest, "one", self.SHA2))
        self.assertEqual(
            json.loads((self.dest / "manifest.json").read_text())["source_commit"],
            self.SHA2,
        )

    def test_invalid_selection_and_missing_skills_fail_closed(self):
        for bad in ["", "one,", "../one", "one,one", "one/two", "One"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    selections(bad)
        with self.assertRaises(ValueError):
            run(self.upstream, self.dest, "missing", self.SHA1)
        self.assertFalse(self.dest.exists())

    def test_symlink_rejected_without_mutation(self):
        (self.upstream / "skills" / "one" / "link").symlink_to(self.upstream / "LICENSE")
        with self.assertRaises(ValueError):
            run(self.upstream, self.dest, "one", self.SHA1)
        self.assertFalse(self.dest.exists())


if __name__ == "__main__":
    unittest.main()
