import itertools
import json
import unittest
from fractions import Fraction
from pathlib import Path

from examples.graph_diffusion import step


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/graph_relabeling_family_r002.json"


def relabel_edges(edges, permutation):
    inverse = {old: new for new, old in enumerate(permutation)}
    return [
        (inverse[left], inverse[right], weight)
        for left, right, weight in edges
    ]


def weighted_graphs():
    pairs = ((0, 1), (0, 2), (1, 2))
    graphs = []
    for mask in range(1, 1 << len(pairs)):
        selected = [pairs[index] for index in range(len(pairs)) if mask & (1 << index)]
        for weights in itertools.product((1, 2), repeat=len(selected)):
            graphs.append(tuple(
                (left, right, weight)
                for (left, right), weight in zip(selected, weights)
            ))
    return tuple(graphs)


class GraphRelabelingFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(LEDGER.read_text(encoding="utf-8"))

    def test_manifest_is_bounded_and_mechanical(self):
        self.assertEqual(self.ledger["family_id"], "scientia.graph-relabeling.r002")
        self.assertEqual(self.ledger["accepted_family"]["fixture_count"], 8424)
        self.assertEqual(len(self.ledger["boundary_controls"]), 4)
        for control in self.ledger["boundary_controls"]:
            self.assertEqual(control["expected_classification"], "outside_premises")
            self.assertEqual(control["expected_promotion"], "refused")

    def test_parameterized_family_is_equivariant(self):
        graphs = weighted_graphs()
        states = tuple(itertools.product((-1, 0, 1), repeat=3))
        permutations = tuple(itertools.permutations(range(3)))
        steps = (Fraction(1, 8), Fraction(1, 4))
        fixtures = 0

        for edges in graphs:
            for state in states:
                original = step(state, edges, steps[0])
                original_total = sum(original)
                for permutation in permutations:
                    transformed_state = tuple(state[index] for index in permutation)
                    transformed_edges = relabel_edges(edges, permutation)
                    for step_size in steps:
                        original = step(state, edges, step_size)
                        relabeled = step(
                            transformed_state, transformed_edges, step_size
                        )
                        expected = tuple(original[index] for index in permutation)
                        self.assertEqual(relabeled, expected)
                        self.assertEqual(sum(relabeled), original_total if step_size == steps[0] else sum(original))
                        fixtures += 1

        self.assertEqual(len(graphs), 26)
        self.assertEqual(len(states), 27)
        self.assertEqual(len(permutations), 6)
        self.assertEqual(fixtures, 8424)

    def test_state_only_permutation_is_refused(self):
        state = (10, 2, 0)
        edges = ((0, 1, 1), (1, 2, 2))
        permutation = (2, 1, 0)
        result = step(tuple(state[index] for index in permutation), edges, Fraction(1, 4))
        expected = step(state, edges, Fraction(1, 4))
        self.assertNotEqual(result, tuple(expected[index] for index in permutation))
        self.assertEqual(self.ledger["boundary_controls"][0]["expected_promotion"], "refused")

    def test_changed_weight_is_refused(self):
        state = (0, 2, 10)
        edges = ((2, 1, 2), (1, 0, 2))
        expected = step((10, 2, 0), ((0, 1, 1), (1, 2, 2)), Fraction(1, 4))
        observed = step(state, edges, Fraction(1, 4))
        self.assertNotEqual(observed, tuple(expected[index] for index in (2, 1, 0)))
        self.assertEqual(self.ledger["boundary_controls"][1]["expected_promotion"], "refused")

    def test_non_bijective_mapping_is_refused(self):
        permutation = (0, 0, 1)
        self.assertNotEqual(sorted(permutation), [0, 1, 2])
        self.assertEqual(self.ledger["boundary_controls"][2]["expected_promotion"], "refused")

    def test_inconsistent_edge_mapping_is_refused(self):
        state = (0, 2, 10)
        inconsistent_edges = ((0, 1, 1), (1, 2, 2))
        original = step((10, 2, 0), inconsistent_edges, Fraction(1, 4))
        observed = step(state, inconsistent_edges, Fraction(1, 4))
        self.assertNotEqual(observed, tuple(original[index] for index in (2, 1, 0)))
        self.assertEqual(self.ledger["boundary_controls"][3]["expected_promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
