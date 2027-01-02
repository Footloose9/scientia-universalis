# Pinned-source rights qualification: OpenAI Math

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `openai/math`
- pinned revision: `0a7d702ba75db81ba09de7600adeefcd637588c1`
- root license blob: `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`
- README blob: `README.md@31e8183f53a829f316a5f6e2881c8c12b3e92c3b`
- Lean README blob: `lean/README.md@f1ab618366051a4b3683b14ed2a0ac4bb7c620fb`
- formalization catalogue blob: `lean/formalization.yaml@9b4a8abc5e30ca20b95d0b8b13c7a650e972e2f9`
- Lean dependency declaration blob: `lean/lakefile.lean@8c6abf3b2d83b7f9240b97fa5c0354150d2896c5`
- resolved dependency manifest blob: `lean/lake-manifest.json@96a8aea368379c8c445bd622c6b98fde7659f45e`
- toolchain blob: `lean/lean-toolchain@ba8ebf2dbaf6a668cd2a0e086186d6d569b69ff5`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, scientific correctness certification, mathematical correctness certification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` contains the Apache License, Version 2.0. The pinned README describes the repository as mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model, with results at different verification stages. It expressly characterizes the manuscripts as raw research data rather than polished academic papers and notes that some unformalized results could contain issues.

The pinned `lean/formalization.yaml` identifies the project as the OpenAI math repository, lists OpenAI as the author, and declares the project license as `Apache-2.0`. Its catalogue points to individual manuscript and formalization artifacts; that project-level declaration does not independently establish the terms for every linked PDF, TeX source, dataset, generated file, or third-party component.

The pinned Lean subtree contains its own copy of the same Apache-2.0 license blob. Its `lean/lakefile.lean` declares 59 Git dependencies, including Mathlib at input revision `d13f23b723b8a846827a245b89c10fc7d3f11612`. The pinned `lean/lake-manifest.json` resolves those dependencies to exact revisions and records `fixedToolchain: true`. The pinned `lean/lean-toolchain` identifies Lean `v4.34.1`.

Qualification:

- the repository root and formalization project declare or contain Apache-2.0 evidence at the exact pinned revision;
- the Lean subtree repeats the Apache-2.0 license file, while its 59 dependencies remain subject to their own exact revisions and terms;
- manuscript PDFs, TeX sources, formal proofs, reasoning traces, generated artifacts, and any embedded or linked material require item-level review before copying, transformation, packaging, or redistribution;
- the README’s raw-research-data and varying-verification statements are scope boundaries, not correctness or provenance certifications;
- the resolved manifest is exact and reports a fixed toolchain, but it does not replace license review for dependencies or individual artifacts;
- no OpenAI Math source, license text, manuscript, proof artifact, dataset, dependency, or toolchain material was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license, README, formalization catalogue, dependency declaration, resolved manifest, and toolchain evidence supplement those observations; they do not certify every item’s license, mathematical correctness, formal verification status, build reproducibility outside the recorded environment, dependency licensing, or downstream use.

## Acquisition boundary

OpenAI Math remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. whether the material is a manuscript, PDF, TeX source, Lean source, formalization catalogue, reasoning trace, dependency, toolchain, or generated artifact;
3. the applicable license and attribution requirements;
4. resolved dependency and toolchain revisions;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, mathematical correctness, proof validity, reproducibility, compatibility, or redistribution permission for any individual OpenAI Math component or artifact.

## Evidence links

- [OpenAI Math root license at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/LICENSE)
- [OpenAI Math README at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/README.md)
- [Lean README at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/README.md)
- [Formalization catalogue at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/formalization.yaml)
- [Lean dependency declarations at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lakefile.lean)
- [Resolved dependency manifest at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lake-manifest.json)
- [Lean toolchain file at the pinned revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/lean-toolchain)
