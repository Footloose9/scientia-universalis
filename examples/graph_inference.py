"""Bounded exact completion of partially observed simple graphs.

The functions in this module enumerate all finite simple undirected graphs
consistent with required and forbidden edges. They are reference computations,
not a claim that an unobserved edge exists.
"""

from itertools import combinations

from .graph_profiles import normalize_simple_graph


def _validate_bound(name, value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{name} must be a nonnegative integer")


def _validate_candidate_bound(max_candidates):
    if (
        isinstance(max_candidates, bool)
        or not isinstance(max_candidates, int)
        or max_candidates < 1
    ):
        raise ValueError("max_candidates must be a positive integer")


def _all_edges(node_count):
    return tuple(
        (i, j)
        for i in range(node_count)
        for j in range(i + 1, node_count)
    )


def enumerate_graph_completions(
    node_count,
    required_edges=(),
    forbidden_edges=(),
    *,
    max_nodes=6,
    max_candidates=1024,
):
    """Return every bounded simple-graph completion consistent with observations.

    required_edges are observed present edges. forbidden_edges are observed
    absent edges. Every other possible edge is unknown and is enumerated as
    present or absent. Results are normalized and sorted deterministically.
    No sampling or heuristic inference is performed.

    A ValueError is raised for invalid observations, graphs above max_nodes, or
    a completion space larger than max_candidates.
    """
    if isinstance(node_count, bool) or not isinstance(node_count, int) or node_count < 0:
        raise ValueError("node_count must be a nonnegative integer")
    _validate_bound("max_nodes", max_nodes)
    _validate_candidate_bound(max_candidates)
    if node_count > max_nodes:
        raise ValueError("graph exceeds the bounded completion limit")

    required = normalize_simple_graph(node_count, required_edges)
    forbidden = normalize_simple_graph(node_count, forbidden_edges)
    required_set = set(required)
    forbidden_set = set(forbidden)
    overlap = required_set & forbidden_set
    if overlap:
        raise ValueError("an edge cannot be both required and forbidden")

    unknown = tuple(
        edge
        for edge in _all_edges(node_count)
        if edge not in required_set and edge not in forbidden_set
    )
    candidate_count = 1 << len(unknown)
    if candidate_count > max_candidates:
        raise ValueError(
            "completion space exceeds max_candidates "
            f"({candidate_count} > {max_candidates})"
        )

    candidates = []
    for selected_count in range(len(unknown) + 1):
        for selected in combinations(unknown, selected_count):
            candidates.append(tuple(sorted(required_set | set(selected))))
    return tuple(sorted(candidates))


def classify_partial_graph(
    node_count,
    required_edges=(),
    forbidden_edges=(),
    *,
    max_nodes=6,
    max_candidates=1024,
):
    """Classify a bounded partial graph by its exact completion count.

    status is unique when observations determine one completion and ambiguous
    when multiple completions remain. Contradictory or invalid observations
    raise ValueError rather than being silently repaired.
    """
    required = normalize_simple_graph(node_count, required_edges)
    forbidden = normalize_simple_graph(node_count, forbidden_edges)
    candidates = enumerate_graph_completions(
        node_count,
        required,
        forbidden,
        max_nodes=max_nodes,
        max_candidates=max_candidates,
    )
    return {
        "node_count": node_count,
        "required_edges": required,
        "forbidden_edges": forbidden,
        "candidate_count": len(candidates),
        "status": "unique" if len(candidates) == 1 else "ambiguous",
        "candidates": candidates,
    }