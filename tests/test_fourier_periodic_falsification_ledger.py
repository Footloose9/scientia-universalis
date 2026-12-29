import json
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
LEDGER = ROOT / "docs/data/fourier_periodic_falsifiers.json"


def pairs(values):
    return tuple((Q(real), Q(imaginary)) for real, imaginary in values)


def linear_convolution_prefix(a, b):
    full = [(Q(0), Q(0)) for _ in range(7)]
    for left, first in enumerate(a):
        for right, second in enumerate(b):
            index = left + right
            full[index] = add(full[index], mul(first, second))
    return tuple(full[:4])


class FourierPeriodicFalsificationLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {
            case["claim_id"]: case for case in cls.ledger["cases"]
        }

    def test_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            validate_ledger(
                self.ledger, connection_id="fourier-periodic-systems"
            ),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_positive_periodic_dft_replays_exactly(self):
        case = self.cases["FPS-R001-P01"]
        signal = pairs(case["inputs"]["signal"])
        transform = fourier4(signal)
        expected = pairs(case["expected"]["transform"])
        self.assertEqual(transform, expected)
        self.assertEqual(norm2(signal), Q(case["expected"]["input_squared_norm"]))
        self.assertEqual(norm2(transform), Q(case["expected"]["output_squared_norm"]))
        self.assertEqual(fourier4(transform, inverse=True), signal)
        self.assertTrue(case["expected"]["inverse_exact"])

    def test_linear_convolution_is_not_circular_convolution(self):
        case = self.cases["FPS-R001-N01"]
        first = pairs(case["inputs"]["signal_a"])
        second = pairs(case["inputs"]["signal_b"])
        linear_prefix = linear_convolution_prefix(first, second)
        circular = circular_convolution4(first, second)
        expected_linear = pairs(case["expected"]["linear_prefix"])
        expected_circular = pairs(case["expected"]["circular_wrap_result"])
        self.assertEqual(linear_prefix, expected_linear)
        self.assertEqual(circular, expected_circular)

        linear_frequency = fourier4(linear_prefix)
        pointwise_product = tuple(
            mul(left, right)
            for left, right in zip(fourier4(first), fourier4(second))
        )
        self.assertNotEqual(linear_frequency, pointwise_product)
        self.assertFalse(case["expected"]["frequency_product_identity"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_missing_inverse_normalization_is_not_exact(self):
        case = self.cases["FPS-R001-N02"]
        signal = pairs(case["inputs"]["signal"])
        transform = fourier4(signal)
        correct_inverse = fourier4(transform, inverse=True)
        unscaled_inverse = tuple(
            (value[0] * 4, value[1] * 4) for value in correct_inverse
        )
        expected = pairs(case["expected"]["unscaled_inverse"])
        self.assertEqual(unscaled_inverse, expected)
        self.assertNotEqual(unscaled_inverse, signal)
        self.assertFalse(case["expected"]["round_trip_exact"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_noninvertible_sampling_has_multiple_preimages(self):
        case = self.cases["FPS-R001-N03"]
        first = tuple(
            int(case["inputs"]["candidate_a"][index])
            for index in map(int, case["inputs"]["sampling_indices"])
        )
        second = tuple(
            int(case["inputs"]["candidate_b"][index])
            for index in map(int, case["inputs"]["sampling_indices"])
        )
        self.assertEqual(first, second)
        self.assertEqual(list(first), [int(value) for value in case["expected"]["observed_samples"]])
        self.assertEqual(case["expected"]["candidate_count"], 2)
        self.assertTrue(case["expected"]["same_observation"])
        self.assertNotEqual(
            fourier4(pairs((value, 0) for value in case["inputs"]["candidate_a"])),
            fourier4(pairs((value, 0) for value in case["inputs"]["candidate_b"])),
        )
        self.assertFalse(case["expected"]["unique_recovery"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_wrong_sample_cardinality_is_rejected(self):
        case = self.cases["FPS-R001-N04"]
        with self.assertRaisesRegex(ValueError, "Exactly four"):
            fourier4(pairs(case["inputs"]["signal"]))
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
