import json
import unittest
from pathlib import Path

from examples.graph_inference import classify_partial_graph, enumerate_graph_completions
from examples.graph_profiles import canonical_code, graph_profile, isomorphic_simple_graph

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/graph_falsifiers.json"


class GraphFalsificationLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(LEDGER.read_text(encoding="utf-8"))

    def case(self, claim_id):
        return next(case for case in self.ledger["cases"] if case["claim_id"] == claim_id)

    def test_profile_collision_replays_without_promoting_identity(self):
        case = self.case("GF-R001-C01-profile-collision")
        inputs = case["inputs"]
        first = inputs["graph_a"]
        second = inputs["graph_b"]

        self.assertEqual(graph_profile(6, first), graph_profile(6, second))
        self.assertNotEqual(canonical_code(6, first), canonical_code(6, second))
        self.assertFalse(isomorphic_simple_graph(6, first, 6, second))
        self.assertTrue(case["expected"]["profile_equal"])
        self.assertFalse(case["expected"]["isomorphic"])

    def test_partial_observation_preserves_all_candidates(self):
        case = self.case("GF-R001-C02-partial-ambiguity")
        result = classify_partial_graph(
            case["inputs"]["node_count"],
            required_edges=case["inputs"]["required_edges"],
            forbidden_edges=case["inputs"]["forbidden_edges"],
        )
        self.assertEqual(result["status"], case["expected"]["status"])
        self.assertEqual(result["candidate_count"], case["expected"]["candidate_count"])

    def test_contradiction_is_refused(self):
        case = self.case("GF-R001-C03-contradictory-observation")
        with self.assertRaisesRegex(ValueError, "both required and forbidden"):
            enumerate_graph_completions(
                case["inputs"]["node_count"],
                required_edges=case["inputs"]["required_edges"],
                forbidden_edges=case["inputs"]["forbidden_edges"],
            )

    def test_completion_bound_is_refused(self):
        case = self.case("GF-R001-C04-completion-bound")
        with self.assertRaisesRegex(ValueError, "exceeds max_candidates"):
            enumerate_graph_completions(
                case["inputs"]["node_count"],
                required_edges=case["inputs"]["required_edges"],
                forbidden_edges=case["inputs"]["forbidden_edges"],
                max_candidates=case["inputs"]["max_candidates"],
            )


if __name__ == "__main__":
    unittest.main()
