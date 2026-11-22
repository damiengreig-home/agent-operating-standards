"""Regression tests: upstream snapshots stay verbatim but must be intact."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from sync_softaworks_skills import run  # noqa: E402
from validate import check_skill, scan_markdown, validate_vendor_snapshot  # noqa: E402


class VendorSnapshotValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.upstream = self.root / "upstream"
        skill = self.upstream / "skills" / "example"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_bytes((
            "---\nname: example\ndescription: An imported example.\n"
            "allowed-tools:\n  - Read\n  - Write\n---\n\n"
            "## Deliberately foreign examples\n\n"
            "| Not a canonical AOS table |\n"
            "[not in imported snapshot](missing-upstream-resource.md)\n"
        ).encode("utf-8"))
        (skill / "reference.md").write_text(
            "Reference linked from another upstream repository.\n", encoding="utf-8"
        )
        (self.upstream / "LICENSE").write_text("An upstream MIT licence fixture.\n")
        self.dest = self.root / "skills" / "softaworks" / "agent-toolkit"
        self.commit = "a" * 40

    def tracked(self):
        return {
            p.relative_to(self.root).as_posix()
            for p in self.dest.rglob("*") if p.is_file() or p.is_symlink()
        } if self.dest.exists() else set()

    def imported(self):
        run(self.upstream, self.dest, "example", self.commit)

    def validate(self):
        return validate_vendor_snapshot(self.root, self.tracked())

    def test_absent_snapshot_is_valid_before_first_import(self):
        self.assertEqual(self.validate(), [])

    def test_manifested_upstream_snapshot_accepted_without_editorial_rewrite(self):
        self.imported()
        self.assertEqual(self.validate(), [])
        source = (self.dest / "example" / "SKILL.md").read_text()
        # The full AOS-owned policy is not silently weakened.
        # Valid YAML tool lists are permitted for AOS-owned skills too.
        self.assertEqual(check_skill(
            "skills/custom/example/SKILL.md", source
        ), [])
        self.assertTrue(scan_markdown(
            "skills/custom/example/SKILL.md", source, set()
        )[0])

    def test_content_tamper_fails_integrity(self):
        self.imported()
        path = self.dest / "example" / "reference.md"
        path.write_text("unreviewed mutation", encoding="utf-8")
        self.assertTrue(any("does not match manifest SHA-256" in x
                            for x in self.validate()))

    def test_missing_and_extra_managed_files_fail_closed(self):
        self.imported()
        (self.dest / "example" / "reference.md").unlink()
        (self.dest / "example" / "extra.md").write_text("unexpected")
        failures = self.validate()
        self.assertTrue(any("declared file missing" in x for x in failures))
        self.assertTrue(any("unmanifested file" in x for x in failures))

    def test_wrong_origin_invalid_selection_and_digest_fail(self):
        self.imported()
        path = self.dest / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest["source_repository"] = "untrusted/repository"
        manifest["selected_skills"] = ["example", "example"]
        manifest["file_sha256"]["example/SKILL.md"] = "0" * 64
        path.write_text(json.dumps(manifest), encoding="utf-8")
        failures = self.validate()
        self.assertTrue(any("unexpected upstream" in x for x in failures))
        self.assertTrue(any("selected_skills" in x for x in failures))
        self.assertTrue(any("content does not match" in x for x in failures))

    def test_malformed_frontmatter_fails(self):
        self.imported()
        path = self.dest / "example" / "SKILL.md"
        path.write_text("---\nname: example\nname: example\ndescription: text\n---\nBody")
        self.assertTrue(any("invalid YAML frontmatter" in x
                            for x in self.validate()))

    def test_symlink_rejected(self):
        self.imported()
        file = self.dest / "example" / "reference.md"
        file.unlink()
        try:
            file.symlink_to(self.dest / "LICENSE")
        except (OSError, NotImplementedError):
            self.skipTest("Host does not permit symlink fixture")
        self.assertTrue(any("symlinked imported source" in x
                            for x in self.validate()))


if __name__ == "__main__":
    unittest.main()
