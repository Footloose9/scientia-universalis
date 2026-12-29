import json
import unittest
from fractions import Fraction
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.graph_diffusion import step


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/graph_relabeling_falsifiers.json"


def relabel_edges(edges, permutation):
    inverse = {old: new for new, old in enumerate(permutation)}
    return [
        (inverse[left], inverse[right], weight)
        for left, right, weight in edges
    ]


class GraphRelabelingFalsificationLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {
            case["claim_id"]: case for case in cls.ledger["cases"]
        }

    def test_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            validate_ledger(self.ledger, connection_id="graph-relabeling"),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_consistent_permutation_is_equivariant(self):
        case = self.cases["GR-R001-P01"]
        state = case["inputs"]["state"]
        edges = case["inputs"]["edges"]
        permutation = case["inputs"]["permutation"]
        step_size = case["inputs"]["step"]

        original = step(state, edges, step_size)
        relabeled = step(
            [state[index] for index in permutation],
            relabel_edges(edges, permutation),
            step_size,
        )
        expected_original = tuple(
            Fraction(value) for value in case["expected"]["original"]
        )
        expected_relabeled = tuple(
            Fraction(value) for value in case["expected"]["relabeled"]
        )
        self.assertEqual(original, expected_original)
        self.assertEqual(relabeled, expected_relabeled)
        self.assertEqual(
            relabeled,
            tuple(original[index] for index in permutation),
        )
        self.assertTrue(case["expected"]["equivariant"])

    def test_state_only_permutation_is_not_equivariant(self):
        case = self.cases["GR-R001-N01"]
        result = step(
            [case["inputs"]["state"][index]
             for index in case["inputs"]["permutation"]],
            case["inputs"]["edges"],
            case["inputs"]["step"],
        )
        expected = tuple(Fraction(value) for value in case["expected"]["observed"])
        self.assertEqual(result, expected)
        self.assertFalse(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_changed_weight_is_not_relabeling(self):
        case = self.cases["GR-R001-N02"]
        result = step(
            case["inputs"]["transformed_state"],
            case["inputs"]["transformed_edges"],
            case["inputs"]["step"],
        )
        expected = tuple(Fraction(value) for value in case["expected"]["observed"])
        self.assertEqual(result, expected)
        self.assertFalse(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_non_bijective_mapping_is_refused(self):
        case = self.cases["GR-R001-N03"]
        permutation = case["inputs"]["permutation"]
        self.assertNotEqual(
            sorted(permutation),
            list(range(case["inputs"]["vertex_count"])),
        )
        self.assertFalse(case["expected"]["bijection_valid"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_inconsistent_edge_mapping_is_not_equivariant(self):
        case = self.cases["GR-R001-N04"]
        result = step(
            case["inputs"]["transformed_state"],
            case["inputs"]["transformed_edges"],
            case["inputs"]["step"],
        )
        expected = tuple(Fraction(value) for value in case["expected"]["observed"])
        self.assertEqual(result, expected)
        self.assertFalse(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
