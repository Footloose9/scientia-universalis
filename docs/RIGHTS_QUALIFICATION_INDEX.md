# Rights qualification index

Status: working provenance index; not legal clearance, certification, or permission to redistribute third-party material.

Updated 2027-01-02 UTC.

This index distinguishes direct evidence recorded for selected exact revisions from the remaining item-level and component-level review work. Every catalogue entry remains `reference_only`; no third-party source material is copied into Scientia.

## Pinned source records

| Record | Covered entries | Evidence recorded | Remaining boundary |
| --- | --- | --- | --- |
| [SymPy, SageMath, and NetworkX](PINNED_SOURCE_RIGHTS_QUALIFICATION_20261229.md) | `sympy`, `sagemath`, `networkx` | Exact pinned root license files and bundled/component notices were observed. | Repository-level `NOASSERTION` values remain unchanged. Component, file, and downstream-data terms require separate review. |
| [SciPy](SCIPY_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `scipy` | Exact pinned root license and license-inventory files were observed. | Bundled components, dependencies, release artifacts, and historical headers require separate review. |
| [EinsteinPy](EINSTEINPY_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `einsteinpy` | Exact pinned `COPYING` file was observed. | Dependency and item-level terms require separate review; no complete dependency audit is claimed. |
| [Astropy](ASTROPY_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `astropy` | Exact pinned root license, license-directory README, and packaging metadata were observed. | Derived works, distributed components, datasets, dependencies, and release artifacts require separate review. |
| [QuTiP](QUTIP_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `qutip` | Exact pinned root license, documentation license boundary, copyright document, and packaging metadata were observed. | Documentation text, dependencies, datasets, and release artifacts require separate review. |
| [Comparator](COMPARATOR_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `comparator` | Exact pinned Apache-2.0 license and README deprecation context were observed. | Archived status, external tools, compatibility, and item-level terms require separate review. |
| [CSLib](CSLIB_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `cslib` | Exact pinned Apache-2.0 license, README, and dependency metadata were observed. | Mathlib, other dependencies, toolchain, and item-level terms require separate review. |
| [Formal Conjectures](FORMAL_CONJECTURES_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `formal-conjectures` | Exact pinned Apache-2.0 license, README, and dependency metadata were observed. | Mathlib, individual artifacts, and formalization accuracy require separate review. |
| [Mathlib](MATHLIB_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `mathlib` | Exact pinned Apache-2.0 license, README, dependency declarations, and resolved manifest were observed. | Resolved dependencies, toolchain, and individual artifacts require separate review. |
| [Lean4](LEAN4_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `lean4` | Exact pinned Apache-2.0 root license, bundled-release license record, toolchain file, and lockfile were observed. | Bundled libraries, binary releases, toolchain inputs, and individual artifacts require separate review. |
| [Physlib](PHYSLIB_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `physlib` | Exact pinned Apache-2.0 license, README, dependency declarations, resolved manifest, and toolchain were observed. | Mathlib, Lean, inherited packages, non-fixed toolchain, version discrepancy, and individual artifacts require separate review. |
| [OpenAI Math](OPENAI_MATH_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `openai-math` | Exact pinned Apache-2.0 root license, formalization catalogue, Lean dependency declaration, resolved manifest, and toolchain were observed. | Manuscripts, PDFs, TeX, formal proofs, reasoning traces, 59 dependencies, and item-level terms require separate review. |
| [SciLean](SCILEAN_SOURCE_RIGHTS_QUALIFICATION_20270102.md) | `scilean` | Exact pinned Apache-2.0 license, README, dependency declaration, resolved manifest, and toolchain were observed. | LeanBLAS, Mathlib, transitive dependencies, OpenBLAS/FFI, release artifacts, and individual items require separate review. |

Direct license evidence supplements the catalogue’s repository-level metadata. It does not establish that every file, dependency, generated artifact, dataset, or release artifact has identical terms.

## Reference-resource record

[Reference-resource rights qualification](REFERENCE_RESOURCE_RIGHTS_QUALIFICATION_20261229.md) covers the six non-GitHub resources:

- BIPM, MSC2020, PhySH, and OpenStax have collection-level terms observed, with attribution, name-use, noncommercial, share-alike, or item/edition limits retained as applicable;
- arXiv remains item/version-specific;
- NIST reuse rights remain unresolved on the reviewed pages.

The record does not convert any resource into imported data or a dependency.

## Remaining source reviews

All current catalogue source entries now have dedicated exact-revision qualification records. Every entry remains `reference_only`, and these records do not eliminate item-level, dependency-level, or component-level rights review.

## Operating boundary

A future qualification should identify the exact source revision and license evidence, preserve applicable notices, distinguish repository-level terms from component or item terms, and state what was not reviewed. No catalogue license label should be silently upgraded, and no external material should be copied or redistributed without a separate rights determination.
