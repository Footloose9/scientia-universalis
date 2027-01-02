# Graph-diffusion falsification ledger

This ledger is tied to the bounded `graph-diffusion-consensus` connection. It contains one in-scope exact rational fixture and five boundary controls.

The positive case uses the implementation's stated premises: undirected symmetric positive weights, no source or sink, equal normalized capacities, and an explicit Euler step within the convex-combination bound.

The negative controls deliberately violate one premise at a time. They are classified as `outside_premises`, not as refutations of the bounded claim. A control that changes the unweighted sum demonstrates why the omitted premise matters; it does not establish that the underlying physical or directed model is invalid.

All controls are replayed by `tests/test_graph_diffusion_falsification_ledger.py`. The production example remains deliberately narrow and does not accept directed edges, source terms, capacity vectors, or negative steps as inputs.
