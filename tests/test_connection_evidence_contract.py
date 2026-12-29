import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONNECTIONS = ROOT / "docs/data/connections.json"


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
            for key in ("kind", "script", "test", "inputs", "expected", "scope"):
                self.assertIn(key, evidence, record["id"])
            self.assertTrue(evidence["kind"])
            self.assertTrue(evidence["scope"])
            self.assertTrue(evidence["inputs"])
            self.assertTrue(evidence["expected"])
            self.assertTrue((ROOT / evidence["script"]).is_file(), record["id"])
            self.assertTrue((ROOT / evidence["test"]).is_file(), record["id"])
            if "derivation" in evidence:
                self.assertTrue((ROOT / evidence["derivation"]).is_file(), record["id"])
            if "falsification_ledger" in evidence:
                self.assertTrue((ROOT / evidence["falsification_ledger"]).is_file(), record["id"])

        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_declared_dependencies_are_known_connections(self):
        identifiers = {record["id"] for record in self.records}
        for record in self.records:
            for dependency in record.get("depends_on", []):
                self.assertIn(dependency, identifiers, record["id"])


if __name__ == "__main__":
    unittest.main()
