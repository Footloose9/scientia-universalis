"""Exact finite structural profiles for simple undirected graphs.

These helpers are bounded reference computations, not a general graph library.
They deliberately separate inexpensive structural invariants from a bounded
exact canonical code so matching profiles are not mistaken for isomorphism.
"""

from itertools import permutations


def _validate_node_count(node_count):
    if isinstance(node_count, bool) or not isinstance(node_count, int) or node_count < 0:
        raise ValueError("node_count must be a nonnegative integer")


def _validate_node(value, node_count):
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value < node_count:
        raise ValueError("edge endpoint is outside the node range")


def normalize_simple_graph(node_count, edges):
    """Return sorted undirected edges after strict simple-graph validation."""
    _validate_node_count(node_count)
    normalized = set()
    for edge in edges:
        if len(edge) != 2:
            raise ValueError("simple edges require exactly two endpoints")
        i, j = edge
        _validate_node(i, node_count)
        _validate_node(j, node_count)
        if i == j:
            raise ValueError("self-loops are not simple-graph edges")
        pair = tuple(sorted((i, j)))
        if pair in normalized:
            raise ValueError("duplicate undirected edge")
        normalized.add(pair)
    return tuple(sorted(normalized))


def _adjacency(node_count, edges):
    adjacency = [set() for _ in range(node_count)]
    for i, j in edges:
        adjacency[i].add(j)
        adjacency[j].add(i)
    return adjacency


def _component_sizes(adjacency):
    visited = set()
    sizes = []
    for root in range(len(adjacency)):
        if root in visited:
            continue
        stack = [root]
        visited.add(root)
        size = 0
        while stack:
            node = stack.pop()
            size += 1
            for neighbor in adjacency[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        sizes.append(size)
    return tuple(sorted(sizes, reverse=True))


def _is_bipartite(adjacency):
    colors = {}
    for root in range(len(adjacency)):
        if root in colors:
            continue
        colors[root] = 0
        queue = [root]
        for node in queue:
            for neighbor in adjacency[node]:
                if neighbor not in colors:
                    colors[neighbor] = 1 - colors[node]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[node]:
                    return False
    return True


def _triangle_count(adjacency):
    return sum(
        1
        for i in range(len(adjacency))
        for j in adjacency[i]
        if i < j
        for k in adjacency[i] & adjacency[j]
        if j < k
    )


def graph_profile(node_count, edges):
    """Return exact low-cost invariants for a finite simple undirected graph.

    The profile is a screening descriptor, not a complete isomorphism
    invariant. In particular, equal profiles do not prove that two graphs are
    isomorphic.
    """
    normalized = normalize_simple_graph(node_count, edges)
    adjacency = _adjacency(node_count, normalized)
    components = _component_sizes(adjacency)
    return {
        "node_count": node_count,
        "edge_count": len(normalized),
        "degree_sequence": tuple(sorted((len(row) for row in adjacency), reverse=True)),
        "component_sizes": components,
        "cycle_rank": len(normalized) - node_count + len(components),
        "bipartite": _is_bipartite(adjacency),
        "triangle_count": _triangle_count(adjacency),
    }


def _edge_code(node_count, edges):
    edge_set = set(edges)
    return tuple(
        int((i, j) in edge_set)
        for i in range(node_count)
        for j in range(i + 1, node_count)
    )


def _relabeled_edges(edges, permutation):
    return tuple(
        sorted(
            (
                min(permutation[i], permutation[j]),
                max(permutation[i], permutation[j]),
            )
            for i, j in edges
        )
    )

def canonical_code(node_count, edges, max_nodes=8):
    """Return an exact bounded canonical code under all node relabelings.

    The factorial search is intentional and limits this reference operation to
    small graphs. It is not intended for production-scale graph isomorphism.
    """
    _validate_node_count(node_count)
    if (
        isinstance(max_nodes, bool)
        or not isinstance(max_nodes, int)
        or max_nodes < 0
        or node_count > max_nodes
    ):
        raise ValueError("graph exceeds the bounded canonicalization limit")
    normalized = normalize_simple_graph(node_count, edges)
    best = None
    for permutation in permutations(range(node_count)):
        relabeled = _relabeled_edges(normalized, permutation)
        code = _edge_code(node_count, relabeled)
        if best is None or code < best:
            best = code
    # Include the node count because an empty edge code is valid for both
    # zero-node and one-node graphs.
    return (node_count, best)


def automorphism_count(node_count, edges, max_nodes=8):
    """Count bounded node relabelings that preserve the exact edge set.

    This is the order of the graph's automorphism group for the validated
    representation. The factorial search is intentionally bounded and is a
    symmetry measure, not a substitute for a general graph library.
    """
    _validate_node_count(node_count)
    if (
        isinstance(max_nodes, bool)
        or not isinstance(max_nodes, int)
        or max_nodes < 0
        or node_count > max_nodes
    ):
        raise ValueError("graph exceeds the bounded automorphism limit")
    normalized = normalize_simple_graph(node_count, edges)
    count = 0
    for permutation in permutations(range(node_count)):
        if _relabeled_edges(normalized, permutation) == normalized:
            count += 1
    return count


def isomorphic_simple_graph(
    left_node_count,
    left_edges,
    right_node_count,
    right_edges,
    max_nodes=8,
):
    """Test exact isomorphism for bounded simple undirected graphs."""
    if left_node_count != right_node_count:
        return False
    return canonical_code(left_node_count, left_edges, max_nodes) == canonical_code(
        right_node_count, right_edges, max_nodes
    )
