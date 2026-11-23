"""Offline checks for native GitHub scheduling and review-only sync boundaries.

These intentionally parse a narrow workflow contract without extra dependencies.
They supplement the existing importer fixture tests and source validation.
"""
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "sync-softaworks-skills.yml"


class NativeScheduleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = WORKFLOW.read_text(encoding="utf-8")

    def test_daily_schedule_and_manual_override_only(self):
        self.assertRegex(self.source, r"(?m)^on:\s*$")
        self.assertRegex(self.source, r"(?m)^  schedule:\s*$")
        self.assertRegex(self.source, r"(?m)^    - cron: '17 0 \* \* \*'\s*$")
        self.assertRegex(self.source, r"(?m)^  workflow_dispatch:\s*$")
        self.assertNotIn("repository_dispatch", self.source)
        self.assertNotIn("client_payload", self.source)
        self.assertNotIn("cloudflare", self.source.lower())

    def test_source_sha_derived_from_upstream_checkout(self):
        self.assertIn("git clone --quiet --depth=1 --branch main --single-branch", self.source)
        self.assertIn("git -C \"$RUNNER_TEMP/softaworks-source\" rev-parse HEAD", self.source)
        self.assertIn("printf 'SOURCE_SHA=%s\\n' \"$actual\" >> \"$GITHUB_ENV\"", self.source)
        self.assertNotIn("steps.upstream.outputs.stale", self.source)

    def test_proposal_requires_actual_selected_content_change(self):
        self.assertIn("git diff --cached --quiet", self.source)
        self.assertIn("if: steps.stage.outputs.changed == 'true'", self.source)
        self.assertIn("gh pr create --base main --head", self.source)
        self.assertIn("gh pr edit", self.source)
        self.assertNotRegex(self.source, r"(?m)^\s*gh pr (?:merge|review)\b")

    def test_existing_governed_paths_and_credentials_retained(self):
        self.assertIn("environment: external-skills-sync", self.source)
        self.assertIn("vars.SOFTAWORKS_SKILLS", self.source)
        self.assertIn("secrets.AOS_SKILLS_SYNC_TOKEN", self.source)
        self.assertIn("skills/softaworks/agent-toolkit", self.source)
        self.assertIn("automation/softaworks-skills-sync", self.source)



class CurrentRunbookSelectionTests(unittest.TestCase):
    """Active provisioning is guarded against reselecting a retired vendor skill."""

    @classmethod
    def setUpClass(cls):
        cls.runbook = (ROOT / "docs" / "SOFTAWORKS-SKILLS-SYNC.md").read_text(
            encoding="utf-8"
        )
        cls.managed = json.loads(
            (ROOT / "skills" / "softaworks" / "agent-toolkit" / "manifest.json").read_text(
                encoding="utf-8"
            )
        )["selected_skills"]

    def assert_active_selection_matches_manifest(self, source):
        section = re.search(
            r"(?ms)^### Current managed skill selection[^\n]*\n(.*?)(?=^#{2,3} |\Z)",
            source,
        )
        self.assertIsNotNone(section, "Current managed selection heading is required")
        literal = re.search(r"(?m)^```text\n([^\n]+)\n```", section.group(1))
        self.assertIsNotNone(literal, "Current comma-separated value is required")
        slugs = literal.group(1).split(",")
        self.assertEqual(slugs, self.managed)

        provisioning = re.search(
            r"(?ms)^### One-paste owner provisioning[^\n]*\n(.*?)(?=^## |\Z)",
            source,
        )
        self.assertIsNotNone(provisioning, "Active provisioning heading is required")
        array = re.search(
            r"(?ms)^    \$skills = @\(\n(.*?)^    \)\s*$",
            provisioning.group(1),
        )
        self.assertIsNotNone(array, "Current PowerShell array is required")
        actual = [line.strip() for line in array.group(1).splitlines() if line.strip()]
        expected = [
            "'" + slug + "'" + ("," if index < len(self.managed) - 1 else "")
            for index, slug in enumerate(self.managed)
        ]
        self.assertEqual(actual, expected)
        self.assertIn("$value = $skills -join ','", provisioning.group(1))
        self.assertEqual(
            provisioning.group(1).count("gh variable set SOFTAWORKS_SKILLS"), 1
        )
        self.assertNotIn("session-handoff", slugs)
        self.assertNotIn("session-handoff", array.group(1))

    def test_active_selection_and_powershell_match_managed_21_skills(self):
        self.assertEqual(len(self.managed), 21)
        self.assertNotIn("session-handoff", self.managed)
        self.assert_active_selection_matches_manifest(self.runbook)

    def test_negative_reintroduced_slug_in_value_is_rejected(self):
        current = ",".join(self.managed)
        self.assertIn(current, self.runbook)
        changed = self.runbook.replace(current, current + ",session-handoff", 1)
        with self.assertRaises(AssertionError):
            self.assert_active_selection_matches_manifest(changed)

    def test_negative_reintroduced_slug_in_powershell_is_rejected(self):
        marker = "        'skill-judge',"
        self.assertIn(marker, self.runbook)
        changed = self.runbook.replace(
            marker, "        'session-handoff',\n" + marker, 1
        )
        with self.assertRaises(AssertionError):
            self.assert_active_selection_matches_manifest(changed)

    def test_dated_historical_22_skill_record_is_allowed(self):
        historic = (
            self.runbook
            + "\n## Historical 2026-11-22 selection (not executable)\n"
            + ",".join(self.managed) + ",session-handoff\n"
        )
        self.assert_active_selection_matches_manifest(historic)


class RequiredCiCoverageExecutionTests(unittest.TestCase):
    """Independent Linux-executed guard for the Windows coverage validator."""

    def test_windows_source_checker_is_wired_to_required_ci(self):
        workflow = (ROOT / ".github/workflows" / "validate.yml").read_text(encoding="utf-8")
        validator = (ROOT / "scripts" / "validate.py").read_text(encoding="utf-8")
        self.assertRegex(workflow, r"(?m)^        run: python scripts/validate\.py\s*$")
        self.assertIn("test_sync_workflow.py -v", workflow)
        self.assertRegex(
            validator, r"(?m)^\s+errors\.extend\(check_ci_test_discoverability\(")


if __name__ == "__main__":
    unittest.main()
