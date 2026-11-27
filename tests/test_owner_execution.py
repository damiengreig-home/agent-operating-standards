"""Representative synthetic owner procedure, not a production helper or agent test.

No real repository, private input, external calls or mutations are used. The
callbacks stand in for already verified machine-readable discovery and checks.
"""
from dataclasses import dataclass, replace
import unittest
from unittest.mock import Mock, patch


@dataclass(frozen=True)
class State:
    branch: str = "feature/example"
    revision: str = "revision-1"
    environment: str = "environment-1"
    clean: bool = True
    authorised: bool = True  # Existing verified owner decision covers the operation.
    candidates: tuple = ("eligible-sample",)
    default_candidate: str = ""  # Verified configured acceptance default, if any.
    digest: str = "digest-1"
    conflicting_evidence: bool = False


@dataclass(frozen=True)
class Receipt:
    revision: str
    environment: str
    candidate: str
    check: str = "validation"
    passed: bool = True
    digest: str = "digest-1"


class Blocked(Exception):
    """Allowlisted messages only; do not emit candidate values or raw exceptions."""


def representative_procedure(
    state, receipt, validate, compare, expected_revision="revision-1", override=None,
):
    """Use verified known inputs, reuse applicable PASS, retry read-only comparison."""
    if not state.authorised:
        raise Blocked(
            "authority: may the read-only comparison and its validation run? "
            "Scoped permission is missing. Grant authority or decline; "
            "without it no checks proceed."
        )
    if state.branch != "feature/example" or not state.clean:
        raise Blocked("checkout: reconcile branch or local changes safely")
    if state.revision != expected_revision:
        raise Blocked("revision: reconcile the intended pinned revision")
    if state.conflicting_evidence:
        raise Blocked(
            "evidence: provenance records disagree for the selected input; reconcile "
            "against approved local records or withhold acceptance; no checks proceed."
        )
    if override is not None:
        if override not in state.candidates:
            raise Blocked("discovery: optional override is ineligible; correct or omit it")
        candidate = override
    elif state.default_candidate:
        if state.default_candidate not in state.candidates:
            raise Blocked("discovery: configured default is ineligible; correct configuration")
        candidate = state.default_candidate
    elif len(state.candidates) == 1:
        candidate = state.candidates[0]
    else:
        raise Blocked(
            "discovery: no unique eligible input under the selection rule; "
            "resolve the approved selection or withhold validation"
        )
    expected = Receipt(state.revision, state.environment, candidate, digest=state.digest)
    if receipt != expected:
        try:
            passed = validate(candidate)
        except Exception:
            raise Blocked("validation: inspect approved local diagnostics") from None
        if passed is not True:
            raise Blocked("validation: correct failed prerequisite before comparison")
        receipt = expected
    # The comparison is explicitly read-only; no automatic retry of mutations.
    try:
        passed = compare(candidate)
    except Exception:
        return receipt, "comparison: inspect approved local diagnostics; validation retained"
    if passed is not True:
        return receipt, "comparison: correct failed comparison; validation retained"
    return receipt, "PASS"


class OwnerExecutionExamples(unittest.TestCase):
    def setUp(self):
        self.state = State()
        self.validate = Mock(return_value=True)
        self.compare = Mock(return_value=True)
        self.receipt = Receipt("revision-1", "environment-1", "eligible-sample")

    def run_example(self, state=None, receipt=None, expected_revision="revision-1", override=None):
        with patch("builtins.input", side_effect=AssertionError("unexpected owner prompt")):
            return representative_procedure(
                self.state if state is None else state,
                receipt, self.validate, self.compare, expected_revision, override,
            )

    def test_known_values_execute_without_manual_entry(self):
        receipt, result = self.run_example()
        self.assertEqual((receipt, result), (self.receipt, "PASS"))
        self.validate.assert_called_once_with("eligible-sample")
        self.compare.assert_called_once_with("eligible-sample")

    def test_valid_receipt_skips_redundant_validation(self):
        self.assertEqual(self.run_example(receipt=self.receipt), (self.receipt, "PASS"))
        self.validate.assert_not_called()
        self.compare.assert_called_once_with("eligible-sample")

    def test_changed_revision_environment_or_input_revalidates(self):
        for state in (
            replace(self.state, revision="revision-2"),
            replace(self.state, environment="environment-2"),
            replace(self.state, candidates=("different-eligible-sample",)),
        ):
            with self.subTest(state=state):
                self.validate.reset_mock()
                receipt, result = self.run_example(
                    state, self.receipt, expected_revision=state.revision,
                )
                self.assertEqual(result, "PASS")
                self.assertNotEqual(receipt, self.receipt)
                self.validate.assert_called_once_with(state.candidates[0])

    def test_configured_default_reuses_authority_and_receipt_without_prompt(self):
        state = replace(
            self.state, candidates=("other-eligible", "eligible-sample"),
            default_candidate="eligible-sample",
        )
        self.assertEqual(self.run_example(state, self.receipt), (self.receipt, "PASS"))
        self.validate.assert_not_called()
        self.compare.assert_called_once_with("eligible-sample")

    def test_optional_override_is_explicit_and_checked(self):
        state = replace(
            self.state, candidates=("eligible-sample", "other-eligible"),
            default_candidate="eligible-sample",
        )
        with self.assertRaisesRegex(Blocked, "^discovery: optional override is ineligible") as error:
            self.run_example(state, self.receipt, override="synthetic-private-value")
        self.assertNotIn("synthetic-private-value", str(error.exception))
        self.validate.assert_not_called()
        self.compare.assert_not_called()
        receipt, result = self.run_example(state, self.receipt, override="other-eligible")
        self.assertEqual((receipt.candidate, result), ("other-eligible", "PASS"))
        self.validate.assert_called_once_with("other-eligible")

    def test_invalid_configured_default_stops_without_guessing(self):
        state = replace(self.state, default_candidate="synthetic-private-value")
        with self.assertRaisesRegex(Blocked, "^discovery: configured default is ineligible") as error:
            self.run_example(state, self.receipt)
        self.assertNotIn("synthetic-private-value", str(error.exception))
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_changed_digest_requires_machine_revalidation(self):
        state = replace(self.state, digest="digest-2")
        receipt, result = self.run_example(state, self.receipt)
        self.assertEqual((receipt.digest, result), ("digest-2", "PASS"))
        self.validate.assert_called_once_with("eligible-sample")

    def test_conflict_stops_with_actionable_redacted_diagnostic(self):
        state = replace(
            self.state, conflicting_evidence=True, digest="synthetic-private-digest",
        )
        with self.assertRaisesRegex(Blocked, "^evidence:") as error:
            self.run_example(state, self.receipt)
        message = str(error.exception)
        self.assertIn("provenance records disagree for the selected input", message)
        self.assertIn("approved local records or withhold acceptance", message)
        self.assertIn("no checks proceed", message)
        self.assertNotIn("synthetic-private-digest", message)
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_missing_authority_explains_decision_and_consequence(self):
        with self.assertRaisesRegex(Blocked, "^authority:") as error:
            self.run_example(replace(self.state, authorised=False), self.receipt)
        self.assertIn("may the read-only comparison and its validation run?", str(error.exception))
        self.assertIn("Scoped permission is missing", str(error.exception))
        self.assertIn("Grant authority or decline", str(error.exception))
        self.assertIn("no checks proceed", str(error.exception))
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_failed_receipt_or_wrong_check_revalidates(self):
        for receipt in (
            replace(self.receipt, passed=False),
            replace(self.receipt, check="unrelated"),
        ):
            with self.subTest(receipt=receipt):
                self.validate.reset_mock()
                self.assertEqual(self.run_example(receipt=receipt)[1], "PASS")
                self.validate.assert_called_once()

    def test_safe_checkout_conflict_stops_before_checks(self):
        for state in (
            replace(self.state, branch="main"), replace(self.state, clean=False),
        ):
            with self.subTest(state=state), self.assertRaisesRegex(Blocked, "^checkout:"):
                self.run_example(state, self.receipt)
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_unexpected_revision_stops_before_checks(self):
        with self.assertRaisesRegex(Blocked, "^revision:"):
            self.run_example(replace(self.state, revision="revision-2"), self.receipt)
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_missing_authority_stops_even_with_pass(self):
        with self.assertRaisesRegex(Blocked, "^authority:"):
            self.run_example(replace(self.state, authorised=False), self.receipt)
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_missing_or_ambiguous_candidates_stop(self):
        for candidates in ((), ("eligible-1", "eligible-2")):
            with self.subTest(candidates=candidates), self.assertRaisesRegex(Blocked, "^discovery:"):
                self.run_example(replace(self.state, candidates=candidates))
        self.validate.assert_not_called()
        self.compare.assert_not_called()

    def test_failed_prerequisite_prevents_dependent_comparison(self):
        self.validate.return_value = False
        with self.assertRaisesRegex(Blocked, "^validation:"):
            self.run_example()
        self.compare.assert_not_called()

    def test_redacted_validation_failure(self):
        self.validate.side_effect = RuntimeError("synthetic-secret-value")
        with self.assertRaisesRegex(Blocked, "^validation: inspect approved local diagnostics") as error:
            self.run_example()
        self.assertNotIn("synthetic-secret-value", str(error.exception))
        self.compare.assert_not_called()

    def test_targeted_retry_retains_receipt_and_redacts_failure(self):
        self.compare.side_effect = [RuntimeError("synthetic-private-value"), True]
        receipt, result = self.run_example()
        self.assertEqual(receipt, self.receipt)
        self.assertIn("comparison:", result)
        self.assertIn("inspect approved local diagnostics", result)
        self.assertNotIn("synthetic-private-value", result)
        self.assertEqual(self.run_example(receipt=receipt), (receipt, "PASS"))
        self.validate.assert_called_once()
        self.assertEqual(self.compare.call_count, 2)


if __name__ == "__main__":
    unittest.main()
