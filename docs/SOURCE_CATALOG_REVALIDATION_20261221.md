# Source catalogue metadata revalidation — 2026-12-21

Reviewed Scientia Universalis commit `06996b02d971bc93f9225116dcd0ffda4d174486`, specifically the existing [source catalogue](https://github.com/Footloose9/scientia-universalis/blob/06996b02d971bc93f9225116dcd0ffda4d174486/docs/data/sources.json).

## Results

For each of the 15 GitHub catalogue rows, the GitHub repository API returned its canonical repository name and current repository-level SPDX classifier and archival flag. The commit endpoint returned exactly the existing pinned full commit SHA. All 15 resolved; all catalogued classifiers and archival flags match the current API observations.

| Source | Exact resolved commit | Repository-level SPDX classifier | Archived |
| --- | --- | --- | --- |
| openai/math | [`0a7d702ba75db81ba09de7600adeefcd637588c1`](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1) | Apache-2.0 | No |
| leanprover-community/mathlib4 | [`bcc06535f883616dc5bbe0d6717b96c876d316f6`](https://github.com/leanprover-community/mathlib4/commit/bcc06535f883616dc5bbe0d6717b96c876d316f6) | Apache-2.0 | No |
| leanprover-community/physlib | [`70378f5d7387a7bf5c8251f08e2f8be988fe00a9`](https://github.com/leanprover-community/physlib/commit/70378f5d7387a7bf5c8251f08e2f8be988fe00a9) | Apache-2.0 | No |
| google-deepmind/formal-conjectures | [`dafc97c41c5b3807281840878d096534769e7876`](https://github.com/google-deepmind/formal-conjectures/commit/dafc97c41c5b3807281840878d096534769e7876) | Apache-2.0 | No |
| lecopivo/SciLean | [`95f8119a2884e9c41f82136523bd5568ea7075c5`](https://github.com/lecopivo/SciLean/commit/95f8119a2884e9c41f82136523bd5568ea7075c5) | Apache-2.0 | No |
| leanprover/cslib | [`131fe0f921d4eefd1ba65be460cd4036ded60763`](https://github.com/leanprover/cslib/commit/131fe0f921d4eefd1ba65be460cd4036ded60763) | Apache-2.0 | No |
| leanprover/lean4 | [`253896bd3a512273d1a65f9a2c1e137725feff79`](https://github.com/leanprover/lean4/commit/253896bd3a512273d1a65f9a2c1e137725feff79) | Apache-2.0 | No |
| leanprover/comparator | [`865edc14486c3388e9225daa971da8e157488c3e`](https://github.com/leanprover/comparator/commit/865edc14486c3388e9225daa971da8e157488c3e) | Apache-2.0 | Yes |
| sympy/sympy | [`01b6ebeb449e853b01e3305bb23338dd3511b0ed`](https://github.com/sympy/sympy/commit/01b6ebeb449e853b01e3305bb23338dd3511b0ed) | NOASSERTION | No |
| scipy/scipy | [`0ef9ba99d71aa785e068d870f3a6ff4bbab5e787`](https://github.com/scipy/scipy/commit/0ef9ba99d71aa785e068d870f3a6ff4bbab5e787) | BSD-3-Clause | No |
| sagemath/sage | [`6a8ccf05caaac271b2da4cbd3f5403535e0292e6`](https://github.com/sagemath/sage/commit/6a8ccf05caaac271b2da4cbd3f5403535e0292e6) | NOASSERTION | No |
| networkx/networkx | [`78192bab48d7ddd56da50d5b6e9884c19867cdd5`](https://github.com/networkx/networkx/commit/78192bab48d7ddd56da50d5b6e9884c19867cdd5) | NOASSERTION | No |
| einsteinpy/einsteinpy | [`677dfefd3b9baab7e62245021f38d8717041f45b`](https://github.com/einsteinpy/einsteinpy/commit/677dfefd3b9baab7e62245021f38d8717041f45b) | MIT | No |
| astropy/astropy | [`4570def0d4e09c4e4c54a45de0bc7377e883f17a`](https://github.com/astropy/astropy/commit/4570def0d4e09c4e4c54a45de0bc7377e883f17a) | BSD-3-Clause | No |
| qutip/qutip | [`a4e45100fcbb5dad02dcef09092ec18bdd1c0ea2`](https://github.com/qutip/qutip/commit/a4e45100fcbb5dad02dcef09092ec18bdd1c0ea2) | BSD-3-Clause | No |

- HOLD for item-level rights review: SymPy, SageMath and NetworkX have `NOASSERTION` repository classifiers. This is not a determination of their licenses.
- Archived comparator remains a historical reference.
- All 15 retain the catalogue's reference-only acquisition status. No source or dataset was copied, imported, or executed.
- The six non-GitHub reference resources and the rights of individual manuscripts, proofs, datasets and software files were not revalidated. Their existing terms and revision limitations remain.

## Evidence boundary

The API observations resolve source identity and corroborate current repository-level classifiers, not the license text at an exact commit, component-level rights, an original acquisition date, scientific claim validity, or historical execution. No original catalogue fields, prior pins, or scientific statements were changed. Source revisions are not silently advanced.

Revalidation method: GitHub REST repository metadata and exact commit lookup, comparing returned `full_name`, `license.spdx_id`, `archived`, and commit `sha` against the reviewed catalogue. This is a manual, read-only observation; no network access is added to CI.
