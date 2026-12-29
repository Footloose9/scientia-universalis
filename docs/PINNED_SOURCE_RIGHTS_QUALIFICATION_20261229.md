# Pinned-source rights qualification: SymPy, SageMath, and NetworkX

Observed 2026-12-29 UTC from the exact revisions already pinned in `docs/data/sources.json`. This is a provenance and rights-status record, not legal advice, SPDX reclassification, or permission to redistribute third-party material.

## Findings

| Catalogue source | Pinned revision | Direct evidence | Qualification |
| --- | --- | --- | --- |
| SymPy | `01b6ebeb449e853b01e3305bb23338dd3511b0ed` | Root `LICENSE` blob `68911b22b5d974019fd781220a87a9e2e13c210f` contains a BSD-style three-condition license for the SymPy project. `LICENSES_BUNDLED.txt` blob `738d28af3e4441c7870bf14282f5e2bb7d47cf29` separately records notices and terms for bundled or copied components, including Diofant, multipledispatch, PyDy, and latex2sympy material. | **Root terms observed; component review required.** The root license does not establish that every bundled file has the same terms. Preserve the bundled notices and qualify any copied component separately. |
| SageMath | `6a8ccf05caaac271b2da4cbd3f5403535e0292e6` | `COPYING.txt` blob `a394b06a43e5bc99f6f972fbc9e8cf9c2047371f` describes Sage as a compilation of original code and existing software. It distinguishes Sage source, documentation, optional packages, databases, and a long component-license table. | **Distribution and component terms observed; item-level review required.** Do not reduce Sage to one license label. The file records GPL and CC BY-SA terms alongside many third-party licenses and entries requiring separate treatment. |
| NetworkX | `78192bab48d7ddd56da50d5b6e9884c19867cdd5` | Root `LICENSE.txt` blob `02547fc890c22287c5cacfc4ec6bfc384e6ce785` identifies the project as distributed under a 3-clause BSD license and includes the required copyright, redistribution, and non-endorsement conditions. | **Root terms observed; file-level notices still govern.** This supports a source-level BSD qualification for the pinned repository revision, not a blanket statement about unrelated bundled materials or downstream datasets. |

## Repository metadata boundary

The earlier catalogue revalidation recorded GitHub's repository-level `NOASSERTION` classifier for all three sources. That API classifier and the direct license-file observations answer different questions:

- `NOASSERTION` is retained as the observed repository metadata value.
- The direct file evidence is recorded here rather than silently rewriting the historical catalogue field.
- A root license file is not proof that every file, generated artifact, dataset, documentation item, or dependency has identical terms.
- No source files, license texts, datasets, or dependencies were copied into Scientia.

## Acquisition boundary

These sources remain `reference_only`. Scientia may link to the exact pinned files and cite the observations above. Any future copying, transformation, execution, packaging, or redistribution must first record:

1. the exact source path and revision;
2. the applicable file or component license;
3. copyright and attribution notices;
4. dependency, bundled-component, and data terms;
5. the transformation performed and its output boundary.

## Evidence links

- SymPy root license: https://github.com/sympy/sympy/blob/01b6ebeb449e853b01e3305bb23338dd3511b0ed/LICENSE
- SymPy bundled notices: https://github.com/sympy/sympy/blob/01b6ebeb449e853b01e3305bb23338dd3511b0ed/LICENSES_BUNDLED.txt
- SageMath copyright and component inventory: https://github.com/sagemath/sage/blob/6a8ccf05caaac271b2da4cbd3f5403535e0292e6/COPYING.txt
- NetworkX license: https://github.com/networkx/networkx/blob/78192bab48d7ddd56da50d5b6e9884c19867cdd5/LICENSE.txt

This qualification does not certify legal sufficiency, scientific correctness, or redistribution permission for any individual component.
