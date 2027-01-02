import json
import unittest
from fractions import Fraction
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.resistive_network import solve_series


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/linear_resistive_falsifiers.json"


def internal_injection_control(left, right, r1, r2, injection):
    left, right, r1, r2, injection = map(
        Fraction, (left, right, r1, r2, injection)
    )
    middle = (left / r1 + right / r2 - injection) / (1 / r1 + 1 / r2)
    left_flow = (left - middle) / r1
    right_flow = (middle - right) / r2
    return left_flow, right_flow


def nonlinear_flow(left, right, r1, r2, coefficient):
    left, right, r1, r2, coefficient = map(
        Fraction, (left, right, r1, r2, coefficient)
    )
    difference = left - right
    return difference / (r1 + r2 + coefficient * abs(difference))


class LinearResistiveFalsificationLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {
            case["claim_id"]: case for case in cls.ledger["cases"]
        }

    def test_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="linear-resistive-network"),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_positive_fixture_replays_exactly(self):
        case = self.cases["LRN-R001-P01"]
        flow, middle = solve_series(
            case["inputs"]["left"],
            case["inputs"]["right"],
            case["inputs"]["r1"],
            case["inputs"]["r2"],
        )
        self.assertEqual(flow, Fraction(case["expected"]["flow"]))
        self.assertEqual(middle, Fraction(case["expected"]["middle"]))

    def test_nonpositive_resistance_is_rejected(self):
        case = self.cases["LRN-R001-N01"]
        with self.assertRaisesRegex(ValueError, "positive"):
            solve_series(
                case["inputs"]["left"],
                case["inputs"]["right"],
                case["inputs"]["r1"],
                case["inputs"]["r2"],
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_negative_resistance_is_rejected(self):
        case = self.cases["LRN-R001-N05"]
        with self.assertRaisesRegex(ValueError, "positive"):
            solve_series(
                case["inputs"]["left"],
                case["inputs"]["right"],
                case["inputs"]["r1"],
                case["inputs"]["r2"],
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_internal_injection_breaks_equal_flow(self):
        case = self.cases["LRN-R001-N02"]
        left_flow, right_flow = internal_injection_control(
            case["inputs"]["left"],
            case["inputs"]["right"],
            case["inputs"]["r1"],
            case["inputs"]["r2"],
            case["inputs"]["injection"],
        )
        self.assertEqual(left_flow, Fraction(case["expected"]["left_flow"]))
        self.assertEqual(right_flow, Fraction(case["expected"]["right_flow"]))
        self.assertNotEqual(left_flow, right_flow)
        self.assertFalse(case["expected"]["flows_equal"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_nonlinear_control_breaks_superposition(self):
        case = self.cases["LRN-R001-N03"]
        base_flow = nonlinear_flow(
            case["inputs"]["left"],
            case["inputs"]["right"],
            case["inputs"]["r1"],
            case["inputs"]["r2"],
            case["inputs"]["nonlinear_coefficient"],
        )
        scale = Fraction(case["inputs"]["scale"])
        scaled_flow = nonlinear_flow(
            scale * Fraction(case["inputs"]["left"]),
            scale * Fraction(case["inputs"]["right"]),
            case["inputs"]["r1"],
            case["inputs"]["r2"],
            case["inputs"]["nonlinear_coefficient"],
        )
        self.assertEqual(base_flow, Fraction(case["expected"]["base_flow"]))
        self.assertEqual(scaled_flow, Fraction(case["expected"]["scaled_flow"]))
        self.assertEqual(
            scale * base_flow,
            Fraction(case["expected"]["scaled_base_flow"]),
        )
        self.assertNotEqual(scaled_flow, scale * base_flow)
        self.assertFalse(case["expected"]["superposition_preserved"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_unfixed_boundary_is_nonunique(self):
        case = self.cases["LRN-R001-N04"]
        solutions = {
            solve_series(
                case["inputs"]["left"],
                right,
                case["inputs"]["r1"],
                case["inputs"]["r2"],
            )
            for right in case["inputs"]["candidate_right_values"]
        }
        self.assertEqual(len(solutions), case["expected"]["candidate_count"])
        self.assertTrue(case["expected"]["unique_solutions"])
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
