"""Executable tests for the transport-optimization-certificates ledger."""
import json
import unittest
from pathlib import Path

from examples.composed_transfers import transport_lp
from examples.connection_promotion import validate_ledger


ROOT = Path(__file__).resolve().parents[1]
LEDGER_PATH = ROOT / "docs/data/transport_optimization_certificates_falsifiers.json"


class TransportOptimizationCertificatesLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER_PATH.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {case["claim_id"]: case for case in cls.ledger["cases"]}

    @staticmethod
    def _inputs(case):
        inputs = case["inputs"]
        return (
            inputs["A"],
            inputs["b"],
            inputs["c"],
            inputs["x"],
            inputs["y"],
            inputs["scales"],
        )

    def test_ledger_has_one_accepted_and_four_refused_cases(self):
        self.assertEqual(
            validate_ledger(
                self.ledger,
                connection_id="transport-optimization-certificates",
            ),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_positive_diagonal_transport_preserves_certificate(self):
        case = self.cases["TOC-R001-P01"]
        z, original, transformed = transport_lp(*self._inputs(case))
        expected = case["expected"]

        self.assertEqual([str(value) for value in z], expected["transformed_primal"])
        self.assertEqual(str(original["primal_value"]), expected["original_optimum"])
        self.assertEqual(str(transformed["primal_value"]), expected["transformed_optimum"])
        self.assertTrue(original["certified_optimal"])
        self.assertTrue(transformed["certified_optimal"])

    def test_negative_scale_is_rejected(self):
        with self.assertRaises(ValueError):
            transport_lp(*self._inputs(self.cases["TOC-R001-N01"]))

    def test_singular_scale_is_rejected(self):
        with self.assertRaises(ValueError):
            transport_lp(*self._inputs(self.cases["TOC-R001-N02"]))

    def test_scale_dimension_mismatch_is_rejected(self):
        with self.assertRaises(ValueError):
            transport_lp(*self._inputs(self.cases["TOC-R001-N03"]))

    def test_invalid_original_witness_is_not_certified(self):
        case = self.cases["TOC-R001-N04"]
        _, original, transformed = transport_lp(*self._inputs(case))
        expected = case["expected"]

        self.assertFalse(original["primal_feasible"])
        self.assertFalse(transformed["primal_feasible"])
        self.assertFalse(original["certified_optimal"])
        self.assertFalse(transformed["certified_optimal"])
        self.assertEqual(original["primal_feasible"], expected["original_primal_feasible"])
        self.assertEqual(transformed["primal_feasible"], expected["transformed_primal_feasible"])

if __name__ == "__main__":
    unittest.main()
