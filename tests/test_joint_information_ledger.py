import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.structural_invariants import parity_relations, project


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/joint_information_falsifiers.json"


def marginal_distribution(rows, subset):
    total = Q(len(rows))
    return {
        value: Q(sum(tuple(row[index] for index in subset) == projected for row in rows), total)
        for projected in project(rows, subset)
        for value in [projected]
    }


def weighted_distribution(rows, weights, subset):
    total = Q(sum(weights))
    values = project(rows, subset)
    return {
        value: Q(
            sum(weight for row, weight in zip(rows, weights)
                if tuple(row[index] for index in subset) == value),
            total,
        )
        for value in values
    }


class JointInformationLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {
            case["claim_id"]: case for case in cls.ledger["cases"]
        }

    def test_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="joint-information"),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_proper_marginals_match_but_joint_models_differ(self):
        case = self.cases["JI-R001-P01"]
        full, even = parity_relations()
        full = tuple(sorted(full))
        even = tuple(sorted(even))
        required = [tuple(subset) for subset in case["inputs"]["required_subsets"]]

        self.assertEqual(len(full), case["expected"]["full_outcomes"])
        self.assertEqual(len(even), case["expected"]["parity_outcomes"])
        for subset in required:
            self.assertEqual(
                marginal_distribution(full, subset),
                marginal_distribution(even, subset),
            )
        self.assertNotEqual(set(full), set(even))
        self.assertTrue(case["expected"]["proper_marginals_equal"])
        self.assertFalse(case["expected"]["joint_support_equal"])
        self.assertEqual(case["expected"]["promotion"], "accepted")

    def test_nonuniform_weights_are_outside_premises(self):
        case = self.cases["JI-R001-N01"]
        rows = [tuple(row) for row in case["inputs"]["support"]]
        weights = case["inputs"]["weights"]
        observed = weighted_distribution(rows, weights, tuple(case["inputs"]["checked_subset"]))
        reference = {(0,): Q(1, 2), (1,): Q(1, 2)}
        self.assertEqual(observed[(0,)], Q(2, 5))
        self.assertEqual(observed[(1,)], Q(3, 5))
        self.assertNotEqual(observed, reference)
        self.assertFalse(case["expected"]["weighted_marginal_equal"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_ternary_domain_is_rejected(self):
        case = self.cases["JI-R001-N02"]
        values = sorted({value for row in case["inputs"]["support"] for value in row})
        self.assertEqual(values, case["expected"]["outcome_values"])
        self.assertNotEqual(set(values), {0, 1})
        self.assertFalse(case["expected"]["binary_domain"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_incomplete_projection_coverage_is_refused(self):
        case = self.cases["JI-R001-N03"]
        full, even = parity_relations()
        subset = tuple(case["inputs"]["checked_subsets"][0])
        self.assertEqual(
            marginal_distribution(tuple(sorted(full)), subset),
            marginal_distribution(tuple(sorted(even)), subset),
        )
        self.assertTrue(case["expected"]["selected_marginal_equal"])
        self.assertNotEqual(
            {tuple(value) for value in case["inputs"]["checked_subsets"]},
            {tuple(value) for value in case["inputs"]["required_subsets"]},
        )
        self.assertFalse(case["expected"]["coverage_complete"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_equal_entropy_does_not_identify_joint_support(self):
        case = self.cases["JI-R001-N04"]
        even = parity_relations()[1]
        fixed_first = {(0, y, z) for y in (0, 1) for z in (0, 1)}
        self.assertEqual(len(even), case["inputs"]["outcomes_a"])
        self.assertEqual(len(fixed_first), case["inputs"]["outcomes_b"])
        self.assertEqual(case["expected"]["entropy_a_bits"], "2")
        self.assertEqual(case["expected"]["entropy_b_bits"], "2")
        self.assertEqual(case["expected"]["entropy_a_bits"], case["expected"]["entropy_b_bits"])
        self.assertNotEqual(even, fixed_first)
        self.assertTrue(case["expected"]["entropy_equal"])
        self.assertFalse(case["expected"]["joint_support_equal"])
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
