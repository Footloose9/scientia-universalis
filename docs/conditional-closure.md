# Conditional structural closure

Let U be the finite universe of possible edges, R the observed present edges, F the observed absent edges, and A an explicit predicate on graphs.

The admissible family C consists of edge sets E satisfying R subset E subset U minus F and A(E).

For nonempty C:
- Conditional positive discoveries are intersection(C) minus R.
- Conditional negative discoveries are U minus union(C) minus F.
- Ambiguous edges are union(C) minus intersection(C).

For empty C, report inconsistency; do not use vacuous truth to assert every edge necessary or impossible.

Adding a constraint can only shrink C. If the restricted family remains nonempty, necessary and impossible edge sets can only grow and ambiguity can only shrink. This does not imply increased empirical correctness: a false assumption can exclude the actual graph.

Given supplied ground truth T consistent with observations, false positive claims are positive discoveries outside T; false negative claims are negative discoveries inside T. These count erroneous assertions, not all undiscovered edges. If C is empty, error counts are undefined.

The implementation uses bounded exhaustive enumeration and supports connectedness and acyclicity. A connected acyclic graph is a tree for nonempty vertex sets. The empty graph is treated as disconnected. Bounds apply before conditional filtering.

These are finite reference computations, not a general inference about physical reality. Ground truth is available only for controlled experiments.
