import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.variational_certificates import (
    infeasibility_certificate,
    lp_certificate,
)


ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/lp_duality_family_r002.json"
PARENT_PATH = ROOT / "docs/data/lp_duality_falsifiers.json"


def diagonal_problem(dimension, coefficient, primal_level, dual_level):
    coefficient = Q(coefficient)
    primal_level = Q(primal_level)
    dual_level = Q(dual_level)
    A = [
        [coefficient if row == column else Q(0) for column in range(dimension)]
        for row in range(dimension)
    ]
    b = [coefficient * primal_level for _ in range(dimension)]
    c = [coefficient * dual_level for _ in range(dimension)]
    x = [primal_level for _ in range(dimension)]
    y = [dual_level for _ in range(dimension)]
    return A, b, c, x, y


class LpDualityFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.family = json.loads(FAMILY_PATH.read_text(encoding="utf-8"))
        cls.parent = json.loads(PARENT_PATH.read_text(encoding="utf-8"))
        cls.parent_cases = {
            case["claim_id"]: case for case in cls.parent["cases"]
        }

    def test_manifest_and_parent_binding(self):
        self.assertEqual(
            self.family["family_id"], "scientia.lp-duality.r002"
        )
        self.assertEqual(self.family["source_connection"], "lp-duality")
        self.assertEqual(
            self.parent["connection_id"], self.family["source_connection"]
        )
        self.assertEqual(
            self.family["parameterization"]["accepted_fixture_count"], 99
        )
        self.assertEqual(
            [row["fixture_count"]
             for row in self.family["accepted_families"]],
            [81, 18],
        )
        self.assertEqual(len(self.family["boundary_controls"]), 5)
        self.assertEqual(
            validate_ledger(self.parent, connection_id="lp-duality"),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_diagonal_primal_dual_grid(self):
        count = 0
        for dimension in range(1, 4):
            for coefficient in range(1, 4):
                for primal_level in range(1, 4):
                    for dual_level in range(1, 4):
                        A, b, c, x, y = diagonal_problem(
                            dimension,
                            coefficient,
                            primal_level,
                            dual_level,
                        )
                        result = lp_certificate(A, b, c, x, y)
                        self.assertTrue(result["primal_feasible"])
                        self.assertTrue(result["dual_feasible"])
                        self.assertTrue(result["certified_optimal"])
                        expected = (
                            dimension
                            * coefficient
                            * primal_level
                            * dual_level
                        )
                        self.assertEqual(result["primal_value"], Q(expected))
                        self.assertEqual(result["dual_value"], Q(expected))
                        count += 1
        self.assertEqual(count, 81)
        self.assertEqual(
            self.family["accepted_families"][0]["fixture_count"], count
        )

    def test_farkas_infeasibility_grid(self):
        count = 0
        for upper in range(0, 3):
            for lower in range(1, 4):
                if lower <= upper:
                    continue
                for scale in range(1, 4):
                    result = infeasibility_certificate(
                        [[1], [-1]],
                        [upper, -lower],
                        [scale, scale],
                    )
                    self.assertTrue(result)
                    count += 1
        self.assertEqual(count, 18)
        self.assertEqual(
            self.family["accepted_families"][1]["fixture_count"], count
        )

    def test_r001_positive_case_replays(self):
        case = self.parent_cases["LPD-R001-P01"]
        inputs = case["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["x"],
            inputs["y"],
        )
        self.assertTrue(result["certified_optimal"])
        self.assertTrue(
            infeasibility_certificate(
                inputs["infeasible_A"],
                inputs["infeasible_b"],
                inputs["infeasible_y"],
            )
        )

    def test_boundary_controls_remain_refused(self):
        controls = {
            row["control_kind"]: row
            for row in self.family["boundary_controls"]
        }
        for control in controls.values():
            self.assertEqual(
                control["expected_classification"], "outside_premises"
            )
            self.assertEqual(control["expected_promotion"], "refused")

        primal = self.parent_cases["LPD-R001-N01"]
        inputs = primal["inputs"]
        result = lp_certificate(
            inputs["A"], inputs["b"], inputs["c"], inputs["x"], inputs["y"]
        )
        self.assertFalse(result["primal_feasible"])
        self.assertFalse(result["certified_optimal"])

        dual = self.parent_cases["LPD-R001-N02"]
        inputs = dual["inputs"]
        result = lp_certificate(
            inputs["A"], inputs["b"], inputs["c"], inputs["x"], inputs["y"]
        )
        self.assertFalse(result["dual_feasible"])
        self.assertFalse(result["certified_optimal"])

        unequal = self.parent_cases["LPD-R001-N03"]
        inputs = unequal["inputs"]
        result = lp_certificate(
            inputs["A"], inputs["b"], inputs["c"], inputs["x"], inputs["y"]
        )
        self.assertTrue(result["primal_feasible"])
        self.assertTrue(result["dual_feasible"])
        self.assertNotEqual(result["primal_value"], result["dual_value"])
        self.assertFalse(result["certified_optimal"])

        mismatch = self.parent_cases["LPD-R001-N05"]
        inputs = mismatch["inputs"]
        with self.assertRaisesRegex(ValueError, "Witness dimensions"):
            lp_certificate(
                inputs["A"],
                inputs["b"],
                inputs["c"],
                inputs["x"],
                inputs["y"],
            )

        integer = self.parent_cases["LPD-R001-N04"]
        inputs = integer["inputs"]
        result = lp_certificate(
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["continuous_x"],
            inputs["continuous_y"],
        )
        self.assertTrue(result["certified_optimal"])
        integer_values = [
            Q(inputs["c"][0]) * Q(value)
            for value in inputs["integer_feasible_x"]
        ]
        self.assertNotEqual(max(integer_values), result["primal_value"])


if __name__ == "__main__":
    unittest.main()
