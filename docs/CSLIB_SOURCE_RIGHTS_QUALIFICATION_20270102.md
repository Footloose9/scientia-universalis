# Pinned-source rights qualification: CSLib

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `leanprover/cslib`
- pinned revision: `131fe0f921d4eefd1ba65be460cd4036ded60763`
- root license blob: `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`
- README blob: `README.md@d70495e6e51b3db39dd9f62727402f99300b7f6a`
- dependency metadata blob: `lakefile.toml@a70be416291044fac523641d79fca09288c518b7`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` file contains the Apache License, Version 2.0. A recursive tree inspection of the exact pinned revision found `LICENSE` as the license-related file and did not identify a separate notice or license inventory by path. That observation is not a complete file-level or dependency audit.

The pinned `lakefile.toml` declares Mathlib as a dependency at revision `v4.37.0-rc2`. The dependency’s terms and any other toolchain or package terms are outside this root-license observation and require separate review. See the [Mathlib rights qualification](MATHLIB_SOURCE_RIGHTS_QUALIFICATION_20270102.md).

The pinned `README.md` describes CSLib as a Lean library for Computer Science and provides dependency-use instructions. That description does not establish the rights or correctness of the referenced dependency.

Qualification:

- CSLib’s root Apache-2.0 terms are observed at the exact pinned revision;
- Mathlib and any other dependency, generated artifact, or embedded third-party material require separate review;
- the root license does not establish identical terms for every dependency or downstream artifact;
- no CSLib source, license text, dataset, or dependency was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value and exact commit remain unchanged. Direct license-file and dependency metadata supplement those observations; they do not certify the dependency tree, toolchain, release artifacts, or downstream use.

## Acquisition boundary

CSLib remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. the applicable file, dependency, or tool license;
3. copyright and attribution notices;
4. dependency and release-artifact terms;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, compatibility, or redistribution permission for any individual CSLib component or artifact.

## Evidence links

- [CSLib root license at the pinned revision](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/LICENSE)
- [CSLib README at the pinned revision](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/README.md)
- [CSLib dependency metadata at the pinned revision](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/lakefile.toml)
