"""AOS allocator and native Git diff assurance: deterministic source/synthetic tests."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate import (check_roadmap_allocations, check_ci_test_discoverability,
                      check_canonical_entry_links, check_markdown_fragments)


def specimen():
    """A tiny valid allocator with a reserved proposal and detailed headings."""
    return (
        "# AOS fixture\n\n"
        "## Work-package allocations\n\n"
        "| Identifier | Workstream | Intended outcome |\n"
        "| --- | --- | --- |\n"
        "| \x60AOS-GOV-001\x60 | GOV, governance | First |\n"
        "| \x60AOS-OPS-002\x60 | OPS, operator workflows | Second |\n"
        "| **Proposed:** \x60AOS-GOV-003\x60 (unallocated) | GOV, governance | Candidate only |\n\n"
        "## Detailed workstreams\n\n"
        "### AOS-GOV-001 | First package\n\n"
        "### AOS-OPS-002 | Second package\n\n"
        "| Work package | Related test |\n"
        "| --- | --- |\n"
        "| \x60AOS-OPS-002\x60 | mapping reference, not allocation |\n\n"
        "Historical AOS-OPS-099 and proposed AOS-QA-100 are narrative references.\n"
    )


class CanonicalRoadmapAllocationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.real_roadmap = (ROOT / "docs/ROADMAP.md").read_text(encoding="utf-8")

    def assert_rejected(self, source, fragment):
        found = check_roadmap_allocations(source)
        self.assertTrue(any(fragment in issue for issue in found), found)

    def test_current_authoritative_roadmap(self):
        self.assertEqual(check_roadmap_allocations(self.real_roadmap), [])

    def test_valid_contiguous_allocations_proposal_and_specialist_mapping(self):
        self.assertEqual(check_roadmap_allocations(specimen()), [])
        new = specimen().replace(
            "### AOS-OPS-002 | Second package",
            "### AOS-OPS-002 | Second package\n\n"
            "AOS-QA-004 is mentioned historically, not allocated"
        )
        self.assertEqual(check_roadmap_allocations(new), [])

    def test_fenced_historical_examples_are_not_active_or_competing(self):
        source = specimen() + (
            "\n\x60\x60\x60markdown\n"
            "## Work-package allocations\n"
            "| Identifier | Workstream | Intended outcome |\n"
            "| --- | --- | --- |\n"
            "| \x60AOS-QA-004\x60 | QA, integrated assurance | Example only |\n"
            "### AOS-QA-004 | Historical fenced example\n"
            "\x60\x60\x60\n"
        )
        self.assertEqual(check_roadmap_allocations(source), [])

    def test_new_active_declaration_without_allocation_fails(self):
        self.assert_rejected(
            specimen() + "\n### AOS-QA-004 | New active work\n",
            "active package AOS-QA-004 missing canonical allocation"
        )

    def test_missing_and_duplicate_rows_fail(self):
        row = "| \x60AOS-OPS-002\x60 | OPS, operator workflows | Second |\n"
        self.assert_rejected(specimen().replace(row, ""), "active package AOS-OPS-002 missing")
        self.assert_rejected(specimen().replace(row, row + row), "duplicate allocation identifier")

    def test_sequence_gap_or_reorder_fails(self):
        wrong = specimen().replace("AOS-OPS-002", "AOS-OPS-004")
        self.assert_rejected(wrong, "allocation sequence expected 002")
        a = "| \x60AOS-GOV-001\x60 | GOV, governance | First |\n"
        b = "| \x60AOS-OPS-002\x60 | OPS, operator workflows | Second |\n"
        self.assert_rejected(specimen().replace(a + b, b + a), "allocation sequence expected 001")

    def test_wrong_stream_and_proposal_classification_fail(self):
        self.assert_rejected(
            specimen().replace("OPS, operator workflows | Second", "GOV, governance | Second", 1),
            "workstream mismatch"
        )
        self.assert_rejected(
            specimen().replace("**Proposed:** ", "", 1),
            "proposal requires both"
        )
        self.assert_rejected(
            specimen() + "\n### AOS-GOV-003 | Not authorised to activate\n",
            "proposed/unallocated AOS-GOV-003 has active heading"
        )

    def test_misplaced_row_and_competing_register_fail(self):
        row = "| \x60AOS-OPS-002\x60 | OPS, operator workflows | Second |\n"
        misplaced = specimen().replace(row, "").replace(
            "## Detailed workstreams\n",
            "## Detailed workstreams\n\n" + row, 1
        )
        self.assert_rejected(misplaced, "misplaced allocation row")
        competing = specimen() + (
            "\n| Step | Work package | Outcome and dependency | Execution authority |\n"
            "| --- | --- | --- | --- |\n"
            "| 1 | \x60AOS-OPS-002\x60 | Detail | None |\n"
        )
        self.assert_rejected(competing, "competing allocation table")

    def test_multiple_or_missing_canonical_tables_fail(self):
        self.assert_rejected(specimen().replace(
            "## Detailed workstreams",
            "## Work-package allocations\n\n## Detailed workstreams"
        ), "exactly one ## Work-package allocations")
        self.assert_rejected(specimen().replace(
            "| Identifier | Workstream | Intended outcome |",
            "| Package | Workstream | Intended outcome |"
        ), "exactly one canonical allocation table")


@unittest.skipUnless(shutil.which("git"), "native Git executable unavailable")
class GitDiffWhitespaceBoundaryTests(unittest.TestCase):
    def git(self, folder, *args):
        return subprocess.run(
            ["git", "-C", str(folder), *args], capture_output=True, text=True, check=False
        )

    def test_exact_commit_triple_dot_diff_detects_trailing_whitespace(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)
            self.assertEqual(self.git(repo, "init", "-q").returncode, 0)
            self.assertEqual(self.git(repo, "config", "user.name", "AOS Fixture").returncode, 0)
            self.assertEqual(self.git(repo, "config", "user.email", "fixture@example.invalid").returncode, 0)
            target = repo / "synthetic.txt"
            target.write_text("clean\n", encoding="utf-8")
            self.assertEqual(self.git(repo, "add", "synthetic.txt").returncode, 0)
            self.assertEqual(self.git(repo, "commit", "-qm", "base").returncode, 0)
            base = self.git(repo, "rev-parse", "HEAD").stdout.strip()
            target.write_text("clean\nnew valid line\n", encoding="utf-8")
            self.assertEqual(self.git(repo, "commit", "-qam", "valid head").returncode, 0)
            good = self.git(repo, "rev-parse", "HEAD").stdout.strip()
            self.assertEqual(self.git(repo, "diff", "--check", f"{base}...{good}").returncode, 0)
            target.write_text("clean\nnew valid line\nbad trailing spaces  \n", encoding="utf-8")
            self.assertEqual(self.git(repo, "commit", "-qam", "invalid head").returncode, 0)
            bad = self.git(repo, "rev-parse", "HEAD").stdout.strip()
            result = self.git(repo, "diff", "--check", f"{base}...{bad}")
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("trailing whitespace", result.stdout + result.stderr)
            self.assertNotEqual(
                self.git(repo, "cat-file", "-e", f"{'f' * 40}^{{commit}}").returncode, 0
            )

    def test_workflow_exact_refs_and_fail_closed_native_check_are_wired(self):
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        for token in (
            "github.event.pull_request.base.sha",
            "github.event.pull_request.head.sha",
            "github.event_name == 'pull_request'",
            "git diff --check",
            "git merge-base",
            "git cat-file -e",
            "throw",
        ):
            with self.subTest(token=token):
                self.assertIn(token, workflow)
        self.assertNotIn("pull_request_target:", workflow)



class CiDiscoverabilityAndEntryTests(unittest.TestCase):
    """Real workflow + isolated positive/negative contracts on the executed suite."""

    @staticmethod
    def workflow(windows="test_alpha.py", linux="test_linux.py", validator=True):
        steps = "      - run: python scripts/validate.py\n" if validator else ""
        return (
            "jobs:\n"
            "  validate:\n"
            "    runs-on: windows-latest\n"
            "    steps:\n" + steps +
            "      - run: python -m unittest discover -s tests -p " + windows + " -v\n"
            "  test-selective-skills:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      - run: python3 -m unittest discover -s tests -p " + linux + " -v\n"
        )

    def test_real_workflow_selects_all_eligible_modules(self):
        workflow = (ROOT / ".github/workflows/validate.yml").read_text(encoding="utf-8")
        modules = {"tests/" + path.name for path in (ROOT / "tests").glob("test_*.py")}
        self.assertEqual(check_ci_test_discoverability(workflow, modules), [])

    def test_omitted_or_renamed_module_fails(self):
        modules = {"tests/test_alpha.py", "tests/test_linux.py", "tests/test_new.py"}
        errors = check_ci_test_discoverability(self.workflow(), modules)
        self.assertTrue(any("not executed" in error and "test_new.py" in error
                            for error in errors), errors)
        renamed = {"tests/test_alpha_renamed.py", "tests/test_linux.py"}
        errors = check_ci_test_discoverability(self.workflow(), renamed)
        self.assertTrue(any("not executed" in error for error in errors), errors)
        self.assertTrue(any("selects no eligible modules" in error for error in errors), errors)

    def test_platform_separation_duplicates_and_explicit_exclusions(self):
        files = {"tests/test_alpha.py", "tests/test_linux.py"}
        self.assertEqual(check_ci_test_discoverability(self.workflow(), files), [])
        repeated = self.workflow(windows="test_*.py")
        errors = check_ci_test_discoverability(repeated, files)
        self.assertTrue(any("duplicate test module selection" in error for error in errors), errors)
        files.add("tests/test_manual.py")
        self.assertEqual(
            check_ci_test_discoverability(
                self.workflow(), files,
                exclusions={"tests/test_manual.py": "Requires manual provider client"}),
            [])
        self.assertTrue(any("rationale" in error for error in
                            check_ci_test_discoverability(
                                self.workflow(), files, exclusions={"tests/test_manual.py": "x"})))

    def test_validator_must_be_executed_not_merely_defined(self):
        errors = check_ci_test_discoverability(
            self.workflow(validator=False),
            {"tests/test_alpha.py", "tests/test_linux.py"},
        )
        self.assertTrue(any("must execute python scripts/validate.py" in error
                            for error in errors), errors)

    def test_canonical_entry_ownership_and_inbound_links(self):
        required = {"AGENTS.md", "README.md", "HANDOFF.md", "docs/ROADMAP.md",
                    "docs/DECISIONS.md", "docs/CHANGELOG.md"}
        current = {path: (ROOT / path).read_text(encoding="utf-8") for path in required}
        self.assertEqual(check_canonical_entry_links(current), [])
        broken = dict(current)
        broken["README.md"] = broken["README.md"].replace(
            "[Agent contributor entry](AGENTS.md)", "Agent contributor entry", 1)
        errors = check_canonical_entry_links(broken)
        self.assertTrue(any("README.md: missing canonical entry link" in error
                            for error in errors), errors)
        del broken["docs/CHANGELOG.md"]
        self.assertTrue(any("missing canonical root/docs entry point" in error
                            for error in check_canonical_entry_links(broken)))

    def test_local_fragments_duplicate_headings_and_fence_boundary(self):
        sources = {
            "README.md": (
                "[one](docs/test.md#repeated)\n"
                "[two](docs/test.md#repeated-1)\n"
                "[anchor](docs/test.md#retained-id)\n"
                "## Own heading\n[own](#own-heading)\n"
                "~~~markdown\n[fictional](docs/test.md#not-real)\n~~~\n"
            ),
            "docs/test.md": (
                "## Repeated\n## Repeated\n"
                '<a id="retained-id"></a>\n'
                "~~~markdown\n## Not real\n~~~\n"
            ),
        }
        self.assertEqual(check_markdown_fragments(sources), [])
        bad = dict(sources)
        bad["README.md"] += "[missing](docs/test.md#not-real)\n"
        self.assertTrue(any("missing local Markdown fragment" in error
                            for error in check_markdown_fragments(bad)))
        bad["README.md"] += "[unsupported](docs/test.md#Invalid%20Fragment)\n"
        self.assertTrue(any("unsupported local Markdown fragment" in error
                            for error in check_markdown_fragments(bad)))


if __name__ == "__main__":
    unittest.main()
