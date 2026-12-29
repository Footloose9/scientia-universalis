import itertools
import json
import unittest
from pathlib import Path

from examples.graph_inference import classify_partial_graph, enumerate_graph_completions
from examples.graph_profiles import canonical_code, graph_profile

ROOT = Path(__file__).resolve().parents[1]
FAMILY_PATH = ROOT / "docs/data/graph_profile_inference_family_r002.json"
PARENT_PATH = ROOT / "docs/data/graph_falsifiers.json"

ALL_EDGES_4 = tuple(
    (i, j) for i in range(4) for j in range(i + 1, 4)
)
ALL_EDGES_3 = tuple(
    (i, j) for i in range(3) for j in range(i + 1, 3)
)


def relabel(edges, permutation):
    return tuple(
        sorted(
            (
                min(permutation[i], permutation[j]),
                max(permutation[i], permutation[j]),
            )
            for i, j in edges
        )
    )


class GraphProfileInferenceFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.family = json.loads(FAMILY_PATH.read_text(encoding="utf-8"))
        cls.parent = json.loads(PARENT_PATH.read_text(encoding="utf-8"))
        cls.parent_cases = {
            case["claim_id"]: case for case in cls.parent["cases"]
        }

    def test_manifest_and_parent_binding(self):
        self.assertEqual(
            self.family["family_id"], "scientia.graph-profile-inference.r002"
        )
        self.assertEqual(
            self.family["source_connection"], "graph-profile-inference"
        )
        self.assertEqual(
            self.parent["ledger_id"], "scientia-graph-falsifiers-r001"
        )
        self.assertEqual(
            self.family["parameterization"]["accepted_fixture_count"], 91
        )
        self.assertEqual(len(self.family["boundary_controls"]), 4)

    def test_all_four_node_graphs_preserve_profile_and_canonical_code(self):
        permutation = (2, 0, 3, 1)
        count = 0
        for mask in range(1 << len(ALL_EDGES_4)):
            edges = tuple(
                edge
                for index, edge in enumerate(ALL_EDGES_4)
                if mask & (1 << index)
            )
            relabeled = relabel(edges, permutation)
            self.assertEqual(graph_profile(4, edges), graph_profile(4, relabeled))
            self.assertEqual(
                canonical_code(4, edges), canonical_code(4, relabeled)
            )
            count += 1
        self.assertEqual(count, 64)
        self.assertEqual(
            self.family["parameterization"]["accepted_families"][0][
                "fixture_count"
            ],
            count,
        )

    def test_all_three_node_partial_observations_preserve_completions(self):
        count = 0
        for assignments in itertools.product(
            ("required", "forbidden", "unknown"), repeat=len(ALL_EDGES_3)
        ):
            required = [
                edge for edge, state in zip(ALL_EDGES_3, assignments)
                if state == "required"
            ]
            forbidden = [
                edge for edge, state in zip(ALL_EDGES_3, assignments)
                if state == "forbidden"
            ]
            unknown_count = assignments.count("unknown")
            result = classify_partial_graph(
                3, required_edges=required, forbidden_edges=forbidden
            )
            self.assertEqual(result["candidate_count"], 2 ** unknown_count)
            self.assertEqual(
                result["status"],
                "unique" if unknown_count == 0 else "ambiguous",
            )
            for candidate in result["candidates"]:
                self.assertTrue(set(required).issubset(candidate))
                self.assertTrue(set(forbidden).isdisjoint(candidate))
            count += 1
        self.assertEqual(count, 27)
        self.assertEqual(
            self.family["parameterization"]["accepted_families"][1][
                "fixture_count"
            ],
            count,
        )

    def test_boundary_controls_remain_refused(self):
        controls = {
            row["control_kind"]: row for row in self.family["boundary_controls"]
        }
        for control in controls.values():
            self.assertEqual(control["expected_classification"], "outside_premises")
            self.assertEqual(control["expected_promotion"], "refused")

        case = self.parent_cases["GF-R001-C01-profile-collision"]
        self.assertNotEqual(
            case["expected"]["profile_equal"],
            case["expected"]["isomorphic"],
        )

        case = self.parent_cases["GF-R001-C02-partial-ambiguity"]
        result = classify_partial_graph(
            case["inputs"]["node_count"],
            required_edges=case["inputs"]["required_edges"],
            forbidden_edges=case["inputs"]["forbidden_edges"],
        )
        self.assertEqual(result["status"], case["expected"]["status"])
        self.assertEqual(result["candidate_count"], case["expected"]["candidate_count"])

        case = self.parent_cases["GF-R001-C03-contradictory-observation"]
        with self.assertRaisesRegex(ValueError, "both required and forbidden"):
            enumerate_graph_completions(
                case["inputs"]["node_count"],
                required_edges=case["inputs"]["required_edges"],
                forbidden_edges=case["inputs"]["forbidden_edges"],
            )

        case = self.parent_cases["GF-R001-C04-completion-bound"]
        with self.assertRaisesRegex(ValueError, "exceeds max_candidates"):
            enumerate_graph_completions(
                case["inputs"]["node_count"],
                required_edges=case["inputs"]["required_edges"],
                forbidden_edges=case["inputs"]["forbidden_edges"],
                max_candidates=case["inputs"]["max_candidates"],
            )


if __name__ == "__main__":
    unittest.main()
