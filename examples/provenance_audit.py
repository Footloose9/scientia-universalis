"""Fail-closed structural audit for the public Scientia catalogue."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

SHA_RE = re.compile(r"^[0-9a-f]{40}$")
HTTPS_RE = re.compile(r"^https://[^\\s]+$")


def _finding(code: str, path: str, message: str) -> dict[str, str]:
    return {"code": code, "path": path, "message": message}


def audit_sources(document: Any) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    holds: list[dict[str, str]] = []
    if not isinstance(document, dict) or document.get("schema_version") != 1:
        return {"errors": [_finding("SCHEMA", "root", "schema_version must equal 1")], "holds": [], "source_count": 0, "reference_resource_count": 0}

    sources = document.get("sources")
    resources = document.get("reference_resources")
    if not isinstance(sources, list) or not isinstance(resources, list):
        return {"errors": [_finding("SCHEMA", "root", "sources and reference_resources must be arrays")], "holds": [], "source_count": 0, "reference_resource_count": 0}

    seen: set[str] = set()
    for index, source in enumerate(sources):
        path = f"sources[{index}]"
        if not isinstance(source, dict):
            errors.append(_finding("TYPE", path, "source must be an object"))
            continue
        source_id = source.get("id")
        if not isinstance(source_id, str) or not source_id:
            errors.append(_finding("IDENTITY", path, "source id must be non-empty"))
        elif source_id in seen:
            errors.append(_finding("IDENTITY", path, "duplicate source id"))
        else:
            seen.add(source_id)
        url = source.get("url")
        if not isinstance(url, str) or not HTTPS_RE.fullmatch(url):
            errors.append(_finding("URL", path, "source url must be an HTTPS URL"))
        if not isinstance(source.get("repository"), str) or not source.get("repository"):
            errors.append(_finding("IDENTITY", path, "repository source must identify repository"))
        if not isinstance(source.get("branch"), str) or not source.get("branch"):
            errors.append(_finding("REVISION", path, "repository source must identify branch"))
        if not isinstance(source.get("revision"), str) or not SHA_RE.fullmatch(source.get("revision", "")):
            errors.append(_finding("REVISION", path, "repository source revision must be a 40-character lowercase SHA"))
        if source.get("acquisition") != "reference_only":
            errors.append(_finding("ACQUISITION", path, "catalogue sources must remain reference_only"))
        if not isinstance(source.get("rights"), str) or not source.get("rights").strip():
            errors.append(_finding("RIGHTS", path, "rights boundary must be stated"))
        if source.get("repository_license") == "NOASSERTION":
            rights = source.get("rights", "").lower()
            if "review" not in rights and "check" not in rights:
                errors.append(_finding("RIGHTS", path, "NOASSERTION source must require item-level rights review"))
            else:
                holds.append(_finding("UNRESOLVED_RIGHTS", path, "repository license is NOASSERTION; redistribution remains on hold"))

    resource_ids: set[str] = set()
    for index, resource in enumerate(resources):
        path = f"reference_resources[{index}]"
        if not isinstance(resource, dict):
            errors.append(_finding("TYPE", path, "reference resource must be an object"))
            continue
        resource_id = resource.get("id")
        if not isinstance(resource_id, str) or not resource_id:
            errors.append(_finding("IDENTITY", path, "reference resource id must be non-empty"))
        elif resource_id in resource_ids:
            errors.append(_finding("IDENTITY", path, "duplicate reference resource id"))
        else:
            resource_ids.add(resource_id)
        if not isinstance(resource.get("url"), str) or not HTTPS_RE.fullmatch(resource.get("url", "")):
            errors.append(_finding("URL", path, "reference resource url must be an HTTPS URL"))
        for field in ("scope", "rights"):
            if not isinstance(resource.get(field), str) or not resource.get(field).strip():
                errors.append(_finding("METADATA", path, f"reference resource {field} must be stated"))

    return {
        "errors": errors,
        "holds": holds,
        "source_count": len(sources),
        "reference_resource_count": len(resources),
    }


def audit_connections(document: Any, root: Path) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    if not isinstance(document, dict) or document.get("schema_version") != 1:
        return {"errors": [_finding("SCHEMA", "root", "schema_version must equal 1")], "connection_count": 0}
    connections = document.get("connections")
    if not isinstance(connections, list):
        return {"errors": [_finding("SCHEMA", "root", "connections must be an array")], "connection_count": 0}
    seen: set[str] = set()
    required_lists = ("premises", "invariants", "non_transfer")
    for index, connection in enumerate(connections):
        path = f"connections[{index}]"
        if not isinstance(connection, dict):
            errors.append(_finding("TYPE", path, "connection must be an object"))
            continue
        connection_id = connection.get("id")
        if not isinstance(connection_id, str) or not connection_id:
            errors.append(_finding("IDENTITY", path, "connection id must be non-empty"))
        elif connection_id in seen:
            errors.append(_finding("IDENTITY", path, "duplicate connection id"))
        else:
            seen.add(connection_id)
        if not isinstance(connection.get("status"), str) or not connection.get("status"):
            errors.append(_finding("STATUS", path, "connection status must be stated"))
        if not isinstance(connection.get("mapping"), dict) or not connection.get("mapping"):
            errors.append(_finding("BOUNDARY", path, "connection mapping must be non-empty"))
        for field in required_lists:
            value = connection.get(field)
            if not isinstance(value, list) or not value:
                errors.append(_finding("BOUNDARY", path, f"connection {field} must be a non-empty list"))
        evidence = connection.get("evidence")
        if not isinstance(evidence, dict):
            errors.append(_finding("EVIDENCE", path, "connection evidence must be an object"))
            continue
        for field in ("kind", "scope", "script", "test"):
            if not isinstance(evidence.get(field), str) or not evidence.get(field).strip():
                errors.append(_finding("EVIDENCE", path, f"evidence {field} must be stated"))
        for field in ("script", "test"):
            relative = evidence.get(field)
            if isinstance(relative, str) and not (root / relative).is_file():
                errors.append(_finding("EVIDENCE", path, f"evidence path does not exist: {relative}"))
    return {"errors": errors, "connection_count": len(connections)}


def audit_catalogue(root: Path, source_path: str = "docs/data/sources.json", connection_path: str = "docs/data/connections.json") -> dict[str, Any]:
    sources = json.loads((root / source_path).read_text(encoding="utf-8"))
    connections = json.loads((root / connection_path).read_text(encoding="utf-8"))
    source_result = audit_sources(sources)
    connection_result = audit_connections(connections, root)
    errors = source_result["errors"] + connection_result["errors"]
    holds = source_result["holds"]
    return {
        "valid": not errors,
        "redistribution_ready": not errors and not holds,
        "structural_errors": errors,
        "rights_holds": holds,
        "counts": {
            "sources": source_result["source_count"],
            "reference_resources": source_result["reference_resource_count"],
            "connections": connection_result["connection_count"],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    result = audit_catalogue(Path(args.root).resolve())
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
