"""Executable tests for the spectral-diffusion-energy falsification ledger."""
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.composed_transfers import CYCLE, cycle_energy, spectral_cycle_step
from examples.connection_promotion import validate_ledger
from examples.graph_diffusion import step


ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "docs/data/spectral_diffusion_energy_falsifiers.json"


class SpectralDiffusionEnergyLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {case["claim_id"]: case for case in cls.ledger["cases"]}

    def test_ledger_has_one_accepted_and_four_refused_cases(self):
        self.assertEqual(
            validate_ledger(
                self.ledger,
                connection_id="spectral-diffusion-energy",
            ),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_accepted_case_matches_direct_update_and_energy_fixture(self):
        case = self.cases["SDE-R001-P01"]
        state = tuple(Q(value) for value in case["inputs"]["state"])
        h = Q(case["inputs"]["h"])

        direct = step(state, CYCLE, h)
        spectral = spectral_cycle_step(state, h)

        self.assertEqual(
            [str(value) for value in direct],
            case["expected"]["direct_state"],
        )
        self.assertEqual(
            [str(value) for value in spectral],
            case["expected"]["spectral_state"],
        )
        self.assertEqual(direct, spectral)
        self.assertEqual(str(sum(state)), case["expected"]["total_before"])
        self.assertEqual(str(sum(direct)), case["expected"]["total_after"])
        self.assertEqual(
            str(cycle_energy(state)),
            case["expected"]["energy_before"],
        )
        self.assertEqual(
            str(cycle_energy(direct)),
            case["expected"]["energy_after"],
        )
        self.assertLessEqual(cycle_energy(direct), cycle_energy(state))

    def test_inadmissible_step_is_rejected(self):
        case = self.cases["SDE-R001-N01"]
        with self.assertRaises(ValueError):
            spectral_cycle_step(
                case["inputs"]["state"],
                Q(case["inputs"]["h"]),
            )

    def test_negative_step_is_rejected(self):
        case = self.cases["SDE-R001-N05"]
        with self.assertRaises(ValueError):
            spectral_cycle_step(
                case["inputs"]["state"],
                Q(case["inputs"]["h"]),
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_changed_weights_are_not_unit_cycle_spectral_evidence(self):
        case = self.cases["SDE-R001-N02"]
        state = tuple(Q(value) for value in case["inputs"]["state"])
        weighted_edges = tuple(
            (int(row[0]), int(row[1]), Q(row[2]))
            for row in case["inputs"]["weighted_edges"]
        )
        h = Q(case["inputs"]["h"])

        direct_weighted = step(state, weighted_edges, h)
        unit_cycle_spectral = spectral_cycle_step(state, h)

        self.assertNotEqual(direct_weighted, unit_cycle_spectral)

    def test_boundary_alternating_mode_refutes_strict_decay(self):
        case = self.cases["SDE-R001-N03"]
        state = tuple(Q(value) for value in case["inputs"]["state"])
        after = spectral_cycle_step(state, Q(case["inputs"]["h"]))

        self.assertEqual(str(cycle_energy(state)), case["expected"]["energy_before"])
        self.assertEqual(str(cycle_energy(after)), case["expected"]["energy_after"])
        self.assertEqual(cycle_energy(after), cycle_energy(state))
        self.assertEqual(after, (-Q(1), Q(1), -Q(1), Q(1)))

    def test_missing_inverse_factor_breaks_total_and_agreement(self):
        case = self.cases["SDE-R001-N04"]
        state = tuple(Q(value) for value in case["inputs"]["state"])
        correct = spectral_cycle_step(state, Q(case["inputs"]["h"]))
        incorrect = tuple(4 * value for value in correct)

        self.assertEqual(
            [str(value) for value in incorrect],
            case["inputs"]["incorrect_state_without_inverse_factor"],
        )
        self.assertEqual(str(sum(incorrect)), case["expected"]["incorrect_total"])
        self.assertEqual(str(sum(state)), case["expected"]["direct_total"])
        self.assertNotEqual(incorrect, step(state, CYCLE, Q(case["inputs"]["h"])))


if __name__ == "__main__":
    unittest.main()
