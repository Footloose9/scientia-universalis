# Graph falsification ledger — R001

**Status:** finite, exact, synthetic regression fixture; not a topology-discovery claim.

This ledger makes Scientia's negative controls durable and machine-readable. It records four bounded cases that are useful to the federated repositories: a screening-profile collision, an ambiguous partial graph, a contradictory observation, and an explicit completion-space bound.

## Why this matters

The atlas already distinguishes profile screening, exact canonicalization, and partial completion. This ledger gives those distinctions a stable artifact that can be replayed by repository tests or referenced by other federation members without importing private architecture or treating a model suggestion as evidence.

| Case | Failure or boundary | Required disposition |
| --- | --- | --- |
| C01 | Equal profile invariants for non-isomorphic graphs | Preserve profile match but reject isomorphism |
| C02 | Unobserved edges remain unconstrained | Preserve all four completions as ambiguous |
| C03 | Required and forbidden edge overlap | Refuse as contradictory; do not repair silently |
| C04 | Candidate space exceeds declared bound | Refuse bounded computation; do not sample silently |

## Evidence discipline

Every case records an evidence class, exact inputs, expected output, counter-evidence, limitations and review status. The graphs are PUBLIC_ORIGINAL synthetic data. `finite_computation` means the declared implementation produces the result under the stated finite inputs; it does not mean the result is an empirical observation, formal theorem about all graphs, or evidence that an unobserved topology exists.

Case C01 is the important adversarial control: two six-node trees share degree sequence, connected-component size, cycle rank, bipartiteness and triangle count, but their canonical codes differ and exact isomorphism rejects them. Equal screening profiles are therefore a candidate filter, never an identity proof.

## Reproduction

From the repository root:

    python -m unittest discover -s tests -p 'test_graph_falsification_ledger.py' -v

The machine-readable source is [graph_falsifiers.json](data/graph_falsifiers.json). The test replays each case through the existing bounded algorithms in `examples/graph_profiles.py` and `examples/graph_inference.py`.

## Federation boundary

This artifact is deliberately dependency-free. A federation consumer may copy or reference its exact revision after rights and scope review, but no repository should silently elevate a synthetic negative control into a real scientific claim. Any derived result must preserve the case identifier, implementation revision, expected disposition and limitations.
