import json
import unittest
from fractions import Fraction
from pathlib import Path

from examples.graph_diffusion import step


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/graph_diffusion_falsifiers.json"


def directed_control(values, edges, dt):
    values = [Fraction(value) for value in values]
    rates = [Fraction(0) for _ in values]
    for source, target, weight in edges:
        rates[source] += Fraction(weight) * (values[target] - values[source])
    return tuple(value + Fraction(dt) * rate for value, rate in zip(values, rates))


def source_control(values, edges, source_injection, dt):
    baseline = list(step(values, edges, dt))
    return tuple(value + Fraction(dt) * Fraction(injection)
                 for value, injection in zip(baseline, source_injection))


def unequal_capacity_control(values, edges, capacities, dt):
    values = [Fraction(value) for value in values]
    rates = [Fraction(0) for _ in values]
    for left, right, weight in edges:
        weight = Fraction(weight)
        rates[left] += weight * (values[right] - values[left]) / Fraction(capacities[left])
        rates[right] += weight * (values[left] - values[right]) / Fraction(capacities[right])
    return tuple(value + Fraction(dt) * rate for value, rate in zip(values, rates))


class GraphDiffusionFalsificationLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
        cls.cases = {case["claim_id"]: case for case in cls.ledger["cases"]}

    def test_ledger_is_bound_to_connection_and_has_unique_ids(self):
        self.assertEqual(self.ledger["schema_version"], 1)
        self.assertEqual(self.ledger["connection_id"], "graph-diffusion-consensus")
        self.assertEqual(len(self.cases), len(self.ledger["cases"]))
        for case in self.ledger["cases"]:
            self.assertIn(case["classification"], {"in_scope", "outside_premises"})
            self.assertIn(case["expected"]["promotion"], {"accepted", "refused"})

    def test_positive_fixture_preserves_declared_invariants(self):
        case = self.cases["GDC-R001-P01"]
        result = step(case["inputs"]["values"], case["inputs"]["edges"], case["inputs"]["dt"])
        expected = tuple(Fraction(value) for value in case["expected"]["state"])
        self.assertEqual(result, expected)
        self.assertEqual(sum(result), Fraction(case["expected"]["sum"]))
        initial = tuple(Fraction(value) for value in case["inputs"]["values"])
        self.assertGreaterEqual(min(result), min(initial))
        self.assertLessEqual(max(result), max(initial))
        self.assertLessEqual(sum(value * value for value in result),
                             sum(value * value for value in initial))

    def test_directed_control_is_not_promoted(self):
        case = self.cases["GDC-R001-N01"]
        result = directed_control(case["inputs"]["values"],
                                  case["inputs"]["directed_edges"],
                                  case["inputs"]["dt"])
        self.assertNotEqual(sum(result), sum(Fraction(value) for value in case["inputs"]["values"]))
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_source_control_is_not_promoted(self):
        case = self.cases["GDC-R001-N02"]
        result = source_control(case["inputs"]["values"], case["inputs"]["edges"],
                                case["inputs"]["source_injection"], case["inputs"]["dt"])
        self.assertNotEqual(sum(result), sum(Fraction(value) for value in case["inputs"]["values"]))
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_negative_step_is_rejected(self):
        case = self.cases["GDC-R001-N05"]
        with self.assertRaisesRegex(ValueError, "nonnegative step"):
            step(
                case["inputs"]["values"],
                case["inputs"]["edges"],
                case["inputs"]["dt"],
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_excessive_step_is_rejected(self):
        case = self.cases["GDC-R001-N03"]
        with self.assertRaisesRegex(ValueError, "convex-combination bound"):
            step(case["inputs"]["values"], case["inputs"]["edges"], case["inputs"]["dt"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_unequal_capacity_control_is_not_promoted(self):
        case = self.cases["GDC-R001-N04"]
        result = unequal_capacity_control(case["inputs"]["values"], case["inputs"]["edges"],
                                          case["inputs"]["capacities"], case["inputs"]["dt"])
        self.assertNotEqual(sum(result), sum(Fraction(value) for value in case["inputs"]["values"]))
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
