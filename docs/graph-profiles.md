# Bounded graph structural profiles

This increment adds a small exact reference capability for finite simple undirected graphs. It is designed for structural discovery and evidence qualification, not as a replacement for a graph library or a theorem prover.

## Two levels of evidence

The graph profile reports:

- node and edge counts;
- descending degree sequence;
- connected-component sizes;
- cycle rank, computed as edges minus nodes plus components;
- bipartiteness; and
- triangle count.

These are useful screening invariants. Equal profiles do not prove graph isomorphism, because non-isomorphic graphs can share those values.

The canonical code is a separate bounded operation. It enumerates every node relabeling and chooses the lexicographically smallest adjacency bit string, paired with the node count so edgeless graphs of different sizes remain distinct. For graphs within the default eight-node limit, equal canonical codes are an exact isomorphism test for the validated graph representation.

The bounded permutation space can also count automorphisms: relabelings that preserve the exact edge set. This gives a reproducible symmetry measure (for example, a four-node path has two automorphisms and a four-node cycle has eight) without treating symmetry as a proof of identity. It uses the same factorial limit as canonicalization and is therefore a small-graph reference computation.

## Boundaries

The implementation accepts only finite simple undirected graphs:

- self-loops, duplicate edges and out-of-range endpoints are rejected;
- edge weights, parallel edges and directed edges are outside this increment;
- canonicalization is factorial and intentionally bounded;
- a profile match remains a candidate structural equivalence, not proof of identity;
- the operation does not infer missing edges or discover a unique hidden topology from partial observations.

The tests use exact finite fixtures and relabeled counterexamples.

## Concrete falsifier

Two six-node trees provide an adversarial profile collision. Their screening profiles are identical: degree sequence (3, 2, 2, 1, 1, 1), one connected component, cycle rank 0, bipartite true, and zero triangles. Their bounded canonical codes differ, and the exact isomorphism check rejects them as non-isomorphic. This is a finite counterexample to treating profile equality as topology identity; the regression is preserved in tests/test_graph_profiles.py.
 Existing graph-diffusion code remains separate because it carries weighted dynamical assumptions that this structural descriptor does not share.
