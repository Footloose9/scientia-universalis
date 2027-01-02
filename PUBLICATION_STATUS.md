# Publication Status

Status: implemented; working declaration, not a certification.

## Repository identity

- Repository: Footloose9/scientia-universalis
- Reviewed commit: ca22e5687b342a76fa2f83eb3214c5983618d55b
- Suite role: scientific evidence and knowledge-atlas track
- Lineage: original
- Canonicality: public-research

## Scope and evidence

This repository retains its existing domain-specific documentation. The machine-readable profile binds the repository to the shared suite contract without changing domain behavior.

- Evidence classes: observed, reproduced, derived, proposed, unknown
- Reproducible commands:
  - `python3 -B -m unittest discover -s tests -v`
  - `node --check docs/atlas.js`

These commands are the actual read-only CI steps from `.github/workflows/validate.yml` at blob `82e55f36c48323750b89b51695901b8f0ef14865`, observed on the audited release baseline `ca22e5687b342a76fa2f83eb3214c5983618d55b`. This is a workflow observation, not a scientific claim validation or a replacement for the earlier domain review.

## Public/private boundary

Public artifacts are limited to declared source, documentation, synthetic fixtures, and sanitized reports. Do not publish credentials, private prompts, private conversations, wallet material, unrestricted endpoints, or unreviewed raw traces.

## Side effects

Declared policy: manual-opt-in.

Any network, device, filesystem, account, or external-state effect must be declared by the relevant artifact or workflow. Evidence does not grant authority to mutate external state.

## Licensing and attribution

- SPDX expression: Apache-2.0
- License review: declared-unverified
- Preserve upstream notices and review benchmark-data terms separately from source-code licensing.

## Limitations

- The atlas is not exhaustive and does not imply endorsement.
- Scientific claims remain bounded by source, method, uncertainty, and revision.

This record does not certify correctness, security, legal validity, interoperability, authority, or production readiness.
