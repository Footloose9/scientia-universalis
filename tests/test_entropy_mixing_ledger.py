import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.variational_certificates import compare_entropy, entropy_product


LEDGER_PATH = (
    Path(__file__).resolve().parents[1]
    / "docs/data/entropy_mixing_falsifiers.json"
)


class EntropyMixingLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)

    def test_ledger_has_one_acceptance_and_four_refusals(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="entropy-mixing"),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_permutation_is_equal_and_pair_averaging_increases_entropy(self):
        case = self.ledger["cases"][0]
        inputs = case["inputs"]
        before, after, permuted = (
            inputs["before"],
            inputs["after"],
            inputs["permuted"],
        )
        self.assertEqual(sum(before), case["expected"]["before_total"])
        self.assertEqual(sum(after), case["expected"]["after_total"])
        self.assertEqual(entropy_product(before), int(case["expected"]["before_product"]))
        self.assertEqual(entropy_product(after), int(case["expected"]["after_product"]))
        self.assertEqual(compare_entropy(before, permuted), 0)
        self.assertEqual(compare_entropy(before, after), 1)

    def test_unequal_totals_are_rejected(self):
        case = self.ledger["cases"][1]
        inputs = case["inputs"]
        with self.assertRaises(ValueError):
            compare_entropy(inputs["before"], inputs["after"])

    def test_negative_and_noninteger_counts_are_rejected(self):
        case = self.ledger["cases"][2]
        inputs = case["inputs"]
        with self.assertRaises(ValueError):
            entropy_product(inputs["negative_counts"])
        with self.assertRaises(ValueError):
            entropy_product(inputs["noninteger_counts"])

    def test_empty_and_zero_total_counts_are_rejected(self):
        case = self.ledger["cases"][5]
        inputs = case["inputs"]
        with self.assertRaises(ValueError):
            entropy_product(inputs["empty_counts"])
        with self.assertRaises(ValueError):
            entropy_product(inputs["zero_counts"])
        self.assertTrue(case["expected"]["empty_input_rejected"])
        self.assertTrue(case["expected"]["zero_input_rejected"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_odd_pair_has_no_integer_equalizing_average(self):
        case = self.ledger["cases"][3]
        pair = case["inputs"]["pair"]
        average = Q(sum(pair), 2)
        self.assertEqual(average, Q(3, 2))
        self.assertFalse(average.denominator == 1)
        self.assertFalse(case["expected"]["integer_average_exists"])

    def test_many_to_one_mixing_is_not_reversible(self):
        case = self.ledger["cases"][4]
        preimages = {tuple(value) for value in case["inputs"]["preimages"]}
        output = tuple(case["inputs"]["same_output"])
        self.assertGreater(len(preimages), 1)
        self.assertTrue(case["expected"]["multiple_preimages"])
        self.assertFalse(case["expected"]["mixing_is_reversible"])
        self.assertNotIn(output, preimages)


if __name__ == "__main__":
    unittest.main()
