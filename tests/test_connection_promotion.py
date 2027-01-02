import copy
import json
import unittest
from pathlib import Path

from examples.connection_promotion import (
    load_and_validate,
    load_and_validate_catalogue,
    validate_connection_catalogue,
    validate_ledger,
)


LEDGER = Path(__file__).resolve().parents[1] / "docs/data/graph_diffusion_falsifiers.json"


class ConnectionPromotionGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)

    def test_current_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            load_and_validate(),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_catalogue_scans_every_linked_ledger(self):
        result = load_and_validate_catalogue()
        self.assertEqual(result["linked_ledgers"], 14)
        self.assertEqual(
            result["summaries"]["graph-diffusion-consensus"],
            {"accepted": 1, "refused": 5, "case_count": 6},
        )
        self.assertEqual(
            result["summaries"]["linear-resistive-network"],
            {"accepted": 1, "refused": 5, "case_count": 6},
        )
        self.assertEqual(
            result["summaries"]["graph-relabeling"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["fourier-periodic-systems"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["bilinear-coordinate-invariance"],
            {"accepted": 1, "refused": 5, "case_count": 6},
        )
        self.assertEqual(
            result["summaries"]["joint-information"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["dirichlet-minimum"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["hamiltonian-midpoint"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["lp-duality"],
            {"accepted": 1, "refused": 5, "case_count": 6},
        )
        self.assertEqual(
            result["summaries"]["entropy-mixing"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["spectral-diffusion-energy"],
            {"accepted": 1, "refused": 5, "case_count": 6},
        )
        self.assertEqual(
            result["summaries"]["conserved-mass-entropy"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["coordinate-hamiltonian"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )
        self.assertEqual(
            result["summaries"]["transport-optimization-certificates"],
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

    def test_catalogue_binds_ledger_to_record_id(self):
        document = {
            "schema_version": 1,
            "connections": [
                {
                    "id": "different-connection",
                    "evidence": {
                        "falsification_ledger": "docs/data/graph_diffusion_falsifiers.json"
                    },
                }
            ],
        }

        with self.assertRaisesRegex(ValueError, "wrong connection"):
            validate_connection_catalogue(document)

    def test_outside_premise_case_cannot_claim_acceptance(self):
        ledger = copy.deepcopy(self.ledger)
        case = ledger["cases"][1]
        case["expected"]["promotion"] = "accepted"

        with self.assertRaisesRegex(ValueError, "disagrees"):
            validate_ledger(ledger, connection_id="graph-diffusion-consensus")

    def test_in_scope_case_cannot_claim_refusal(self):
        ledger = copy.deepcopy(self.ledger)
        case = ledger["cases"][0]
        case["expected"]["promotion"] = "refused"

        with self.assertRaisesRegex(ValueError, "disagrees"):
            validate_ledger(ledger, connection_id="graph-diffusion-consensus")

    def test_outside_premise_case_requires_named_boundary(self):
        ledger = copy.deepcopy(self.ledger)
        case = ledger["cases"][1]
        del case["violated_premise"]

        with self.assertRaisesRegex(ValueError, "violated_premise"):
            validate_ledger(ledger, connection_id="graph-diffusion-consensus")

    def test_ledger_connection_binding_is_enforced(self):
        with self.assertRaisesRegex(ValueError, "wrong connection"):
            validate_ledger(self.ledger, connection_id="different-connection")


if __name__ == "__main__":
    unittest.main()
