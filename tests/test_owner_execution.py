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
    authorised: bool = True
    candidates: tuple = ("eligible-sample",)


@dataclass(frozen=True)
class Receipt:
    revision: str
    environment: str
    candidate: str
    check: str = "validation"
    passed: bool = True


class Blocked(Exception):
    """Allowlisted messages only; do not emit candidate values or raw exceptions."""


def representative_procedure(state, receipt, validate, compare, expected_revision="revision-1"):
    """Use verified known inputs, reuse applicable PASS, retry read-only comparison."""
    if not state.authorised:
        raise Blocked("authority: obtain scoped owner authority")
    if state.branch != "feature/example" or not state.clean:
        raise Blocked("checkout: reconcile branch or local changes safely")
    if state.revision != expected_revision:
        raise Blocked("revision: reconcile the intended pinned revision")
    if len(state.candidates) != 1:
        raise Blocked("discovery: resolve eligible input selection")
    candidate = state.candidates[0]
    expected = Receipt(state.revision, state.environment, candidate)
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

    def run_example(self, state=None, receipt=None, expected_revision="revision-1"):
        with patch("builtins.input", side_effect=AssertionError("unexpected owner prompt")):
            return representative_procedure(
                self.state if state is None else state,
                receipt, self.validate, self.compare, expected_revision,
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
