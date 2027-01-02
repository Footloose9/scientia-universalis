# Pinned-source rights qualification: Comparator

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `leanprover/comparator`
- pinned revision: `865edc14486c3388e9225daa971da8e157488c3e`
- root license blob: `LICENSE@261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`
- README blob: `README.md@a905f99fbf8dd6e1031363932d3c8b240e30e883`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE` file contains the Apache License, Version 2.0. A recursive tree inspection of the exact pinned revision found `LICENSE` as the license-related file and did not identify a separate notice or license inventory by path. That observation is not a complete file-level or dependency audit.

The pinned `README.md` states that Comparator is deprecated and was merged into Lean core as of Lean release v4.35.0. It advises users to migrate validation setups to the core `lake comparator` and `lake check` tools. The catalogue’s archived status remains unchanged.

Qualification:

- Comparator’s root Apache-2.0 terms are observed at the exact pinned revision;
- the archived and deprecated status is part of the source context and does not imply current maintenance or compatibility;
- external tool dependencies and any embedded third-party material require separate review;
- no Comparator source, license text, dataset, or dependency was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `Apache-2.0` value, archived flag, and exact commit remain unchanged. Direct license-file evidence and the pinned README supplement those observations; they do not certify every dependency, toolchain, release artifact, or downstream use.

## Acquisition boundary

Comparator remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. the applicable file, dependency, or tool license;
3. copyright and attribution notices;
4. compatibility and archived-project limitations;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, security, compatibility, or redistribution permission for any individual Comparator component or artifact.

## Evidence links

- [Comparator root license at the pinned revision](https://github.com/leanprover/comparator/blob/865edc14486c3388e9225daa971da8e157488c3e/LICENSE)
- [Comparator README at the pinned revision](https://github.com/leanprover/comparator/blob/865edc14486c3388e9225daa971da8e157488c3e/README.md)
