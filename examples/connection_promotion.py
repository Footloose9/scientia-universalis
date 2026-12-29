"""Mechanical promotion gate for bounded connection falsification ledgers."""

from collections import Counter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LEDGER = ROOT / "docs/data/graph_diffusion_falsifiers.json"

CLASSIFICATION_TO_PROMOTION = {
    "in_scope": "accepted",
    "outside_premises": "refused",
}


def promotion_decision(case):
    """Derive the only permitted disposition from the premise classification."""
    classification = case.get("classification")
    try:
        return CLASSIFICATION_TO_PROMOTION[classification]
    except KeyError as exc:
        raise ValueError(
            f"Unsupported falsification classification: {classification!r}"
        ) from exc


def validate_case(case):
    """Validate one case and return its mechanically derived disposition."""
    claim_id = case.get("claim_id")
    if not isinstance(claim_id, str) or not claim_id:
        raise ValueError("Every falsification case requires a non-empty claim_id")

    classification = case.get("classification")
    decision = promotion_decision(case)
    expected = case.get("expected")
    if not isinstance(expected, dict):
        raise ValueError(f"{claim_id}: expected must be an object")

    recorded = expected.get("promotion")
    if recorded != decision:
        raise ValueError(
            f"{claim_id}: recorded promotion {recorded!r} disagrees with "
            f"classification-derived decision {decision!r}"
        )

    if classification == "outside_premises":
        violated = case.get("violated_premise")
        if not isinstance(violated, str) or not violated.strip():
            raise ValueError(
                f"{claim_id}: outside_premises cases require violated_premise"
            )

    return decision


def validate_ledger(ledger, connection_id=None):
    """Validate a bounded ledger and return accepted/refused counts."""
    if ledger.get("schema_version") != 1:
        raise ValueError("Unsupported falsification ledger schema version")
    if connection_id is not None and ledger.get("connection_id") != connection_id:
        raise ValueError("Falsification ledger is bound to the wrong connection")
    boundary = ledger.get("boundary")
    if not isinstance(boundary, str) or "outside_premises" not in boundary:
        raise ValueError("Ledger must state its outside_premises boundary")

    cases = ledger.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("Falsification ledger requires a non-empty cases list")

    identifiers = [case.get("claim_id") for case in cases]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError("Falsification claim IDs must be unique")

    decisions = Counter(validate_case(case) for case in cases)
    return {
        "accepted": decisions["accepted"],
        "refused": decisions["refused"],
        "case_count": len(cases),
    }


def load_and_validate(path=DEFAULT_LEDGER):
    path = Path(path)
    with path.open(encoding="utf-8") as handle:
        ledger = json.load(handle)
    return validate_ledger(ledger, connection_id="graph-diffusion-consensus")


if __name__ == "__main__":
    print(json.dumps(load_and_validate(), sort_keys=True))
