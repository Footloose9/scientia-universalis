# Pinned-source rights qualification: Mathlib

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `leanprover-community/mathlib4`
- pinned revision: `bcc06535f883616dc5bbe0d6717b96c876d316f6`
- root license blob: `LICENSE@8dada3edaf50dbc082c9a125058f25def75e625a`
- README blob: `README.md@3f45aadc12d28176fa8eb50ee609f83f5b9a5264`
- dependency declaration blob: `lakefile.lean@b18aea9dcbf2589143b4d45e4f9e556312053638`
- resolved dependency manifest blob: `lake-manifest.json@e28eac6e46880be954ca0d652fb75d1ffca0915b`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, scientific correctness certification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` file contains the Apache License, Version 2.0. The pinned `README.md` describes Mathlib as a user-maintained library for the Lean theorem prover containing programming infrastructure, mathematics, and tactics.

The pinned `lakefile.lean` declares upstream projects including Batteries, Qq, Aesop, ProofWidgets, importGraph, LeanSearchClient, and plausible. The pinned `lake-manifest.json` resolves those dependencies to exact revisions and records the fixed toolchain state for this snapshot.

Qualification:

- Mathlib’s root Apache-2.0 terms are observed at the exact pinned revision;
- the manifest records exact dependency revisions for this snapshot, but each dependency’s terms and notices remain separately qualified;
- the Lean toolchain, generated documentation, compiled artifacts, and downstream packages require separate review;
- no Mathlib source, license text, dataset, dependency, or toolchain material was copied into Scientia.

## Shared dependency boundary

CSLib and Formal Conjectures both declare Mathlib as a dependency. This record qualifies Mathlib’s root source boundary only; it does not qualify every dependency or artifact in either downstream project. See the [Lean4 rights qualification](LEAN4_SOURCE_RIGHTS_QUALIFICATION_20270102.md) for the shared toolchain’s root and bundled-release boundary.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license, README, dependency declaration, and resolved-manifest evidence supplement those observations; they do not certify the dependency tree, toolchain, formal proofs, generated documentation, or downstream use.

## Acquisition boundary

Mathlib remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. the applicable file, dependency, toolchain, or artifact license;
3. copyright and attribution notices;
4. resolved dependency revisions and release boundaries;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, proof validity, compatibility, or redistribution permission for any individual Mathlib component or artifact.

## Evidence links

- [Mathlib root license at the pinned revision](https://github.com/leanprover-community/mathlib4/blob/bcc06535f883616dc5bbe0d6717b96c876d316f6/LICENSE)
- [Mathlib README at the pinned revision](https://github.com/leanprover-community/mathlib4/blob/bcc06535f883616dc5bbe0d6717b96c876d316f6/README.md)
- [Mathlib dependency declarations at the pinned revision](https://github.com/leanprover-community/mathlib4/blob/bcc06535f883616dc5bbe0d6717b96c876d316f6/lakefile.lean)
- [Mathlib resolved dependency manifest at the pinned revision](https://github.com/leanprover-community/mathlib4/blob/bcc06535f883616dc5bbe0d6717b96c876d316f6/lake-manifest.json)
