"""Exact arithmetic for an illustrative two-edge network."""
from fractions import Fraction


def solve_series(left, right, r1, r2):
    left, right, r1, r2 = map(Fraction, (left, right, r1, r2))
    if r1 <= 0 or r2 <= 0:
        raise ValueError("Both resistances must be positive")
    flow = (left - right) / (r1 + r2)
    return flow, left - flow * r1


if __name__ == "__main__":
    flow, middle = solve_series(310, 300, 2, 3)
    print("Exact flow:", flow)
    print("Exact middle potential:", middle)
    print("Numerical structure transfers; physical units do not.")
