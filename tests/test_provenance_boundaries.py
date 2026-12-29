import copy
import json
import tempfile
import unittest
from pathlib import Path

from examples.provenance_audit import audit_connections, audit_sources

ROOT = Path(__file__).resolve().parents[1]


class ProvenanceBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = json.loads((ROOT / "docs/data/sources.json").read_text(encoding="utf-8"))
        cls.connections = json.loads((ROOT / "docs/data/connections.json").read_text(encoding="utf-8"))

    def test_current_catalogue_is_structurally_valid_but_not_redistribution_ready(self):
        source_result = audit_sources(self.sources)
        connection_result = audit_connections(self.connections, ROOT)
        self.assertEqual(source_result["errors"], [])
        self.assertEqual(connection_result["errors"], [])
        self.assertEqual(len(source_result["holds"]), 3)
        self.assertEqual(source_result["source_count"], 15)
        self.assertEqual(connection_result["connection_count"], 14)

    def test_noassertion_rights_hold_is_fail_closed(self):
        mutated = copy.deepcopy(self.sources)
        mutated["sources"][0]["repository_license"] = "NOASSERTION"
        mutated["sources"][0]["rights"] = "No redistribution review recorded."
        result = audit_sources(mutated)
        self.assertTrue(any(item["code"] == "RIGHTS" for item in result["errors"]))
        self.assertEqual(result["holds"], [])

    def test_non_reference_acquisition_is_rejected(self):
        mutated = copy.deepcopy(self.sources)
        mutated["sources"][0]["acquisition"] = "vendored_copy"
        result = audit_sources(mutated)
        self.assertTrue(any(item["code"] == "ACQUISITION" for item in result["errors"]))

    def test_connection_evidence_path_is_required(self):
        mutated = copy.deepcopy(self.connections)
        mutated["connections"][0]["evidence"]["test"] = "tests/not-present.py"
        result = audit_connections(mutated, ROOT)
        self.assertTrue(any(item["code"] == "EVIDENCE" for item in result["errors"]))

    def test_duplicate_connection_identity_is_rejected(self):
        mutated = copy.deepcopy(self.connections)
        mutated["connections"][1]["id"] = mutated["connections"][0]["id"]
        result = audit_connections(mutated, ROOT)
        self.assertTrue(any(item["code"] == "IDENTITY" for item in result["errors"]))

    def test_non_https_reference_is_rejected(self):
        mutated = copy.deepcopy(self.sources)
        mutated["reference_resources"][0]["url"] = "http://example.invalid"
        result = audit_sources(mutated)
        self.assertTrue(any(item["code"] == "URL" for item in result["errors"]))


if __name__ == "__main__":
    unittest.main()
