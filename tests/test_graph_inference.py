import unittest

from examples.graph_inference import (
    classify_partial_graph,
    enumerate_graph_completions,
)


class GraphInferenceTests(unittest.TestCase):
    def test_fully_constrained_graph_is_unique(self):
        result = classify_partial_graph(
            3,
            required_edges=[(0, 1), (0, 2)],
            forbidden_edges=[(1, 2)],
        )
        self.assertEqual(result["status"], "unique")
        self.assertEqual(result["candidate_count"], 1)
        self.assertEqual(result["candidates"], (((0, 1), (0, 2)),))

    def test_partial_observation_preserves_ambiguity(self):
        result = classify_partial_graph(3, required_edges=[(0, 1)])
        self.assertEqual(result["status"], "ambiguous")
        self.assertEqual(result["candidate_count"], 4)
        self.assertEqual(result["candidates"][0], ((0, 1),))

    def test_all_edges_forbidden_yields_empty_graph(self):
        self.assertEqual(
            enumerate_graph_completions(
                3,
                forbidden_edges=[(0, 1), (0, 2), (1, 2)],
            ),
            ((),),
        )

    def test_required_and_forbidden_overlap_is_rejected(self):
        with self.assertRaises(ValueError):
            enumerate_graph_completions(
                3,
                required_edges=[(0, 1)],
                forbidden_edges=[(1, 0)],
            )

    def test_candidate_bound_is_explicit(self):
        with self.assertRaises(ValueError):
            enumerate_graph_completions(4, max_candidates=8)

    def test_node_bound_is_explicit(self):
        with self.assertRaises(ValueError):
            enumerate_graph_completions(7, max_nodes=6, max_candidates=1)

    def test_results_are_deterministic_and_sorted(self):
        first = enumerate_graph_completions(
            3,
            required_edges=[(2, 0)],
            forbidden_edges=[(1, 2)],
        )
        second = enumerate_graph_completions(
            3,
            required_edges=[(0, 2)],
            forbidden_edges=[(2, 1)],
        )
        self.assertEqual(first, second)
        self.assertEqual(first, tuple(sorted(first)))


if __name__ == "__main__":
    unittest.main()