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


from validate import check_handoff_checkpoint


class HandoffCheckpointContractTests(unittest.TestCase):
    """Source and synthetic fixture checks, not agent or provider behaviour tests."""

    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        cls.checkpoint = (root / "HANDOFF.md").read_text(encoding="utf-8")
        cls.skill = (root / "skills/custom/handoff/SKILL.md").read_text(encoding="utf-8")
        cls.template = (root / "skills/custom/handoff/references/HANDOFF.template.md").read_text(encoding="utf-8")

    def test_real_checkpoint_complete(self):
        self.assertEqual(check_handoff_checkpoint(self.checkpoint), [])

    def test_missing_heading_and_field(self):
        self.assertTrue(any("section" in x for x in check_handoff_checkpoint(
            self.checkpoint.replace("## Project context", "## Removed context")
        )))
        line = next(x for x in self.checkpoint.splitlines() if x.startswith("- **Repository:**"))
        self.assertTrue(any("field" in x for x in check_handoff_checkpoint(
            self.checkpoint.replace(line, "- **Repository:**")
        )))

    def test_undated_observation_is_flagged(self):
        line = next(x for x in self.checkpoint.splitlines() if x.startswith("- **Observed at:**"))
        self.assertTrue(any("dated" in x for x in check_handoff_checkpoint(
            self.checkpoint.replace(line, "- **Observed at:** current, not checked")
        )))

    def test_terminal_action_and_carrying_pr_violations(self):
        status = next(x for x in self.checkpoint.splitlines() if x.startswith("- **Status:**"))
        remaining = next(x for x in self.checkpoint.splitlines() if x.startswith("- **Remaining in authorised scope:**"))
        next_action = next(
            x for x in self.checkpoint.splitlines()
            if x.startswith("- **Next authorised action:**")
            or x.startswith("- **Next authorised implementation action:**")
        )
        invalid = self.checkpoint.replace(status, "- **Status:** `no-active-work`")
        invalid = invalid.replace(remaining, "- **Remaining in authorised scope:** Run more tests.")
        invalid = invalid.replace(next_action, "- **Next authorised action:** Continue implementation.")
        self.assertTrue(any("terminal" in x for x in check_handoff_checkpoint(invalid)))
        terminal = invalid.replace("- **Remaining in authorised scope:** Run more tests.",
                                   "- **Remaining in authorised scope:** None in scope.")
        terminal = terminal.replace("- **Next authorised action:** Continue implementation.",
                                    "- **Next authorised action:** None.")
        self.assertEqual(check_handoff_checkpoint(terminal), [])
        self.assertTrue(any("carrying-PR" in x for x in check_handoff_checkpoint(
            terminal + "\nThis PR is open awaiting owner review.\n"
        )))

    def test_suspected_secret_is_flagged_without_value(self):
        result = check_handoff_checkpoint(self.checkpoint + "\npassword: specimen_only_123456\n")
        self.assertTrue(any("possible credential" in x for x in result))
        self.assertNotIn("specimen_only_123456", str(result))

    def test_source_defines_negative_authority_and_evidence_cases(self):
        for phrase in ("read-only", "frozen inventories", "Trivial edits",
                       "without a second owner instruction", "skip the write",
                       "not native provider skill discovery"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)

    def test_refresh_fidelity_instruction_and_template(self):
        # Source-contract evidence; cannot prove a provider follows the instruction.
        for clause in ("**Refresh fidelity:**", "Before replacing an existing checkpoint",
                       "owner-requested transfer", "do not silently drop",
                       "explain material deletions"):
            with self.subTest(clause=clause):
                self.assertIn(clause.casefold(), self.skill.casefold())
        for clause in ("On refresh, compare", "still-valid material capabilities",
                       "verified supersession", "owner-report explanation"):
            with self.subTest(clause=clause):
                self.assertIn(clause, self.template)

    def test_aos_checkpoint_retains_current_durable_interface_context(self):
        # Regression for the observed Codex P1 omission, not a general semantic validator.
        context = self.checkpoint.split("## Project context\n", 1)[1].split(
            "\n## Current execution state", 1
        )[0]
        for marker in ("skills/custom/handoff/SKILL.md",
                       "skills/custom/session-transfer/SKILL.md", "PowerShell 7.6"):
            with self.subTest(marker=marker):
                self.assertIn(marker, context)



from validate import check_session_transfer_contract


class SessionTransferSourceContractTests(unittest.TestCase):
    """Static source evidence only: these tests do not invoke a provider or agent."""

    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        cls.paths = (
            "skills/custom/session-transfer/SKILL.md",
            "skills/custom/session-transfer/references/HANDOVER.template.md",
            "skills/custom/session-transfer/references/HANDBACK.template.md",
        )
        cls.sources = {
            path: (root / path).read_text(encoding="utf-8") for path in cls.paths
        }

    def test_real_skill_and_distinct_templates_conform(self):
        self.assertEqual(check_session_transfer_contract(self.sources), [])
        skill = self.sources[self.paths[0]]
        self.assertEqual(check_skill(self.paths[0], skill), [])

    def test_missing_template_or_version_fails(self):
        for path in self.paths[1:]:
            with self.subTest(path=path):
                sources = dict(self.sources)
                del sources[path]
                self.assertTrue(check_session_transfer_contract(sources))
                sources[path] = self.sources[path].replace(
                    "> Template version: 1.0", "> Template version: Not verified"
                )
                self.assertTrue(any("version" in x for x in
                                    check_session_transfer_contract(sources)))

    def test_missing_required_section_or_field_fails(self):
        path = self.paths[1]
        sources = dict(self.sources)
        sources[path] = self.sources[path].replace(
            "## Constraints and exclusions", "## Removed heading"
        )
        self.assertTrue(any("section" in x for x in
                            check_session_transfer_contract(sources)))
        sources[path] = self.sources[path].replace(
            "- **Applicable skills and compatibility:**",
            "- **Removed skills:**",
        )
        self.assertTrue(any("field" in x for x in
                            check_session_transfer_contract(sources)))

    def test_no_request_and_side_effect_prohibitions_are_in_source(self):
        skill = self.sources[self.paths[0]]
        for phrase in (
            "No request, no transfer", "ordinary task completion",
            "checkpoint", "do not create a child", "does **not** count as an explicit owner request",
            "No transfer", "never edits it", "independent native skill discovery",
            "Do not chain children", "read-only",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.casefold(), skill.casefold())




class SelectiveGuidanceRefactorTests(unittest.TestCase):
    """Source-only contract tests, not evidence of provider-native loading."""

    @classmethod
    def setUpClass(cls):
        cls.root = Path(__file__).resolve().parents[1]
        cls.guides = (
            "engineering-review.md",
            "windows-operator-commands.md",
            "aws-cli-preflight.md",
            "operator-evidence.md",
            "roadmap-and-artefacts.md",
        )

    def read(self, path):
        return (self.root / path).read_text(encoding="utf-8")

    def test_exact_five_guides_with_canonical_entry_cues(self):
        names = sorted(path.name for path in (self.root / "guidance").glob("*.md")
                       if path.name not in ("README.md", "external-skills.md", "frontmatter.md"))
        self.assertEqual(names, sorted(self.guides))
        index = self.read("guidance/README.md")
        operating = self.read("core/operating-principles.md")
        for name in self.guides:
            with self.subTest(name=name):
                self.assertIn(name, index)
                self.assertIn(name, operating)
                self.assertIn("**Load when:**", self.read("guidance/" + name))
        self.assertIn("six mandatory core themes", operating)
        self.assertIn("five canonical themes", operating)

    def test_published_anchors_and_bound_synthetic_examples_remain(self):
        development = self.read("core/development.md")
        process = self.read("core/process-governance.md")
        for heading in (
            "## Scope-first implementation review",
            "### Optional worked review coverage example",
            "### Compact validation receipt and overlapping selections",
            "### PowerShell 7.6 baseline",
            "### Owner-executable PowerShell command delivery",
            "### AWS CLI authentication and identity preflight",
            "### Downloaded PowerShell scripts and execution policy",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, development)
        for heading in (
            "### Authority-first preflight",
            "### Minimal structured evidence handback",
            "### Roadmap structure and chronology",
            "## Work-package naming and allocation",
            "## Document lifecycle and responsibilities",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, process)
        self.assertIn("$policyProbe = @'", development)
        self.assertIn("# AOS-SYNTHETIC-SHARED-BEGIN", development)
        self.assertIn("# AOS-SYNTHETIC-SHARED-END", development)

    def test_powershell_baseline_guard_alignment(self):
        # Guard source parity; actual parser/runtime checks are performed by validate.py.
        for path, token in (
            ("scripts/validate.py", "$PSVersionTable.PSVersion.Minor -lt 6"),
            ("tests/temporary-file-ownership.ps1", "$PSVersionTable.PSVersion.Minor -lt 6"),
            ("core/development.md", "$policy.Minor -lt 6"),
        ):
            with self.subTest(path=path):
                source = self.read(path)
                self.assertIn(token, source)
                self.assertNotIn(token.replace("-lt 6", "-lt 7"), source)
        workflow = self.read(".github/workflows/validate.yml")
        self.assertIn("PowerShell-7.6.9-win-x64.zip", workflow)
        self.assertIn("ce7484804c0f0ad4dda10c958e71acdaf7eebfb22505c1b480f89e0e9f1da94d", workflow)
        self.assertIn('powershell-77-baseline', self.read("core/development.md"))
        self.assertIn('powershell-77-baseline', self.read("guidance/windows-operator-commands.md"))

    def test_operator_authority_and_reporting_negative_cases(self):
        evidence = self.read("guidance/operator-evidence.md")
        aws = self.read("guidance/aws-cli-preflight.md")
        windows = self.read("guidance/windows-operator-commands.md")
        reporting = self.read("core/reporting.md")
        self.assertIn("read-only", evidence)
        self.assertIn("revocation", evidence)
        self.assertIn("not permission", evidence)
        self.assertIn("sts get-caller-identity", aws)
        self.assertIn("credential precedence", aws)
        self.assertIn("git pull --ff-only", windows)
        self.assertIn("Set-Location -LiteralPath", windows)
        self.assertIn('<a id="required-completion-and-handover-report"></a>', reporting)
        self.assertIn("## Required completion report, every prompt", reporting)
        self.assertIn("only after an explicit owner request", reporting)


class IntegratedRoutingAndAnchorTests(unittest.TestCase):
    """Cross-file source contracts only, not runtime or provider discovery."""

    @classmethod
    def setUpClass(cls):
        cls.root = Path(__file__).resolve().parents[1]
        cls.entry = (cls.root / "core/operating-principles.md").read_text(encoding="utf-8")

    @staticmethod
    def routing_errors(entry):
        """Match each named activation to its own destination, not just presence."""
        import re
        triggered = next((line for line in entry.splitlines()
                          if line.startswith("**Triggered specialist retrieval")), "")
        routes = dict((label.casefold(), target)
                      for label, target in re.findall(r"\[([^]]+)\]\(([^)]+)\)", triggered))
        expected = {
            "engineering review": "../guidance/engineering-review.md",
            "windows operator commands": "../guidance/windows-operator-commands.md",
            "aws preflight": "../guidance/aws-cli-preflight.md",
            "operator evidence": "../guidance/operator-evidence.md",
            "roadmap and artefacts": "../guidance/roadmap-and-artefacts.md",
        }
        return [label for label, target in expected.items() if routes.get(label) != target]

    @staticmethod
    def fragments(source):
        """Subset of GitHub heading anchors and explicit compatibility IDs."""
        import re
        headings = re.findall(r"(?m)^#{1,6}\s+(.+?)\s*$", source)
        ids = set(re.findall(r'<a id="([^"]+)"></a>', source))
        for heading in headings:
            normal = re.sub(r"[^a-z0-9 -]", "", heading.casefold().replace("`", ""))
            ids.add(re.sub(r"-+", "-", normal.strip().replace(" ", "-")))
        return ids

    def test_five_activation_routes_are_distinct_and_correct(self):
        self.assertEqual(self.routing_errors(self.entry), [])
        for file in (
            "engineering-review.md", "windows-operator-commands.md",
            "aws-cli-preflight.md", "operator-evidence.md",
            "roadmap-and-artefacts.md",
        ):
            with self.subTest(guide=file):
                source = (self.root / "guidance" / file).read_text(encoding="utf-8")
                self.assertIn("**Load when:**", source)
        mutated = self.entry.replace(
            "[AWS preflight](../guidance/aws-cli-preflight.md)",
            "[AWS preflight](../guidance/engineering-review.md)", 1,
        )
        self.assertIn("aws preflight", self.routing_errors(mutated))

    def test_critical_fragment_targets_and_mutated_anchor(self):
        cases = (
            ("guidance/engineering-review.md", "scope-first-implementation-review"),
            ("guidance/windows-operator-commands.md", "owner-executable-powershell-command-delivery"),
            ("guidance/aws-cli-preflight.md", "aws-cli-authentication-and-identity-preflight"),
            ("guidance/operator-evidence.md", "evidence-backed-operator-execution"),
            ("guidance/roadmap-and-artefacts.md", "documentation-discipline"),
            ("core/development.md", "downloaded-powershell-scripts-and-execution-policy"),
            ("core/reporting.md", "required-completion-and-handover-report"),
            ("core/prompting.md", "product-aware-session-coordination"),
            ("docs/DESIGN.md", "continuity-contracts-aos-gov-028"),
            ("skills/custom/handoff/SKILL.md", "merge-stable-handoff-and-roadmap-outcomes"),
        )
        for path, fragment in cases:
            with self.subTest(target=path + "#" + fragment):
                source = (self.root / path).read_text(encoding="utf-8")
                self.assertIn(fragment, self.fragments(source))
        original = (self.root / "guidance/engineering-review.md").read_text(encoding="utf-8")
        broken = original.replace(
            "## Scope-first implementation review", "## Retired review heading", 1,
        )
        self.assertNotIn("scope-first-implementation-review", self.fragments(broken))

    def test_canonical_roadmap_contract_uses_shared_validator(self):
        # The independent synthetic suite exercises allocations without fixing
        # continuity-specific numbers or treating proposed candidates as active.
        from validate import check_roadmap_allocations
        roadmap = (self.root / "docs/ROADMAP.md").read_text(encoding="utf-8")
        self.assertEqual(check_roadmap_allocations(roadmap), [])



if __name__ == "__main__":
    unittest.main()


class FeatureBranchOnlySourceTests(unittest.TestCase):
    def test_canonical_rule_and_routing_remain_aligned(self):
        root = Path(__file__).resolve().parents[1]
        required = {
            "core/git-permissions.md": (
                "Do not create, use or recommend additional Git worktrees",
                "Do not create another worktree, automatically stash, reset, clean",
                "stop the affected action",
            ),
            "core/operating-principles.md": ("git-permissions.md#feature-branch-only-execution",),
            "core/prompting.md": ("do not propose additional worktrees",),
            "guidance/external-skills.md": ("| Incompatible | Do not invoke worktree", "worktree-based lifecycle is incompatible"),
            "skills/custom/session-transfer/references/HANDOVER.template.md": ("no additional worktrees", "safe stop on local conflict"),
        }
        for path, phrases in required.items():
            with self.subTest(path=path):
                source = (root / path).read_text(encoding="utf-8")
                for phrase in phrases:
                    self.assertIn(phrase, source)
