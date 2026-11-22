"""GFM table rendering eligibility and metadata shapes for AOS-owned skills."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate import check_skill, scan_markdown


class OwnedMarkdownAndSkillMetadataTests(unittest.TestCase):
    def test_gfm_tables_with_short_hyphens_are_accepted(self):
        for delimiter in (
            "| - | -- |",
            "| --- | -- |",
            "| :-- | -: |",
            "| :-: | :--: |",
            "| --- | --- |",
        ):
            with self.subTest(delimiter=delimiter):
                source = "| First | Second |\n" + delimiter + "\n| a | b |\n"
                errors, _ = scan_markdown("docs/test.md", source, set())
                self.assertEqual(errors, [])

    def test_malformed_table_delimiters_remain_rejected(self):
        for delimiter in (
            "| --x | - |",
            "| | - |",
            "| -- |",
        ):
            with self.subTest(delimiter=delimiter):
                source = "| First | Second |\n" + delimiter + "\n| a | b |\n"
                errors, _ = scan_markdown("docs/test.md", source, set())
                self.assertTrue(errors)

    def skill(self, option: str):
        return "---\nname: test\ndescription: Bounded test.\nallowed-tools: " + option + "\n---\nBody"

    def test_allowed_tools_accepts_text_and_yaml_lists(self):
        for option in ("Read Write", "[Read, Write]", "\n  - Read\n  - Write"):
            with self.subTest(option=option):
                self.assertEqual(
                    check_skill("skills/custom/test/SKILL.md", self.skill(option)), []
                )

    def test_allowed_tools_rejects_invalid_structures(self):
        for option in ("[]", "{}", "true", "0", "[Read, null]", "[Read, 3]", "[Read, '']"):
            with self.subTest(option=option):
                problems = check_skill("skills/custom/test/SKILL.md", self.skill(option))
                self.assertTrue(any("allowed-tools" in x for x in problems))
        long_list = "[" + ", ".join("Read" for _ in range(65)) + "]"
        self.assertTrue(check_skill("skills/custom/test/SKILL.md", self.skill(long_list)))

    def test_license_must_remain_text(self):
        source = "---\nname: test\ndescription: test\nlicense:\n  - MIT\n---\nBody"
        self.assertTrue(any("license" in s for s in check_skill(
            "skills/custom/test/SKILL.md", source
        )))


if __name__ == "__main__":
    unittest.main()
