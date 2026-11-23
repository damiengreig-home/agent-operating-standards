"""Offline checks for native GitHub scheduling and review-only sync boundaries.

These intentionally parse a narrow workflow contract without extra dependencies.
They supplement the existing importer fixture tests and source validation.
"""
from pathlib import Path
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
