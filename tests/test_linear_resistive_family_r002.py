import itertools
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.resistive_network import solve_series

ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/linear_resistive_family_r002.json"
PARENT_PATH = ROOT / "docs/data/linear_resistive_falsifiers.json"


def internal_injection_control(left, right, r1, r2, injection):
    left, right, r1, r2, injection = map(
        Q, (left, right, r1, r2, injection)
    )
    middle = (left / r1 + right / r2 - injection) / (1 / r1 + 1 / r2)
    return (left - middle) / r1, (middle - right) / r2


def nonlinear_flow(left, right, r1, r2, coefficient):
    left, right, r1, r2, coefficient = map(
        Q, (left, right, r1, r2, coefficient)
    )
    difference = left - right
    return difference / (r1 + r2 + coefficient * abs(difference))


class LinearResistiveFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.family = json.loads(FAMILY_PATH.read_text(encoding="utf-8"))
        cls.parent = json.loads(PARENT_PATH.read_text(encoding="utf-8"))
        cls.parent_cases = {
            case["claim_id"]: case for case in cls.parent["cases"]
        }

    def test_manifest_and_parent_binding(self):
        self.assertEqual(
            self.family["family_id"], "scientia.linear-resistive-network.r002"
        )
        self.assertEqual(
            self.family["source_connection"], "linear-resistive-network"
        )
        self.assertEqual(
            self.parent["connection_id"], self.family["source_connection"]
        )
        self.assertEqual(
            self.family["parameterization"]["accepted_fixture_count"], 6125
        )
        self.assertEqual(
            [row["fixture_count"]
             for row in self.family["parameterization"]["accepted_families"]],
            [1225, 4900],
        )
        self.assertEqual(len(self.family["boundary_controls"]), 4)
        self.assertEqual(
            validate_ledger(
                self.parent, connection_id="linear-resistive-network"
            ),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_balance_and_interpolation_grid(self):
        values = [Q(value) for value in range(-3, 4)]
        resistances = [Q("1/3"), Q("1/2"), Q(1), Q(2), Q(3)]
        count = 0
        for left, right, r1, r2 in itertools.product(
            values, values, resistances, resistances
        ):
            flow, middle = solve_series(left, right, r1, r2)
            self.assertEqual((left - middle) / r1, flow)
            self.assertEqual((middle - right) / r2, flow)
            self.assertLessEqual(min(left, right), middle)
            self.assertLessEqual(middle, max(left, right))
            count += 1
        self.assertEqual(count, 1225)
        self.assertEqual(
            self.family["parameterization"]["accepted_families"][0][
                "fixture_count"
            ],
            count,
        )

    def test_linear_superposition_grid(self):
        values = [Q(value) for value in range(-3, 4)]
        resistances = [Q("1/3"), Q("1/2"), Q(1), Q(2), Q(3)]
        scales = [Q(-2), Q(-1), Q(1), Q(2)]
        count = 0
        for left, right, r1, r2 in itertools.product(
            values, values, resistances, resistances
        ):
            flow, middle = solve_series(left, right, r1, r2)
            for scale in scales:
                scaled_flow, scaled_middle = solve_series(
                    scale * left, scale * right, r1, r2
                )
                self.assertEqual(scaled_flow, scale * flow)
                self.assertEqual(scaled_middle, scale * middle)
                count += 1
        self.assertEqual(count, 4900)
        self.assertEqual(
            self.family["parameterization"]["accepted_families"][1][
                "fixture_count"
            ],
            count,
        )

    def test_boundary_controls_remain_refused(self):
        controls = {
            row["control_kind"]: row for row in self.family["boundary_controls"]
        }
        for control in controls.values():
            self.assertEqual(control["expected_classification"], "outside_premises")
            self.assertEqual(control["expected_promotion"], "refused")

        nonpositive = self.parent_cases["LRN-R001-N01"]
        with self.assertRaises(ValueError):
            solve_series(
                nonpositive["inputs"]["left"],
                nonpositive["inputs"]["right"],
                nonpositive["inputs"]["r1"],
                nonpositive["inputs"]["r2"],
            )

        negative = self.parent_cases["LRN-R001-N05"]
        with self.assertRaises(ValueError):
            solve_series(
                negative["inputs"]["left"],
                negative["inputs"]["right"],
                negative["inputs"]["r1"],
                negative["inputs"]["r2"],
            )

        injection = self.parent_cases["LRN-R001-N02"]
        left_flow, right_flow = internal_injection_control(
            injection["inputs"]["left"],
            injection["inputs"]["right"],
            injection["inputs"]["r1"],
            injection["inputs"]["r2"],
            injection["inputs"]["injection"],
        )
        self.assertNotEqual(left_flow, right_flow)

        nonlinear = self.parent_cases["LRN-R001-N03"]
        base_flow = nonlinear_flow(
            nonlinear["inputs"]["left"],
            nonlinear["inputs"]["right"],
            nonlinear["inputs"]["r1"],
            nonlinear["inputs"]["r2"],
            nonlinear["inputs"]["nonlinear_coefficient"],
        )
        scale = Q(nonlinear["inputs"]["scale"])
        scaled_flow = nonlinear_flow(
            scale * Q(nonlinear["inputs"]["left"]),
            scale * Q(nonlinear["inputs"]["right"]),
            nonlinear["inputs"]["r1"],
            nonlinear["inputs"]["r2"],
            nonlinear["inputs"]["nonlinear_coefficient"],
        )
        self.assertNotEqual(scaled_flow, scale * base_flow)

        unfixed = self.parent_cases["LRN-R001-N04"]
        solutions = {
            solve_series(
                unfixed["inputs"]["left"],
                right,
                unfixed["inputs"]["r1"],
                unfixed["inputs"]["r2"],
            )
            for right in unfixed["inputs"]["candidate_right_values"]
        }
        self.assertEqual(len(solutions), 3)


if __name__ == "__main__":
    unittest.main()
