import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.variational_certificates import (
    infeasibility_certificate,
    lp_certificate,
)


LEDGER_PATH = (
    Path(__file__).resolve().parents[1]
    / "docs/data/lp_duality_falsifiers.json"
)


class LpDualityLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)

    def test_ledger_has_one_acceptance_and_four_refusals(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="lp-duality"),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_matching_witnesses_certify_optimality_and_infeasibility(self):
        case = self.ledger["cases"][0]
        inputs = case["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["x"],
            inputs["y"],
        )
        self.assertTrue(result["primal_feasible"])
        self.assertTrue(result["dual_feasible"])
        self.assertTrue(result["certified_optimal"])
        self.assertEqual(str(result["primal_value"]), case["expected"]["primal_value"])
        self.assertEqual(str(result["dual_value"]), case["expected"]["dual_value"])
        self.assertTrue(
            infeasibility_certificate(
                inputs["infeasible_A"],
                inputs["infeasible_b"],
                inputs["infeasible_y"],
            )
        )

    def test_infeasible_primal_witness_is_refused(self):
        case = self.ledger["cases"][1]
        inputs = case["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["x"],
            inputs["y"],
        )
        self.assertFalse(result["primal_feasible"])
        self.assertTrue(result["dual_feasible"])
        self.assertFalse(result["certified_optimal"])

    def test_infeasible_dual_witness_is_refused(self):
        case = self.ledger["cases"][2]
        inputs = case["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["x"],
            inputs["y"],
        )
        self.assertTrue(result["primal_feasible"])
        self.assertFalse(result["dual_feasible"])
        self.assertFalse(result["certified_optimal"])

    def test_unequal_objective_values_are_not_a_certificate(self):
        case = self.ledger["cases"][3]
        inputs = case["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["x"],
            inputs["y"],
        )
        self.assertTrue(result["primal_feasible"])
        self.assertTrue(result["dual_feasible"])
        self.assertEqual(str(result["primal_value"]), case["expected"]["primal_value"])
        self.assertEqual(str(result["dual_value"]), case["expected"]["dual_value"])
        self.assertFalse(result["certified_optimal"])

    def test_witness_dimension_mismatch_is_rejected(self):
        case = self.ledger["cases"][5]
        inputs = case["inputs"]
        with self.assertRaisesRegex(ValueError, "Witness dimensions"):
            lp_certificate(
                inputs["A"],
                inputs["b"],
                inputs["c"],
                inputs["x"],
                inputs["y"],
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_rational_certificate_does_not_certify_integer_optimum(self):
        case = self.ledger["cases"][4]
        inputs = case["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["continuous_x"],
            inputs["continuous_y"],
        )
        self.assertTrue(result["certified_optimal"])
        self.assertEqual(str(result["primal_value"]), case["expected"]["continuous_optimum"])
        integer_feasible = [Q(value) for value in inputs["integer_feasible_x"]]
        integer_values = [Q(inputs["c"][0]) * value for value in integer_feasible]
        self.assertEqual(str(max(integer_values)), case["expected"]["integer_optimum"])
        self.assertNotEqual(max(integer_values), result["primal_value"])


if __name__ == "__main__":
    unittest.main()
