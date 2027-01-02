# Pinned-source rights qualification: Physlib

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `leanprover-community/physlib`
- pinned revision: `70378f5d7387a7bf5c8251f08e2f8be988fe00a9`
- root license blob: `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`
- README blob: `README.md@170b50727879bc297bfdb83ca88326cbe2aad50d`
- dependency declaration blob: `lakefile.toml@fbac53ee30510d115dc8851228baebf97c9774d9`
- resolved dependency manifest blob: `lake-manifest.json@eceff334b0ab96364a63d80ac469112b0162b1bd`
- toolchain blob: `lean-toolchain@4800b002448f22363c31f37380989ef44aa152ef`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, scientific correctness certification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` file contains the Apache License, Version 2.0. The pinned `lakefile.toml` declares Mathlib at input revision `v4.36.0`; the pinned `lake-manifest.json` resolves Mathlib and inherited packages to exact revisions. The manifest also records `fixedToolchain: false`, so the build environment is not fully fixed by that manifest alone.

The pinned `lean-toolchain` file identifies Lean `v4.36.0`. The README describes Physlib as a community project digitalizing physics into Lean 4 and distinguishes the reviewed Physlib core from PhyslibAlpha’s lighter review process and QuantumInfo’s separate codebase and review norms.

The README’s visible Lean badge says `v4.35.0`, while the pinned toolchain and manifest identify `v4.36.0`. This is an observed documentation discrepancy, not a silently resolved version claim.

Qualification:

- Physlib’s root Apache-2.0 terms are observed at the exact pinned revision;
- Mathlib, Lean, inherited packages, and other dependencies require separate review under their own exact revisions;
- the unresolved `fixedToolchain: false` state and README/toolchain version discrepancy limit reproducibility claims;
- core Physlib, PhyslibAlpha, and QuantumInfo have distinct review and scope boundaries;
- no Physlib source, license text, dataset, dependency, or toolchain material was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license, README, dependency declaration, resolved manifest, and toolchain evidence supplement those observations; they do not certify dependency licensing, build reproducibility, formal physics correctness, review quality, or downstream use.

## Acquisition boundary

Physlib remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. whether the material is Physlib core, PhyslibAlpha, QuantumInfo, a dependency, toolchain, or artifact;
3. the applicable license and attribution requirements;
4. resolved dependency and toolchain revisions;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, proof validity, reproducibility, compatibility, or redistribution permission for any individual Physlib component or artifact.

## Evidence links

- [Physlib root license at the pinned revision](https://github.com/leanprover-community/physlib/blob/70378f5d7387a7bf5c8251f08e2f8be988fe00a9/LICENSE)
- [Physlib README at the pinned revision](https://github.com/leanprover-community/physlib/blob/70378f5d7387a7bf5c8251f08e2f8be988fe00a9/README.md)
- [Physlib dependency declarations at the pinned revision](https://github.com/leanprover-community/physlib/blob/70378f5d7387a7bf5c8251f08e2f8be988fe00a9/lakefile.toml)
- [Physlib resolved dependency manifest at the pinned revision](https://github.com/leanprover-community/physlib/blob/70378f5d7387a7bf5c8251f08e2f8be988fe00a9/lake-manifest.json)
- [Physlib toolchain file at the pinned revision](https://github.com/leanprover-community/physlib/blob/70378f5d7387a7bf5c8251f08e2f8be988fe00a9/lean-toolchain)
