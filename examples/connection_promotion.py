"""Mechanical promotion gate for bounded connection falsification ledgers."""

from collections import Counter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONNECTIONS = ROOT / "docs/data/connections.json"
DEFAULT_LEDGER = ROOT / "docs/data/graph_diffusion_falsifiers.json"

CLASSIFICATION_TO_PROMOTION = {
    "in_scope": "accepted",
    "outside_premises": "refused",
}


def repository_path(relative_path):
    """Resolve a repository-relative path without allowing path escape."""
    if not isinstance(relative_path, str) or not relative_path:
        raise ValueError("Repository paths must be non-empty strings")
    candidate = (ROOT / relative_path).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise ValueError("Repository paths must remain inside the repository") from exc
    return candidate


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


def validate_connection_catalogue(document):
    """Validate every connection record that declares a falsification ledger."""
    if document.get("schema_version") != 1:
        raise ValueError("Unsupported connection catalogue schema version")
    connections = document.get("connections")
    if not isinstance(connections, list):
        raise ValueError("Connection catalogue requires a connections list")

    summaries = {}
    for record in connections:
        connection_id = record.get("id")
        evidence = record.get("evidence")
        if not isinstance(connection_id, str) or not connection_id:
            raise ValueError("Every connection record requires a non-empty id")
        if not isinstance(evidence, dict):
            raise ValueError(f"{connection_id}: evidence must be an object")

        ledger_ref = evidence.get("falsification_ledger")
        if ledger_ref is None:
            continue

        ledger_path = repository_path(ledger_ref)
        if not ledger_path.is_file():
            raise ValueError(f"{connection_id}: falsification ledger does not exist")
        with ledger_path.open(encoding="utf-8") as handle:
            ledger = json.load(handle)
        summaries[connection_id] = validate_ledger(
            ledger, connection_id=connection_id
        )

    return {
        "linked_ledgers": len(summaries),
        "summaries": summaries,
    }


def load_and_validate_catalogue(path=DEFAULT_CONNECTIONS):
    path = Path(path)
    with path.open(encoding="utf-8") as handle:
        document = json.load(handle)
    return validate_connection_catalogue(document)


if __name__ == "__main__":
    print(json.dumps(load_and_validate_catalogue(), sort_keys=True))
