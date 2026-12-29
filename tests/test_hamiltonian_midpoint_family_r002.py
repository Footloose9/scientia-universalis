import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.variational_certificates import oscillator_midpoint


ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/hamiltonian_midpoint_family_r002.json"
PARENT_PATH = ROOT / "docs/data/hamiltonian_midpoint_falsifiers.json"


def energy(q, p):
    return (Q(q) * Q(q) + Q(p) * Q(p)) / 2


class HamiltonianMidpointFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with FAMILY_PATH.open(encoding="utf-8") as handle:
            cls.family = json.load(handle)
        with PARENT_PATH.open(encoding="utf-8") as handle:
            cls.parent = json.load(handle)

    def test_manifest(self):
        self.assertEqual(self.family["family_id"], "scientia.hamiltonian-midpoint.r002")
        self.assertEqual(self.family["source_connection"], "hamiltonian-midpoint")
        self.assertEqual(self.family["accepted_family"]["fixture_count"], 100)
        self.assertEqual(len(self.family["boundary_controls"]), 4)
        self.assertEqual(
            [row["expected_promotion"] for row in self.family["boundary_controls"]],
            ["refused"] * 4,
        )

    def test_parameterized_family_preserves_energy_and_reverses(self):
        q_values = [Q(value) for value in ("-2", "-1", "0", "1", "2")]
        p_values = [Q(value) for value in ("-2", "-1", "0", "1", "2")]
        steps = [Q(value) for value in ("1/4", "1/2", "1", "2")]
        count = 0

        for q in q_values:
            for p in p_values:
                before = energy(q, p)
                for h in steps:
                    next_q, next_p = oscillator_midpoint(q, p, h)
                    self.assertEqual(energy(next_q, next_p), before)

                    a = h / 2
                    matrix = (
                        ((1 - a * a) / (1 + a * a), (2 * a) / (1 + a * a)),
                        ((-2 * a) / (1 + a * a), (1 - a * a) / (1 + a * a)),
                    )
                    determinant = (
                        matrix[0][0] * matrix[1][1]
                        - matrix[0][1] * matrix[1][0]
                    )
                    self.assertEqual(determinant, Q(1))
                    self.assertEqual(
                        oscillator_midpoint(next_q, next_p, -h),
                        (q, p),
                    )
                    count += 1

        self.assertEqual(count, self.family["accepted_family"]["fixture_count"])

    def test_nonquadratic_control_is_refused(self):
        control = self.family["boundary_controls"][0]
        parent_case = next(
            case for case in self.parent["cases"]
            if case["claim_id"] == control["parent_case_id"]
        )
        q, p, h = map(Q, (
            parent_case["inputs"]["q"],
            parent_case["inputs"]["p"],
            parent_case["inputs"]["h"],
        ))
        next_q, next_p = oscillator_midpoint(q, p, h)
        before = q**4 / 4 + p**2 / 2
        after = next_q**4 / 4 + next_p**2 / 2
        self.assertNotEqual(before, after)
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_explicit_euler_control_is_refused(self):
        control = self.family["boundary_controls"][1]
        q, p, h = Q(1), Q(0), Q(1)
        euler_state = (q + h * p, p - h * q)
        self.assertEqual(energy(*euler_state), Q(1))
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_same_sign_reversal_control_is_refused(self):
        control = self.family["boundary_controls"][2]
        first = oscillator_midpoint(1, 0, 1)
        second = oscillator_midpoint(*first, 1)
        self.assertNotEqual(second, (Q(1), Q(0)))
        self.assertEqual(oscillator_midpoint(*first, -1), (Q(1), Q(0)))
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_area_only_control_is_refused(self):
        control = self.family["boundary_controls"][3]
        q, p = Q(1), Q(1)
        shear = ((Q(1), Q(1)), (Q(0), Q(1)))
        sheared = (
            shear[0][0] * q + shear[0][1] * p,
            shear[1][0] * q + shear[1][1] * p,
        )
        self.assertEqual(
            shear[0][0] * shear[1][1] - shear[0][1] * shear[1][0],
            Q(1),
        )
        self.assertNotEqual(energy(q, p), energy(*sheared))
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
