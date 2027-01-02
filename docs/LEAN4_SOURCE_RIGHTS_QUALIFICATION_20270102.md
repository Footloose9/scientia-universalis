# Pinned-source rights qualification: Lean4

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `leanprover/lean4`
- pinned revision: `253896bd3a512273d1a65f9a2c1e137725feff79`
- root license blob: `LICENSE@813da297567374691eaae7a88739dbbefd2afdfd`
- bundled-release license record blob: `LICENSES@99e93a046391fcd3f5ba5580f50e248ad38a510d`
- README blob: `README.md@49a5704ebfdc0a13164623b1876954638302ba69`
- toolchain file blob: `lean-toolchain@83c5d0ac9283bf4c9c302b0884fe7980ee1c1320`
- Nix lockfile blob: `flake.lock@f3046deb986b87de310225a1bd5d58e0a1df63fc`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, scientific correctness certification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` file contains the Apache License, Version 2.0 for the Lean source repository.

The pinned `LICENSES` record separately states that binary releases bundle libraries and files under additional licenses. Its contents include the LLVM Project’s Apache-2.0 license with LLVM exceptions, GNU C Library LGPL terms, and notices concerning other third-party software and license restrictions.

The pinned `lean-toolchain` file identifies the repository build target as `build/release/stage1`. The pinned `flake.lock` records Nix inputs for the development/build environment. These build and release materials are separate from the root source-license observation.

Qualification:

- Lean source terms are observed as Apache-2.0 at the exact pinned revision;
- binary releases and bundled libraries have additional license boundaries recorded in `LICENSES`;
- the root license does not establish identical terms for bundled libraries, generated binaries, toolchain components, Nix inputs, or downstream artifacts;
- no Lean source, license text, binary, dependency, or toolchain material was copied into Scientia.

## Shared toolchain boundary

Mathlib’s pinned dependency manifest uses a Lean CLI revision associated with the Lean toolchain. This record qualifies Lean’s root source and bundled-release boundary only; it does not qualify every Mathlib dependency, Lean release artifact, or downstream formalization.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license, bundled-release, README, toolchain, and lockfile evidence supplement those observations; they do not certify binary composition, dependency licensing, build reproducibility, formal proof validity, or downstream use.

## Acquisition boundary

Lean4 remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. whether the material is source, binary, bundled library, toolchain, or build input;
3. the applicable license and attribution requirements;
4. bundled-library, release, and dependency terms;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, proof validity, binary composition, compatibility, or redistribution permission for any individual Lean component or artifact.

## Evidence links

- [Lean root license at the pinned revision](https://github.com/leanprover/lean4/blob/253896bd3a512273d1a65f9a2c1e137725feff79/LICENSE)
- [Lean bundled-release license record at the pinned revision](https://github.com/leanprover/lean4/blob/253896bd3a512273d1a65f9a2c1e137725feff79/LICENSES)
- [Lean README at the pinned revision](https://github.com/leanprover/lean4/blob/253896bd3a512273d1a65f9a2c1e137725feff79/README.md)
- [Lean toolchain file at the pinned revision](https://github.com/leanprover/lean4/blob/253896bd3a512273d1a65f9a2c1e137725feff79/lean-toolchain)
- [Lean Nix lockfile at the pinned revision](https://github.com/leanprover/lean4/blob/253896bd3a512273d1a65f9a2c1e137725feff79/flake.lock)
