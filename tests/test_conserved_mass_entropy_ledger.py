"""Executable tests for the conserved-mass-entropy falsification ledger."""
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.composed_transfers import diffusion_entropy
from examples.connection_promotion import validate_ledger
from examples.variational_certificates import entropy_product


ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "docs/data/conserved_mass_entropy_falsifiers.json"


class ConservedMassEntropyLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {case["claim_id"]: case for case in cls.ledger["cases"]}

    @staticmethod
    def _inputs(case):
        inputs = case["inputs"]
        state = tuple(Q(value) for value in inputs["state"])
        edges = tuple(
            (int(row[0]), int(row[1]), Q(row[2]))
            for row in inputs["edges"]
        )
        return state, edges, Q(inputs["h"])

    def test_ledger_has_one_accepted_and_four_refused_cases(self):
        self.assertEqual(
            validate_ledger(
                self.ledger,
                connection_id="conserved-mass-entropy",
            ),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_accepted_case_preserves_mass_and_increases_entropy(self):
        case = self.cases["CME-R001-P01"]
        state, edges, h = self._inputs(case)
        updated, comparison = diffusion_entropy(state, edges, h)
        expected = case["expected"]

        self.assertEqual([str(value) for value in updated], expected["state"])
        self.assertEqual(str(sum(state)), expected["total_before"])
        self.assertEqual(str(sum(updated)), expected["total_after"])
        self.assertEqual(entropy_product(tuple(map(int, state))), int(expected["entropy_product_before"]))
        self.assertEqual(entropy_product(tuple(map(int, updated))), int(expected["entropy_product_after"]))
        self.assertEqual(comparison, expected["entropy_comparison"])

        normalized = tuple(value / sum(updated) for value in updated)
        self.assertEqual(normalized, (Q(1, 2), Q(1, 4), Q(0), Q(1, 4)))
        # For these dyadic probabilities, -log2(p) is the denominator exponent.
        entropy_bits = sum(
            p * Q(p.denominator.bit_length() - 1, 1)
            for p in normalized
            if p
        )
        self.assertEqual(entropy_bits, Q(3, 2))

    def test_inadmissible_step_is_rejected(self):
        with self.assertRaises(ValueError):
            diffusion_entropy(*self._inputs(self.cases["CME-R001-N01"]))

    def test_signed_state_is_rejected_for_probability_interpretation(self):
        with self.assertRaises(ValueError):
            diffusion_entropy(*self._inputs(self.cases["CME-R001-N02"]))

    def test_zero_total_mass_is_rejected(self):
        with self.assertRaises(ValueError):
            diffusion_entropy(*self._inputs(self.cases["CME-R001-N03"]))

    def test_nonpositive_edge_weight_is_rejected(self):
        with self.assertRaises(ValueError):
            diffusion_entropy(*self._inputs(self.cases["CME-R001-N04"]))


if __name__ == "__main__":
    unittest.main()
