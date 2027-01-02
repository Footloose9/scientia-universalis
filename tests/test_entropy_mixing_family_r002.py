import json
import unittest
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations


ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/entropy_mixing_family_r002.json"
PARENT_PATH = ROOT / "docs/data/entropy_mixing_falsifiers.json"


def count_vectors(total, length=4):
    if length == 1:
        yield (total,)
        return
    for value in range(total + 1):
        for suffix in count_vectors(total - value, length - 1):
            yield (value, *suffix)


class EntropyMixingFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with FAMILY_PATH.open(encoding="utf-8") as handle:
            cls.family = json.load(handle)
        with PARENT_PATH.open(encoding="utf-8") as handle:
            cls.parent = json.load(handle)

        from examples.variational_certificates import compare_entropy
        cls.compare_entropy = staticmethod(compare_entropy)

    def test_manifest(self):
        self.assertEqual(self.family["family_id"], "scientia.entropy-mixing.r002")
        self.assertEqual(self.family["source_connection"], "entropy-mixing")
        self.assertEqual(self.family["parameterization"]["accepted_fixture_count"], 761)
        self.assertEqual(
            [row["fixture_count"] for row in self.family["parameterization"]["accepted_families"]],
            [209, 552],
        )
        self.assertEqual(len(self.family["boundary_controls"]), 5)

    def test_all_bounded_permutations_are_entropy_equal(self):
        count = 0
        for total in range(1, 7):
            for state in count_vectors(total):
                permuted = state[1:] + state[:1]
                self.assertEqual(self.compare_entropy(state, permuted), 0)
                count += 1
        self.assertEqual(count, 209)

    def test_all_admissible_pair_equalizations_increase_entropy(self):
        count = 0
        for total in range(1, 7):
            for state in count_vectors(total):
                for i, j in combinations(range(4), 2):
                    left, right = state[i], state[j]
                    if abs(left - right) < 2:
                        continue
                    pair_total = left + right
                    low, high = divmod(pair_total, 2)
                    if left < right:
                        low_value, high_value = low, low + high
                    else:
                        low_value, high_value = low + high, low
                    mixed = list(state)
                    mixed[i], mixed[j] = low_value, high_value
                    self.assertEqual(sum(mixed), total)
                    self.assertEqual(self.compare_entropy(state, tuple(mixed)), 1)
                    count += 1
        self.assertEqual(count, 552)

    def test_unequal_total_control_is_refused(self):
        control = self.family["boundary_controls"][0]
        case = next(
            row for row in self.parent["cases"]
            if row["claim_id"] == control["parent_case_id"]
        )
        with self.assertRaises(ValueError):
            self.compare_entropy(case["inputs"]["before"], case["inputs"]["after"])
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_invalid_count_domain_control_is_refused(self):
        control = self.family["boundary_controls"][1]
        case = next(
            row for row in self.parent["cases"]
            if row["claim_id"] == control["parent_case_id"]
        )
        from examples.variational_certificates import entropy_product
        with self.assertRaises(ValueError):
            entropy_product(case["inputs"]["negative_counts"])
        with self.assertRaises(ValueError):
            entropy_product(case["inputs"]["noninteger_counts"])
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_nonpositive_total_control_is_refused(self):
        control = self.family["boundary_controls"][4]
        case = next(
            row for row in self.parent["cases"]
            if row["claim_id"] == control["parent_case_id"]
        )
        from examples.variational_certificates import entropy_product
        with self.assertRaises(ValueError):
            entropy_product(case["inputs"]["empty_counts"])
        with self.assertRaises(ValueError):
            entropy_product(case["inputs"]["zero_counts"])
        self.assertEqual(control["expected_classification"], "outside_premises")
        self.assertEqual(control["expected_promotion"], "refused")

    def test_odd_average_and_reversibility_controls_are_refused(self):
        odd_control = self.family["boundary_controls"][2]
        odd_case = next(
            row for row in self.parent["cases"]
            if row["claim_id"] == odd_control["parent_case_id"]
        )
        average = Q(sum(odd_case["inputs"]["pair"]), 2)
        self.assertNotEqual(average.denominator, 1)
        self.assertEqual(odd_control["expected_classification"], "outside_premises")
        self.assertEqual(odd_control["expected_promotion"], "refused")

        reverse_control = self.family["boundary_controls"][3]
        reverse_case = next(
            row for row in self.parent["cases"]
            if row["claim_id"] == reverse_control["parent_case_id"]
        )
        preimages = {tuple(value) for value in reverse_case["inputs"]["preimages"]}
        self.assertGreater(len(preimages), 1)
        self.assertFalse(reverse_case["expected"]["mixing_is_reversible"])
        self.assertEqual(reverse_control["expected_classification"], "outside_premises")
        self.assertEqual(reverse_control["expected_promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
