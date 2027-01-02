# Pinned-source rights qualification: Astropy

Observed 2027-01-02 UTC from the exact revision already pinned in `docs/data/sources.json`:

- repository: `astropy/astropy`
- pinned revision: `4570def0d4e09c4e4c54a45de0bc7377e883f17a`
- root license blob: `LICENSE.rst@5945355a71905c7f88387398591d1df67162e7a3`
- license-directory README blob: `licenses/README.rst@138bedc06220cbfde141da51593eb70ad42c68c5`
- packaging metadata blob: `pyproject.toml@fe5fdacfe44c2e4c3f4ca4f343616f16c4078b1c`

This is a provenance and rights-status record, not legal advice, SPDX reclassification, or permission to redistribute third-party material.

## Findings

The pinned root `LICENSE.rst` contains Astropy’s BSD-style three-condition terms. The pinned `pyproject.toml` declares `BSD-3-Clause` and lists both `LICENSE.rst` and `licenses/*.rst` as license files.

The pinned `licenses/README.rst` states that the `licenses` directory holds license and credit information for works Astropy is derived from or distributes, and/or datasets. The directory contains separate notice files for multiple works and components, including ERFA, NumPy, PyFITS, WCSLIB, and other named materials.

Qualification:

- Astropy’s root BSD-3-Clause terms are observed at the exact pinned revision;
- the separate license directory is evidence that derived works, distributed components, and datasets require their own notice and terms review;
- the root license does not establish identical terms for every bundled work, dependency, dataset, or release artifact;
- no Astropy source, license text, dataset, or dependency was copied into Scientia.

## Repository metadata boundary

The catalogue’s repository-level `BSD-3-Clause` value and exact commit remain unchanged. Direct license-file and packaging metadata supplement that observation; they do not certify each listed work, component, dependency, dataset, or downstream artifact.

## Acquisition boundary

Astropy remains `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. the applicable file, component, dataset, or dependency license;
3. copyright, credit, and attribution notices;
4. release-artifact and bundled-work terms;
5. the transformation performed and its output boundary.

This qualification does not certify legal sufficiency, scientific correctness, or redistribution permission for any individual Astropy work, component, dataset, or artifact.

## Evidence links

- [Astropy root license at the pinned revision](https://github.com/astropy/astropy/blob/4570def0d4e09c4e4c54a45de0bc7377e883f17a/LICENSE.rst)
- [Astropy license-directory README at the pinned revision](https://github.com/astropy/astropy/blob/4570def0d4e09c4e4c54a45de0bc7377e883f17a/licenses/README.rst)
- [Astropy packaging metadata at the pinned revision](https://github.com/astropy/astropy/blob/4570def0d4e09c4e4c54a45de0bc7377e883f17a/pyproject.toml)
