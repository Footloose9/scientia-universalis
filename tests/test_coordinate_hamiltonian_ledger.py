"""Executable tests for the coordinate-Hamiltonian falsification ledger."""
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.composed_transfers import oscillator_in_basis
from examples.connection_promotion import validate_ledger
from examples.variational_certificates import oscillator_midpoint


ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "docs/data/coordinate_hamiltonian_falsifiers.json"


class CoordinateHamiltonianLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {case["claim_id"]: case for case in cls.ledger["cases"]}

    @staticmethod
    def _inputs(case):
        inputs = case["inputs"]
        return (
            tuple(Q(value) for value in inputs["u"]),
            tuple(tuple(Q(value) for value in row) for row in inputs["P"]),
            Q(inputs["h"]),
        )

    def test_ledger_has_one_accepted_and_four_refused_cases(self):
        self.assertEqual(
            validate_ledger(
                self.ledger,
                connection_id="coordinate-hamiltonian",
            ),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_consistent_coordinate_map_preserves_transformed_energy(self):
        case = self.cases["CH-R001-P01"]
        u, P, h = self._inputs(case)
        state, before, after = oscillator_in_basis(u, P, h)
        expected = case["expected"]

        self.assertEqual([str(value) for value in state], expected["next_state"])
        self.assertEqual(str(before), expected["energy_before"])
        self.assertEqual(str(after), expected["energy_after"])
        self.assertEqual(before, after)

    def test_singular_basis_is_rejected(self):
        with self.assertRaises(ValueError):
            oscillator_in_basis(*self._inputs(self.cases["CH-R001-N01"]))

    def test_dimension_mismatch_basis_is_rejected(self):
        case = self.cases["CH-R001-N05"]
        u, P, h = self._inputs(case)
        with self.assertRaises(ValueError):
            oscillator_in_basis(u, P, h)
        self.assertEqual(case["expected"]["observed"], "dimension_rejected")
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_one_sided_coordinate_update_is_not_equivalent(self):
        case = self.cases["CH-R001-N02"]
        u, P, h = self._inputs(case)
        correct, _, _ = oscillator_in_basis(u, P, h)
        one_sided = oscillator_midpoint(*u, h)

        self.assertEqual([str(value) for value in correct], case["inputs"]["correct_state"])
        self.assertEqual([str(value) for value in one_sided], case["inputs"]["one_sided_state"])
        self.assertNotEqual(correct, one_sided)

    def test_ordinary_norm_is_not_the_transformed_energy(self):
        case = self.cases["CH-R001-N03"]
        u, P, h = self._inputs(case)
        state, _, _ = oscillator_in_basis(u, P, h)
        before = sum(value * value for value in u)
        after = sum(value * value for value in state)

        self.assertEqual(str(before), case["expected"]["ordinary_norm_before"])
        self.assertEqual(str(after), case["expected"]["ordinary_norm_after"])
        self.assertNotEqual(before, after)

    def test_wrong_metric_after_shear_is_refused(self):
        case = self.cases["CH-R001-N04"]
        u, P, h = self._inputs(case)
        state, _, transformed_after = oscillator_in_basis(u, P, h)
        ordinary_after = sum(value * value for value in state)

        self.assertEqual([str(value) for value in state], case["expected"]["correct_state"])
        self.assertEqual(str(transformed_after), case["expected"]["transformed_energy"])
        self.assertEqual(str(ordinary_after), case["expected"]["ordinary_norm_after"])
        self.assertNotEqual(ordinary_after, Q(1))

if __name__ == "__main__":
    unittest.main()
