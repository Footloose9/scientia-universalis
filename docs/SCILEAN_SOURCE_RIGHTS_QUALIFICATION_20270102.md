# Pinned-source rights qualification: SciLean

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `lecopivo/SciLean`
- pinned revision: `95f8119a2884e9c41f82136523bd5568ea7075c5`
- root license blob: `LICENSE@e97bf01c50dfb20764ba2ef1b5b786fe3d547dd2`
- README blob: `README.md@c14d8dbbe2d10cf35860f214f75f4e15564f599a`
- dependency declaration blob: `lakefile.lean@b066bae9cb1532678f006f0c6d002a77e93bf79b`
- resolved dependency manifest blob: `lake-manifest.json@0dc87017a0092bba8827d5304fa072e55da02da1`
- toolchain blob: `lean-toolchain@3e9b4e152786cf0396d32b72692dc28566c1e935`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, scientific correctness certification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` contains the Apache License, Version 2.0. The pinned README describes SciLean as an early-stage proof of concept for scientific computing in Lean, including differential equations, optimization, machine learning, symbolic computation, code generation, and numerical methods.

The README identifies OpenBLAS as an external prerequisite for accelerated numerical computations, states that Windows is not officially supported, and provides an example dependency declaration using SciLean `v4.20.1`. It also warns that a consuming project’s Mathlib version must be compatible with the SciLean version or treated as a transitive dependency boundary.

The pinned `lakefile.lean` has a commented Mathlib requirement and declares LeanBLAS from Git at the moving `master` reference. The pinned `lake-manifest.json` resolves 10 packages, including LeanBLAS at `926cd897a7d2f403d6a0e2c5600adcf573e22b42` and Mathlib at `5352afccd6866369be9de43f5b7ec47203555f44`, plus the remaining transitive packages at exact revisions. The manifest does not expose a `fixedToolchain` field. The pinned `lean-toolchain` identifies Lean `v4.28.0-rc1`.

Qualification:

- SciLean’s root Apache-2.0 terms are observed at the exact pinned revision;
- LeanBLAS, Mathlib, transitive packages, and any other dependencies require separate review under their own exact revisions and terms;
- the declaration’s `master` reference, resolved manifest, toolchain, C/FFI code, and external OpenBLAS runtime boundary limit what can be inferred about reproducibility and redistribution;
- examples, documentation, generated code, numerical data, release artifacts, and individual source files require item-level review before copying, transformation, packaging, or redistribution;
- no SciLean source, license text, dataset, dependency, toolchain material, or OpenBLAS artifact was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license, README, dependency declaration, resolved manifest, and toolchain evidence supplement those observations; they do not certify dependency licensing, build reproducibility outside the recorded environment, numerical correctness, formal proof validity, external-library rights, or downstream use.

## Acquisition boundary

SciLean remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. whether the material is SciLean source, C/FFI code, documentation, generated code, data, dependency, toolchain, external runtime, or artifact;
3. the applicable license and attribution requirements;
4. resolved dependency, external-library, and toolchain revisions;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, proof validity, reproducibility, compatibility, or redistribution permission for any individual SciLean component or artifact.

## Evidence links

- [SciLean root license at the pinned revision](https://github.com/lecopivo/SciLean/blob/95f8119a2884e9c41f82136523bd5568ea7075c5/LICENSE)
- [SciLean README at the pinned revision](https://github.com/lecopivo/SciLean/blob/95f8119a2884e9c41f82136523bd5568ea7075c5/README.md)
- [SciLean dependency declarations at the pinned revision](https://github.com/lecopivo/SciLean/blob/95f8119a2884e9c41f82136523bd5568ea7075c5/lakefile.lean)
- [SciLean resolved dependency manifest at the pinned revision](https://github.com/lecopivo/SciLean/blob/95f8119a2884e9c41f82136523bd5568ea7075c5/lake-manifest.json)
- [SciLean toolchain file at the pinned revision](https://github.com/lecopivo/SciLean/blob/95f8119a2884e9c41f82136523bd5568ea7075c5/lean-toolchain)
