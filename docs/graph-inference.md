# Bounded graph completion

[Graph structural profiles](graph-profiles.md) describe an observed finite graph.
This example adds a separate, exact operation for incomplete observations:
enumerate every simple undirected graph consistent with required and forbidden
edges.

## Semantics

- A required edge is observed present.
- A forbidden edge is observed absent.
- Every other possible edge is unknown.
- The operation enumerates all truth assignments for unknown edges.
- Results are deterministic, normalized edge tuples.
- A unique result means the supplied observations determine one graph within the stated bounds.
- Multiple results preserve ambiguity; they do not justify choosing one hidden topology.
- Contradictory observations raise an error.
- max_nodes and max_candidates are explicit safeguards against unbounded enumeration.

The operation is therefore a bounded consistency computation, not a predictive
model and not proof that any unobserved edge exists. It is suitable for small
structural-discovery fixtures where the complete candidate set must remain
inspectable.

## Reproduce

From the repository root:

    python -m unittest discover -s tests -v

The implementation is in examples/graph_inference.py, with coverage in
tests/test_graph_inference.py.