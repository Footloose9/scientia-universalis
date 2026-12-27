import json
import unittest
from pathlib import Path

from examples.graph_inference import classify_partial_graph, enumerate_graph_completions


class FederatedStructuralR003Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        challenge_path = (
            Path(__file__).resolve().parents[1]
            / "challenges"
            / "federated-structural-r003.json"
        )
        cls.challenge = json.loads(challenge_path.read_text(encoding="utf-8"))

    def test_false_discovery_control_preserves_both_completions(self):
        semantics = self.challenge["semantics"]
        result = classify_partial_graph(
            semantics["node_count"],
            required_edges=[tuple(edge) for edge in semantics["required_edges"]],
            forbidden_edges=[tuple(edge) for edge in semantics["forbidden_edges"]],
        )
        self.assertEqual(result["status"], semantics["expected_status"])
        self.assertEqual(result["candidate_count"], semantics["expected_candidate_count"])
        self.assertEqual(
            result["candidates"],
            (
                ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)),
                ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)),
            ),
        )
        self.assertNotEqual(result["candidates"][0], result["candidates"][1])

    def test_negative_controls_reject_contradiction_and_bound_exhaustion(self):
        semantics = self.challenge["semantics"]
        required = [tuple(edge) for edge in semantics["required_edges"]]
        unknown = (2, 3)
        with self.assertRaises(ValueError):
            enumerate_graph_completions(
                semantics["node_count"],
                required_edges=required + [unknown],
                forbidden_edges=[unknown],
            )
        with self.assertRaises(ValueError):
            enumerate_graph_completions(
                semantics["node_count"],
                required_edges=required,
                max_candidates=1,
            )

    def test_edge_relabeling_does_not_change_result(self):
        semantics = self.challenge["semantics"]
        normal = classify_partial_graph(
            semantics["node_count"],
            required_edges=[tuple(edge) for edge in semantics["required_edges"]],
        )
        relabeled = classify_partial_graph(
            semantics["node_count"],
            required_edges=[
                (1, 0) if tuple(edge) == (0, 1) else tuple(edge)
                for edge in semantics["required_edges"]
            ],
        )
        self.assertEqual(relabeled, normal)


if __name__ == "__main__":
    unittest.main()
