import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.variational_certificates import oscillator_midpoint


LEDGER_PATH = (
    Path(__file__).resolve().parents[1]
    / "docs/data/hamiltonian_midpoint_falsifiers.json"
)


def quadratic_energy(q, p):
    return (Q(q) * Q(q) + Q(p) * Q(p)) / 2


class HamiltonianMidpointLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)

    def test_ledger_has_one_acceptance_and_four_refusals(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="hamiltonian-midpoint"),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_quadratic_midpoint_preserves_energy_area_and_reverses(self):
        case = self.ledger["cases"][0]
        inputs = case["inputs"]
        q, p, h = inputs["q"], inputs["p"], inputs["h"]
        next_state = oscillator_midpoint(q, p, h)
        self.assertEqual(list(map(str, next_state)), case["expected"]["next_state"])
        self.assertEqual(quadratic_energy(*next_state), Q(1, 2))

        a = Q(h) / 2
        matrix = (
            ((1 - a * a) / (1 + a * a), (2 * a) / (1 + a * a)),
            ((-2 * a) / (1 + a * a), (1 - a * a) / (1 + a * a)),
        )
        determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        self.assertEqual(str(determinant), case["expected"]["determinant"])
        self.assertEqual(
            list(map(str, oscillator_midpoint(*next_state, -Q(h)))),
            case["expected"]["reverse_step_state"],
        )

    def test_nonquadratic_hamiltonian_is_not_promoted(self):
        case = self.ledger["cases"][1]
        inputs = case["inputs"]
        q, p, h = inputs["q"], inputs["p"], inputs["h"]
        next_q, next_p = oscillator_midpoint(q, p, h)

        def alternative_energy(x, y):
            return Q(x) ** 4 / 4 + Q(y) ** 2 / 2

        before = alternative_energy(q, p)
        after = alternative_energy(next_q, next_p)
        self.assertEqual(str(before), case["expected"]["alternative_energy_before"])
        self.assertEqual(str(after), case["expected"]["alternative_energy_after"])
        self.assertEqual(
            str(after - before),
            case["expected"]["alternative_energy_difference"],
        )
        self.assertNotEqual(before, after)

    def test_explicit_euler_is_not_midpoint(self):
        case = self.ledger["cases"][2]
        inputs = case["inputs"]
        q, p, h = map(Q, (inputs["q"], inputs["p"], inputs["h"]))
        euler_state = (q + h * p, p - h * q)
        self.assertEqual(list(map(str, euler_state)), case["expected"]["euler_state"])
        self.assertEqual(quadratic_energy(*euler_state), Q(1))
        euler_matrix = ((1, h), (-h, 1))
        determinant = (
            euler_matrix[0][0] * euler_matrix[1][1]
            - euler_matrix[0][1] * euler_matrix[1][0]
        )
        self.assertEqual(str(determinant), case["expected"]["euler_determinant"])

    def test_same_sign_step_does_not_reverse(self):
        case = self.ledger["cases"][3]
        first = oscillator_midpoint(1, 0, 1)
        second = oscillator_midpoint(*first, 1)
        self.assertEqual(list(map(str, second)), case["expected"]["same_sign_second_step_state"])
        self.assertNotEqual(second, (Q(1), Q(0)))
        self.assertEqual(oscillator_midpoint(*first, -1), (Q(1), Q(0)))

    def test_area_preservation_alone_does_not_preserve_energy(self):
        case = self.ledger["cases"][4]
        matrix = case["inputs"]["area_preserving_shear"]
        q, p = map(Q, case["inputs"]["state"])
        sheared = (
            Q(matrix[0][0]) * q + Q(matrix[0][1]) * p,
            Q(matrix[1][0]) * q + Q(matrix[1][1]) * p,
        )
        determinant = (
            Q(matrix[0][0]) * Q(matrix[1][1])
            - Q(matrix[0][1]) * Q(matrix[1][0])
        )
        self.assertEqual(str(determinant), case["expected"]["shear_determinant"])
        self.assertEqual(quadratic_energy(q, p), Q(1))
        self.assertEqual(quadratic_energy(*sheared), Q(5, 2))
        self.assertNotEqual(quadratic_energy(q, p), quadratic_energy(*sheared))


if __name__ == "__main__":
    unittest.main()
