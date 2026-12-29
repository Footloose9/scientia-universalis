import copy
import json
import unittest
from pathlib import Path

from examples.connection_promotion import load_and_validate, validate_ledger


LEDGER = Path(__file__).resolve().parents[1] / "docs/data/graph_diffusion_falsifiers.json"


class ConnectionPromotionGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)

    def test_current_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            load_and_validate(),
            {"accepted": 1, "refused": 4, "case_count": 5},
        )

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
