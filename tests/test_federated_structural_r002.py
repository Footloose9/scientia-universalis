import json
import unittest
from pathlib import Path

from examples.graph_inference import classify_partial_graph


class FederatedStructuralR002Tests(unittest.TestCase):
    def test_unique_closure_challenge_matches_published_semantics(self):
        challenge_path = (
            Path(__file__).resolve().parents[1]
            / "challenges"
            / "federated-structural-r002.json"
        )
        challenge = json.loads(challenge_path.read_text(encoding="utf-8"))
        semantics = challenge["semantics"]
        result = classify_partial_graph(
            semantics["node_count"],
            required_edges=[tuple(edge) for edge in semantics["required_edges"]],
            forbidden_edges=[tuple(edge) for edge in semantics["forbidden_edges"]],
        )
        self.assertEqual(result["status"], semantics["expected_status"])
        self.assertEqual(result["candidate_count"], semantics["expected_candidate_count"])
        self.assertEqual(result["candidates"], (((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)),))


if __name__ == "__main__":
    unittest.main()
