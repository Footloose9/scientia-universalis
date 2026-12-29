import itertools
import json
import unittest
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

from examples.structural_invariants import parity_relations, project

ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/joint_information_family_r002.json"
PARENT_PATH = ROOT / "docs/data/joint_information_falsifiers.json"


def parity_support(dimension, offset):
    return tuple(
        row
        for row in itertools.product((0, 1), repeat=dimension)
        if sum(row) % 2 == offset
    )


def marginal_distribution(rows, subset):
    counts = Counter(tuple(row[index] for index in subset) for row in rows)
    total = len(rows)
    return {
        key: Q(value, total)
        for key, value in sorted(counts.items())
    }


class JointInformationFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.family = json.loads(FAMILY_PATH.read_text(encoding="utf-8"))
        cls.parent = json.loads(PARENT_PATH.read_text(encoding="utf-8"))
        cls.parent_cases = {
            case["claim_id"]: case for case in cls.parent["cases"]
        }

    def test_manifest_and_parent_binding(self):
        self.assertEqual(
            self.family["family_id"], "scientia.joint-information.r002"
        )
        self.assertEqual(
            self.family["source_connection"], "joint-information"
        )
        self.assertEqual(
            self.parent["connection_id"], self.family["source_connection"]
        )
        self.assertEqual(
            self.family["parameterization"]["accepted_fixture_count"], 12
        )
        self.assertEqual(
            self.family["accepted_family"]["fixture_count"], 12
        )
        self.assertEqual(len(self.family["boundary_controls"]), 4)

    def test_all_proper_marginals_agree_across_dimensions_and_offsets(self):
        count = 0
        for dimension in range(3, 9):
            full = tuple(itertools.product((0, 1), repeat=dimension))
            for offset in (0, 1):
                constrained = parity_support(dimension, offset)
                self.assertNotEqual(set(full), set(constrained))
                for size in range(1, dimension):
                    for subset in itertools.combinations(range(dimension), size):
                        self.assertEqual(
                            marginal_distribution(full, subset),
                            marginal_distribution(constrained, subset),
                        )
                self.assertEqual(
                    Q(len(full)).numerator.bit_length() - 1,
                    dimension,
                )
                self.assertEqual(
                    Q(len(constrained)).numerator.bit_length() - 1,
                    dimension - 1,
                )
                count += 1
        self.assertEqual(count, 12)
        self.assertEqual(
            self.family["accepted_family"]["fixture_count"], count
        )

    def test_r001_positive_case_replays(self):
        case = self.parent_cases["JI-R001-P01"]
        full, even = parity_relations()
        self.assertEqual(
            (len(full), len(even)),
            (case["expected"]["full_outcomes"], case["expected"]["parity_outcomes"]),
        )
        for subset in case["inputs"]["required_subsets"]:
            subset = tuple(subset)
            self.assertEqual(project(full, subset), project(even, subset))
            self.assertEqual(
                marginal_distribution(full, subset),
                marginal_distribution(even, subset),
            )
        self.assertNotEqual(project(full, (0, 1, 2)), project(even, (0, 1, 2)))

    def test_boundary_controls_remain_refused(self):
        controls = {
            row["control_kind"]: row for row in self.family["boundary_controls"]
        }
        for control in controls.values():
            self.assertEqual(control["expected_classification"], "outside_premises")
            self.assertEqual(control["expected_promotion"], "refused")

        nonuniform = self.parent_cases["JI-R001-N01"]
        weights = nonuniform["inputs"]["weights"]
        self.assertNotEqual(
            Q(weights[0], sum(weights)),
            Q(1, 2),
        )

        ternary = self.parent_cases["JI-R001-N02"]
        values = {
            value for row in ternary["inputs"]["support"] for value in row
        }
        self.assertNotEqual(values, {0, 1})

        incomplete = self.parent_cases["JI-R001-N03"]
        self.assertNotEqual(
            set(map(tuple, incomplete["inputs"]["checked_subsets"])),
            set(map(tuple, incomplete["inputs"]["required_subsets"])),
        )

        entropy_only = self.parent_cases["JI-R001-N04"]
        self.assertEqual(
            entropy_only["expected"]["entropy_a_bits"],
            entropy_only["expected"]["entropy_b_bits"],
        )
        self.assertNotEqual(
            entropy_only["expected"]["entropy_equal"],
            entropy_only["expected"]["joint_support_equal"],
        )


if __name__ == "__main__":
    unittest.main()
