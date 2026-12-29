# Publication Status

Status: implemented; working declaration, not a certification.

## Repository identity

- Repository: Footloose9/scientia-universalis
- Reviewed commit: 225c8d738f5572e0140b3a7aca9042fa00b41ace
- Suite role: scientific evidence and knowledge-atlas track
- Lineage: original
- Canonicality: public-research

## Scope and evidence

This repository retains its existing domain-specific documentation. The machine-readable profile binds the repository to the shared suite contract without changing domain behavior.

- Evidence classes: observed, reproduced, derived, proposed, unknown
- Reproducible commands:
  - `python3 -B -m unittest discover -s tests -v`
  - `node --check docs/atlas.js`

These commands are the actual read-only CI steps from `.github/workflows/validate.yml` at blob `a36a8abeff34ab006781016ea8e9009baac30ff3`, observed on the reviewed commit `225c8d738f5572e0140b3a7aca9042fa00b41ace`. This is a workflow observation, not a scientific claim validation or a replacement for the earlier domain review.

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
