# Provenance boundary audit

This reference audit validates the structural boundary of the public Scientia catalogue without claiming that any linked science is correct. It checks source identity, pinned revisions, HTTPS locators, reference-only acquisition, stated rights, connection evidence and referenced script/test paths.

## Two separate dispositions

- `valid: true` means the catalogue is structurally usable as a reference record.
- `redistribution_ready: false` is expected while any source has unresolved rights, including `repository_license: NOASSERTION`.

An unresolved rights hold is not converted into an error merely because the record is useful for discovery. It remains visible in `rights_holds` and prevents a future importer from treating the catalogue as cleared for redistribution. Structural errors, such as malformed revisions, non-HTTPS URLs, duplicate identities or missing evidence paths, make `valid` false.

## Reproduce

From the repository root:

    python examples/provenance_audit.py
    python -m unittest discover -s tests -p 'test_provenance_boundaries.py' -v

The command emits a machine-readable JSON report. It is intentionally a local, standard-library-only audit; it does not fetch sources, resolve licenses, certify proofs, or independently validate scientific claims.

## Federation boundary

The audit's output is suitable as a negative-control input for other repositories: `valid`, `redistribution_ready`, structural errors and rights holds must remain separate fields. A downstream consumer must not promote `reference_only` or `NOASSERTION` records into imported source content without a separate rights and revision review.

The command exits successfully when the catalogue is structurally valid, even when `redistribution_ready` is false because rights holds remain. A caller that requires cleared redistribution must inspect both fields and reject any non-empty `rights_holds` list.
