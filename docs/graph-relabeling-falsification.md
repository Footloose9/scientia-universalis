# Graph-relabeling falsification ledger

This ledger is tied to the bounded `graph-relabeling` connection. It contains one exact equivariant replay and four premise-boundary controls.

The positive case permutes state, vertex labels, and weighted edges consistently. The boundary controls deliberately permute only the state, change an edge weight, use a non-bijection, or apply a vertex mapping inconsistent with the state. These are classified as `outside_premises`; they do not refute the bounded equivariance claim.

All controls are replayed by `tests/test_graph_relabeling_falsification_ledger.py`. The result is permutation equivariance of the finite graph update, not a general physical symmetry or Noether theorem.
