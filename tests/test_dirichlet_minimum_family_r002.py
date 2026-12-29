import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.variational_certificates import dirichlet_energy, minimum_series


ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/dirichlet_minimum_family_r002.json"
PARENT_PATH = ROOT / "docs/data/dirichlet_minimum_falsifiers.json"


class DirichletMinimumFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with FAMILY_PATH.open(encoding="utf-8") as handle:
            cls.family = json.load(handle)
        with PARENT_PATH.open(encoding="utf-8") as handle:
            cls.parent = json.load(handle)

    def test_manifest(self):
        self.assertEqual(self.family["family_id"], "scientia.dirichlet-minimum.r002")
        self.assertEqual(self.family["source_connection"], "dirichlet-minimum")
        self.assertEqual(self.family["accepted_family"]["fixture_count"], 400)
        self.assertEqual(len(self.family["boundary_controls"]), 4)
        self.assertEqual(
            [row["expected_promotion"] for row in self.family["boundary_controls"]],
            ["refused"] * 4,
        )

    def test_parameterized_family_has_strict_exact_minima(self):
        values = [Q(value) for value in ("-2", "-1", "0", "1", "2")]
        resistances = [Q(value) for value in ("1/2", "1", "2", "3")]
        count = 0

        for left in values:
            for right in values:
                for r1 in resistances:
                    for r2 in resistances:
                        middle, minimum = minimum_series(left, right, r1, r2)
                        self.assertEqual(
                            (middle - left) / r1 + (middle - right) / r2,
                            Q(0),
                        )
                        coefficient = Q(1, 2) * (Q(1, r1) + Q(1, r2))
                        self.assertGreater(coefficient, Q(0))
                        for delta in (Q(-1), Q(0), Q(1)):
                            self.assertEqual(
                                dirichlet_energy(
                                    left, middle + delta, right, r1, r2
                                ) - minimum,
                                coefficient * delta * delta,
                            )
                        count += 1

        self.assertEqual(count, self.family["accepted_family"]["fixture_count"])

    def test_nonpositive_resistance_control_is_refused(self):
        control = self.family["boundary_controls"][0]
        case = next(
            row for row in self.parent["cases"]
            if row["claim_id"] == control["parent_case_id"]
        )
        with self.assertRaises(ValueError):
            minimum_series(
                case["inputs"]["left"],
                case["inputs"]["right"],
                case["inputs"]["r1"],
                case["inputs"]["r2"],
            )
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_variable_endpoint_control_is_refused(self):
        control = self.family["boundary_controls"][1]
        r1, r2 = Q(2), Q(3)
        energies = [
            dirichlet_energy(left, middle, right, r1, r2)
            for left, middle, right in (
                (Q(0), Q(0), Q(0)),
                (Q(1), Q(1), Q(1)),
                (Q(10), Q(6), Q(0)),
            )
        ]
        self.assertEqual(energies[:2], [Q(0), Q(0)])
        self.assertNotEqual(energies[2], Q(0))
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_nonconvex_control_is_refused(self):
        control = self.family["boundary_controls"][2]
        left, right, r1, r2 = Q(10), Q(0), Q(-2), Q(3)
        middle = (left / r1 + right / r2) / (Q(1, r1) + Q(1, r2))
        coefficient = Q(1, 2) * (Q(1, r1) + Q(1, r2))

        def functional(value):
            return ((left - value) ** 2 / r1 + (value - right) ** 2 / r2) / 2

        self.assertEqual(middle, Q(30))
        self.assertEqual(coefficient, Q(-1, 12))
        self.assertLess(functional(middle + 1) - functional(middle), Q(0))
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_factor_conflation_control_is_refused(self):
        control = self.family["boundary_controls"][3]
        functional = dirichlet_energy(10, 6, 0, 2, 3)
        unhalved = (Q(10 - 6) ** 2 / 2) + (Q(6) ** 2 / 3)
        self.assertEqual(functional, Q(10))
        self.assertEqual(unhalved, Q(20))
        self.assertEqual(unhalved, 2 * functional)
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
