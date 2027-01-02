import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.graph_diffusion import step


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/graph_relabeling_falsifiers.json"


def relabel_edges(edges, permutation):
    inverse = {old: new for new, old in enumerate(permutation)}
    return tuple(
        (inverse[left], inverse[right], weight)
        for left, right, weight in edges
    )


def inputs(case):
    values = tuple(Q(value) for value in case["inputs"]["state"])
    edges = tuple(
        (int(left), int(right), Q(weight))
        for left, right, weight in case["inputs"]["edges"]
    )
    step_size = Q(case["inputs"]["step"])
    permutation = tuple(case["inputs"]["permutation"])
    return values, edges, step_size, permutation


def strings(values):
    return [str(value) for value in values]


class GraphRelabelingLedgerTests(unittest.TestCase):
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

    def test_consistent_state_vertex_edge_permutation_is_equivariant(self):
        case = self.cases["GR-R001-P01"]
        state, edges, step_size, permutation = inputs(case)
        original = step(state, edges, step_size)
        transformed_state = tuple(state[index] for index in permutation)
        transformed_edges = relabel_edges(edges, permutation)
        relabeled = step(transformed_state, transformed_edges, step_size)

        self.assertEqual(strings(original), case["expected"]["original"])
        self.assertEqual(
            strings(relabeled),
            case["expected"]["relabeled"],
        )
        self.assertEqual(
            relabeled,
            tuple(original[index] for index in permutation),
        )
        self.assertTrue(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "accepted")

    def test_state_only_permutation_is_not_equivariant(self):
        case = self.cases["GR-R001-N01"]
        state, edges, step_size, permutation = inputs(case)
        observed = step(
            tuple(state[index] for index in permutation),
            edges,
            step_size,
        )

        self.assertEqual(strings(observed), case["expected"]["observed"])
        self.assertNotEqual(
            observed,
            tuple(step(state, edges, step_size)[index] for index in permutation),
        )
        self.assertFalse(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_changed_edge_weight_is_not_relabeling(self):
        case = self.cases["GR-R001-N02"]
        state = tuple(Q(value) for value in case["inputs"]["transformed_state"])
        edges = tuple(
            (int(left), int(right), Q(weight))
            for left, right, weight in case["inputs"]["transformed_edges"]
        )
        observed = step(state, edges, Q(case["inputs"]["step"]))

        self.assertEqual(strings(observed), case["expected"]["observed"])
        self.assertFalse(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_non_bijective_vertex_mapping_is_refused(self):
        case = self.cases["GR-R001-N03"]
        permutation = case["inputs"]["permutation"]

        self.assertNotEqual(sorted(permutation), list(range(case["inputs"]["vertex_count"])))
        self.assertFalse(case["expected"]["bijection_valid"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_edge_mapping_inconsistent_with_state_is_not_equivariant(self):
        case = self.cases["GR-R001-N04"]
        state = tuple(Q(value) for value in case["inputs"]["transformed_state"])
        edges = tuple(
            (int(left), int(right), Q(weight))
            for left, right, weight in case["inputs"]["transformed_edges"]
        )
        observed = step(state, edges, Q(case["inputs"]["step"]))
        original = step(
            tuple(Q(value) for value in case["inputs"]["state"]),
            edges,
            Q(case["inputs"]["step"]),
        )
        permutation = (2, 1, 0)

        self.assertEqual(strings(observed), case["expected"]["observed"])
        self.assertNotEqual(
            observed,
            tuple(original[index] for index in permutation),
        )
        self.assertFalse(case["expected"]["equivariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
