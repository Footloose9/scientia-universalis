"""Exact finite illustration of graph diffusion and linear consensus."""
from fractions import Fraction


def step(values, edges, dt):
    """Undirected positive weights; explicit Euler step, not arbitrary-time flow."""
    x = tuple(map(Fraction, values))
    dt = Fraction(dt)
    if not x or dt < 0:
        raise ValueError("Nonempty state and nonnegative step required")
    rates = [Fraction(0) for _ in x]
    degree = [Fraction(0) for _ in x]
    for i, j, w in edges:
        w = Fraction(w)
        if not (0 <= i < len(x) and 0 <= j < len(x)) or i == j or w <= 0:
            raise ValueError("Invalid undirected edge")
        flux = w * (x[j] - x[i])
        rates[i] += flux
        rates[j] -= flux
        degree[i] += w
        degree[j] += w
    if dt * max(degree) > 1:
        raise ValueError("Step exceeds convex-combination bound")
    return tuple(v + dt * r for v, r in zip(x, rates))


if __name__ == "__main__":
    print(step([10, 0, 0], [(0, 1, 1), (1, 2, 1)], Fraction(1, 4)))
