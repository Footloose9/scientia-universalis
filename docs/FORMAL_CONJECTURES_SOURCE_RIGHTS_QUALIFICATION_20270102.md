# Pinned-source rights qualification: Formal Conjectures

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `google-deepmind/formal-conjectures`
- pinned revision: `dafc97c41c5b3807281840878d096534769e7876`
- root license blob: `LICENSE@d645695673349e3947e8e5ae42332d0ac3164cd7`
- README blob: `README.md@29ba0c01538ecfbd8ef0f5383200f6230014073f`
- dependency metadata blob: `lakefile.toml@60747447a0d682d104038a393118e7d36d334199`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, scientific correctness certification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` file contains the Apache License, Version 2.0. The pinned `lakefile.toml` declares Mathlib as a dependency at revision `v4.33.1`. Mathlib’s terms and any other toolchain or package terms are outside this root-license observation and require separate review. See the [Mathlib rights qualification](MATHLIB_SOURCE_RIGHTS_QUALIFICATION_20270102.md).

The pinned `README.md` describes the repository as a collection of formalized conjecture statements in Lean using Mathlib. It also warns that formalizing a mathematical statement without a proof can introduce inaccuracies and that formalization is not, by itself, a correctness or proof claim.

Qualification:

- Formal Conjectures’ root Apache-2.0 terms are observed at the exact pinned revision;
- Mathlib and any other dependency, generated artifact, dataset, or embedded third-party material require separate review;
- a formalized statement is not automatically a proof, scientific validation, or faithful capture of every nuance of the original conjecture;
- no Formal Conjectures source, license text, dataset, or dependency was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license-file, README, and dependency metadata supplement those observations; they do not certify the dependency tree, formalization accuracy, proof status, source claims, or downstream use.

## Acquisition boundary

Formal Conjectures remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. the applicable file, dependency, or tool license;
3. copyright and attribution notices;
4. the distinction between a formalized statement, proof, computation, and source claim;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, proof validity, formalization completeness, or redistribution permission for any individual artifact.

## Evidence links

- [Formal Conjectures root license at the pinned revision](https://github.com/google-deepmind/formal-conjectures/blob/dafc97c41c5b3807281840878d096534769e7876/LICENSE)
- [Formal Conjectures README at the pinned revision](https://github.com/google-deepmind/formal-conjectures/blob/dafc97c41c5b3807281840878d096534769e7876/README.md)
- [Formal Conjectures dependency metadata at the pinned revision](https://github.com/google-deepmind/formal-conjectures/blob/dafc97c41c5b3807281840878d096534769e7876/lakefile.toml)
