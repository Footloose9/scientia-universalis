import json
import unittest
from pathlib import Path

from examples.graph_inference import classify_partial_graph, enumerate_graph_completions


ROOT = Path(__file__).resolve().parents[1]
CORPUS_PATH = ROOT / "challenges/federated-structural-r003-corpus.json"


class FederatedStructuralR003CorpusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.corpus = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))

    def test_corpus_shape_and_exact_ambiguity_counts(self):
        self.assertEqual(
            self.corpus["corpus_id"],
            "scientia.graph-completion.federated-r003-corpus",
        )
        cases = self.corpus["cases"]
        self.assertEqual(len(cases), 3)
        expected_counts = [2, 4, 8]
        for case, expected_count in zip(cases, expected_counts):
            semantics = case["semantics"]
            result = classify_partial_graph(
                semantics["node_count"],
                required_edges=[
                    tuple(edge) for edge in semantics["required_edges"]
                ],
                forbidden_edges=[
                    tuple(edge) for edge in semantics["forbidden_edges"]
                ],
                max_nodes=case["limits"]["max_nodes"],
                max_candidates=case["limits"]["max_candidates"],
            )
            self.assertEqual(result["status"], "ambiguous")
            self.assertEqual(result["candidate_count"], expected_count)
            self.assertEqual(
                semantics["expected_candidate_count"], expected_count
            )
            self.assertEqual(
                semantics["expected_status"], result["status"]
            )

    def test_false_unique_and_bound_controls_fail_closed(self):
        semantics = self.corpus["cases"][1]["semantics"]
        required = [
            tuple(edge) for edge in semantics["required_edges"]
        ]
        unknown = (1, 3)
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

    def test_relabeling_preserves_the_first_case(self):
        semantics = self.corpus["cases"][0]["semantics"]
        normal = classify_partial_graph(
            semantics["node_count"],
            required_edges=[
                tuple(edge) for edge in semantics["required_edges"]
            ],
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
