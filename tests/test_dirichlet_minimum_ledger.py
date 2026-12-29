import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.variational_certificates import dirichlet_energy, minimum_series


LEDGER_PATH = (
    Path(__file__).resolve().parents[1]
    / "docs/data/dirichlet_minimum_falsifiers.json"
)


class DirichletMinimumLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)

    def test_ledger_has_one_acceptance_and_four_refusals(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="dirichlet-minimum"),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_positive_fixed_boundary_case_has_exact_strict_minimum(self):
        case = self.ledger["cases"][0]
        inputs = case["inputs"]
        left, right = Q(inputs["left"]), Q(inputs["right"])
        r1, r2 = Q(inputs["r1"]), Q(inputs["r2"])

        middle, minimum = minimum_series(left, right, r1, r2)
        self.assertEqual(str(middle), case["expected"]["middle"])
        self.assertEqual(str(minimum), case["expected"]["minimum_energy"])
        self.assertEqual((middle - left) / r1 + (middle - right) / r2, 0)

        coefficient = Q(1, 2) * (Q(1, r1) + Q(1, r2))
        self.assertEqual(str(coefficient), "5/12")
        for raw_delta in inputs["perturbations"]:
            delta = Q(raw_delta)
            self.assertEqual(
                dirichlet_energy(left, middle + delta, right, r1, r2)
                - minimum,
                coefficient * delta * delta,
            )

    def test_nonpositive_resistance_is_rejected(self):
        case = self.ledger["cases"][1]
        inputs = case["inputs"]
        with self.assertRaises(ValueError):
            minimum_series(
                inputs["left"],
                inputs["right"],
                inputs["r1"],
                inputs["r2"],
            )

    def test_variable_endpoints_remove_unique_fixed_boundary_problem(self):
        case = self.ledger["cases"][2]
        r1, r2 = Q(case["inputs"]["r1"]), Q(case["inputs"]["r2"])
        energies = []
        for raw_left, raw_middle, raw_right in case["inputs"]["endpoint_candidates"]:
            energies.append(
                dirichlet_energy(
                    raw_left,
                    raw_middle,
                    raw_right,
                    r1,
                    r2,
                )
            )
        self.assertEqual(energies[:2], [Q(0), Q(0)])
        self.assertNotEqual(energies[2], Q(0))

    def test_nonconvex_stationary_point_is_not_a_minimum(self):
        case = self.ledger["cases"][3]
        inputs = case["inputs"]
        left, right = Q(inputs["left"]), Q(inputs["right"])
        r1, r2 = Q(inputs["r1"]), Q(inputs["r2"])
        coefficient = Q(1, 2) * (Q(1, r1) + Q(1, r2))
        middle = (left / r1 + right / r2) / (Q(1, r1) + Q(1, r2))

        self.assertEqual(str(middle), case["expected"]["stationary_middle"])
        self.assertEqual(coefficient, Q(-1, 12))
        def nonconvex_energy(value):
            return (
                (left - value) ** 2 / r1
                + (value - right) ** 2 / r2
            ) / 2

        difference = nonconvex_energy(middle + 1) - nonconvex_energy(middle)
        self.assertEqual(difference, Q(-1, 12))
        self.assertLess(difference, 0)

    def test_functional_factor_is_not_physical_power_identity(self):
        case = self.ledger["cases"][4]
        inputs = case["inputs"]
        functional = dirichlet_energy(
            inputs["left"],
            inputs["middle"],
            inputs["right"],
            inputs["r1"],
            inputs["r2"],
        )
        unhalved = (
            (Q(inputs["left"]) - Q(inputs["middle"])) ** 2 / Q(inputs["r1"])
            + (Q(inputs["middle"]) - Q(inputs["right"])) ** 2 / Q(inputs["r2"])
        )
        self.assertEqual(str(functional), case["expected"]["dirichlet_functional"])
        self.assertEqual(str(unhalved), case["expected"]["unhalved_edge_sum"])
        self.assertEqual(unhalved, 2 * functional)


if __name__ == "__main__":
    unittest.main()
