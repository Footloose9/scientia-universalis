import unittest

from examples.graph_profiles import (
    automorphism_count,
    canonical_code,
    graph_profile,
    isomorphic_simple_graph,
    normalize_simple_graph,
)


class GraphProfileTests(unittest.TestCase):
    def test_normalization_and_validation(self):
        self.assertEqual(
            normalize_simple_graph(3, [(2, 0), (1, 2)]),
            ((0, 2), (1, 2)),
        )
        with self.assertRaises(ValueError):
            normalize_simple_graph(3, [(0, 0)])
        with self.assertRaises(ValueError):
            normalize_simple_graph(3, [(0, 1), (1, 0)])
        with self.assertRaises(ValueError):
            normalize_simple_graph(3, [(0, 3)])

    def test_profile_records_exact_screening_invariants(self):
        profile = graph_profile(4, [(0, 1), (1, 2), (2, 3)])
        self.assertEqual(profile["degree_sequence"], (2, 2, 1, 1))
        self.assertEqual(profile["component_sizes"], (4,))
        self.assertEqual(profile["cycle_rank"], 0)
        self.assertTrue(profile["bipartite"])
        self.assertEqual(profile["triangle_count"], 0)

        disconnected = graph_profile(
            6,
            [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)],
        )
        self.assertEqual(disconnected["component_sizes"], (3, 3))
        self.assertEqual(disconnected["cycle_rank"], 2)
        self.assertFalse(disconnected["bipartite"])
        self.assertEqual(disconnected["triangle_count"], 2)

    def test_relabeling_is_exactly_canonicalized(self):
        cycle = [(0, 1), (1, 2), (2, 3), (3, 0)]
        relabeled = [(2, 0), (0, 3), (3, 1), (1, 2)]
        self.assertEqual(canonical_code(4, cycle), canonical_code(4, relabeled))
        self.assertTrue(isomorphic_simple_graph(4, cycle, 4, relabeled))

    def test_nonisomorphic_graphs_are_rejected(self):
        path = [(0, 1), (1, 2), (2, 3)]
        cycle = [(0, 1), (1, 2), (2, 3), (3, 0)]
        self.assertFalse(isomorphic_simple_graph(4, path, 4, cycle))

    def test_bounded_automorphism_count_measures_symmetry(self):
        path = [(0, 1), (1, 2), (2, 3)]
        cycle = [(0, 1), (1, 2), (2, 3), (3, 0)]
        self.assertEqual(automorphism_count(4, path), 2)
        self.assertEqual(automorphism_count(4, cycle), 8)
        self.assertEqual(automorphism_count(4, []), 24)
        with self.assertRaises(ValueError):
            automorphism_count(4, [(0, 1)], max_nodes=3)


    def test_equal_screening_profiles_do_not_prove_isomorphism(self):
        first = [
            (0, 2),
            (0, 4),
            (0, 5),
            (1, 2),
            (1, 3),
        ]
        second = [
            (0, 1),
            (0, 2),
            (0, 5),
            (1, 4),
            (2, 3),
        ]

        self.assertEqual(graph_profile(6, first), graph_profile(6, second))
        self.assertNotEqual(canonical_code(6, first), canonical_code(6, second))
        self.assertFalse(isomorphic_simple_graph(6, first, 6, second))

    def test_canonical_code_preserves_zero_and_one_node_graphs(self):
        self.assertNotEqual(canonical_code(0, []), canonical_code(1, []))
        self.assertTrue(isomorphic_simple_graph(0, [], 0, []))
        self.assertTrue(isomorphic_simple_graph(1, [], 1, []))
        self.assertFalse(isomorphic_simple_graph(0, [], 1, []))

    def test_bounded_operation_rejects_large_graphs(self):
        with self.assertRaises(ValueError):
            canonical_code(4, [(0, 1)], max_nodes=3)


if __name__ == "__main__":
    unittest.main()
