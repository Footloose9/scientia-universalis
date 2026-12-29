# Graph-Relabeling Family R002

This ledger generalizes the R001 graph-relabeling equivariance claim without changing the original five-case ledger.

## Accepted family

The family enumerates every nonempty simple graph on three labeled vertices, assigning each included edge a positive weight of 1 or 2. It combines those 26 weighted graphs with all 27 state vectors over {-1, 0, 1}, all six vertex bijections, and admissible steps 1/8 and 1/4.

That produces 26 x 27 x 6 x 2 = 8,424 accepted fixtures. State, vertex labels, and weighted edges are transformed by the same permutation, and the exact diffusion update is required to commute with that relabeling.

## Refused boundary controls

Four controls remain explicitly outside the premises:

1. state-only permutation;
2. changed edge weight;
3. non-bijective vertex mapping;
4. edge mapping inconsistent with the state.

These controls are refused as promotions and are not treated as disproofs of the bounded equivariance claim.

## Evidence

- Data ledger: docs/data/graph_relabeling_family_r002.json
- Test: tests/test_graph_relabeling_family_r002.py
- Parent R001 ledger: docs/data/graph_relabeling_falsifiers.json
