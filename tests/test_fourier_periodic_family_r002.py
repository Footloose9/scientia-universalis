import json
import itertools
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.structural_invariants import (
    add,
    circular_convolution4,
    fourier4,
    mul,
    norm2,
)


ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/fourier_periodic_family_r002.json"
PARENT_PATH = ROOT / "docs/data/fourier_periodic_falsifiers.json"


def pairs(values):
    return tuple((Q(real), Q(imaginary)) for real, imaginary in values)


def linear_convolution_prefix(a, b):
    full = [(Q(0), Q(0)) for _ in range(7)]
    for left, first in enumerate(a):
        for right, second in enumerate(b):
            index = left + right
            full[index] = add(full[index], mul(first, second))
    return tuple(full[:4])


class FourierPeriodicFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with FAMILY_PATH.open(encoding="utf-8") as handle:
            cls.family = json.load(handle)
        with PARENT_PATH.open(encoding="utf-8") as handle:
            cls.parent = json.load(handle)
        cls.parent_cases = {
            case["claim_id"]: case for case in cls.parent["cases"]
        }

    def test_manifest_and_parent_binding(self):
        self.assertEqual(
            self.family["family_id"], "scientia.fourier-periodic.r002"
        )
        self.assertEqual(
            self.family["source_connection"], "fourier-periodic-systems"
        )
        self.assertEqual(
            self.family["parameterization"]["accepted_fixture_count"], 881
        )
        accepted = self.family["parameterization"]["accepted_families"]
        self.assertEqual(
            [row["fixture_count"] for row in accepted], [625, 256]
        )
        self.assertEqual(len(self.family["boundary_controls"]), 4)
        self.assertEqual(
            self.parent["connection_id"], self.family["source_connection"]
        )
        self.assertEqual(
            validate_ledger(
                self.parent, connection_id="fourier-periodic-systems"
            ),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_integer_signals_recover_and_preserve_parseval_scaling(self):
        values = range(-2, 3)
        count = 0
        for signal in itertools.product(values, repeat=4):
            state = pairs((value, 0) for value in signal)
            transform = fourier4(state)
            self.assertEqual(fourier4(transform, inverse=True), state)
            self.assertEqual(norm2(transform), 4 * norm2(state))
            count += 1
        self.assertEqual(count, 625)
        self.assertEqual(
            self.family["parameterization"]["accepted_families"][0][
                "fixture_count"
            ],
            count,
        )

    def test_binary_signal_pairs_diagonalize_circular_convolution(self):
        signals = [
            pairs((value, 0) for value in signal)
            for signal in itertools.product((0, 1), repeat=4)
        ]
        count = 0
        for first in signals:
            for second in signals:
                transformed_convolution = fourier4(
                    circular_convolution4(first, second)
                )
                frequency_product = tuple(
                    mul(left, right)
                    for left, right in zip(fourier4(first), fourier4(second))
                )
                self.assertEqual(transformed_convolution, frequency_product)
                count += 1
        self.assertEqual(count, 256)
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

        case = self.parent_cases["FPS-R001-N01"]
        first = pairs(case["inputs"]["signal_a"])
        second = pairs(case["inputs"]["signal_b"])
        self.assertNotEqual(
            fourier4(linear_convolution_prefix(first, second)),
            tuple(
                mul(left, right)
                for left, right in zip(fourier4(first), fourier4(second))
            ),
        )

        case = self.parent_cases["FPS-R001-N02"]
        state = pairs(case["inputs"]["signal"])
        transform = fourier4(state)
        self.assertNotEqual(
            tuple((value[0] * 4, value[1] * 4) for value in fourier4(
                transform, inverse=True
            )),
            state,
        )

        case = self.parent_cases["FPS-R001-N03"]
        first = tuple(
            int(case["inputs"]["candidate_a"][index])
            for index in map(int, case["inputs"]["sampling_indices"])
        )
        second = tuple(
            int(case["inputs"]["candidate_b"][index])
            for index in map(int, case["inputs"]["sampling_indices"])
        )
        self.assertEqual(first, second)
        self.assertNotEqual(
            fourier4(
                pairs((value, 0) for value in case["inputs"]["candidate_a"])
            ),
            fourier4(
                pairs((value, 0) for value in case["inputs"]["candidate_b"])
            ),
        )

        case = self.parent_cases["FPS-R001-N04"]
        with self.assertRaisesRegex(ValueError, "Exactly four"):
            fourier4(pairs(case["inputs"]["signal"]))


if __name__ == "__main__":
    unittest.main()
