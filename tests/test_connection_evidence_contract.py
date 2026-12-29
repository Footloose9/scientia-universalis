import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONNECTIONS = ROOT / "docs/data/connections.json"


def repository_file(relative_path):
    """Resolve an evidence path only when it stays inside the repository."""
    if not isinstance(relative_path, str) or not relative_path:
        raise AssertionError("Evidence paths must be non-empty strings")
    candidate = (ROOT / relative_path).resolve()
    try:
        candidate.relative_to(ROOT.resolve())
    except ValueError as exc:
        raise AssertionError("Evidence paths must remain inside the repository") from exc
    return candidate


class ConnectionEvidenceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = json.loads(CONNECTIONS.read_text(encoding="utf-8"))
        cls.records = cls.document["connections"]

    def test_document_and_record_schema(self):
        self.assertEqual(self.document["schema_version"], 1)
        self.assertIsInstance(self.records, list)
        self.assertTrue(self.records)

        identifiers = []
        for record in self.records:
            identifiers.append(record["id"])
            for key in (
                "id",
                "title",
                "status",
                "source_model",
                "target_model",
                "statement",
                "mapping",
                "premises",
                "invariants",
                "non_transfer",
                "evidence",
            ):
                self.assertIn(key, record, record.get("id"))

            self.assertTrue(record["id"])
            self.assertTrue(record["title"])
            self.assertEqual(record["status"], "finite_computation_example")
            self.assertTrue(record["source_model"])
            self.assertTrue(record["target_model"])
            self.assertTrue(record["statement"])
            self.assertIsInstance(record["mapping"], dict)
            self.assertTrue(record["mapping"])
            for field in ("premises", "invariants", "non_transfer"):
                self.assertIsInstance(record[field], list, record["id"])
                self.assertTrue(record[field], record["id"])
                self.assertTrue(all(isinstance(item, str) and item for item in record[field]))

            evidence = record["evidence"]
            self.assertIsInstance(evidence, dict, record["id"])
            for key in ("kind", "script", "test", "inputs", "expected", "scope"):
                self.assertIn(key, evidence, record["id"])
            for field in ("kind", "scope"):
                self.assertIsInstance(evidence[field], str, record["id"])
                self.assertTrue(evidence[field], record["id"])
            for field in ("inputs", "expected"):
                self.assertIsInstance(evidence[field], dict, record["id"])
                self.assertTrue(evidence[field], record["id"])

            for field in ("script", "test", "derivation", "falsification_ledger"):
                if field in evidence:
                    path = repository_file(evidence[field])
                    self.assertTrue(path.is_file(), record["id"])

        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_evidence_paths_cannot_escape_repository(self):
        for path in ("/tmp/outside.py", "../outside.py", "docs/../../outside.py"):
            with self.assertRaises(AssertionError):
                repository_file(path)

    def test_declared_dependencies_are_known_connections(self):
        identifiers = {record["id"] for record in self.records}
        for record in self.records:
            for dependency in record.get("depends_on", []):
                self.assertIn(dependency, identifiers, record["id"])


if __name__ == "__main__":
    unittest.main()
