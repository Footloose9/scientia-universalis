# Coordinate-Hamiltonian and LP transport family ledgers — R002

These ledgers generalize two R001 connections over bounded exact-rational
families. The R001 single-fixture ledgers remain unchanged and remain the
promotion records for their respective connections.

## Coordinate-Hamiltonian family

The verifier enumerates every 2x2 integer basis with entries in {-1,0,1} and
nonzero determinant, every two-dimensional state over {-1,0,1}, and four
midpoint steps. This produces 48 × 9 × 4 = **1,728 accepted fixtures**.
Each fixture checks preservation of the transformed quadratic energy and replay
through the inverse coordinate map.

Four controls refuse singular bases, one-sided state/map changes, ordinary
Euclidean norm substitution, and a metric left untransformed after a shear.

## LP certificate-transport family

The verifier starts with the exact certified problem
A = [[1,1],[1,0]], b = [4,2], c = [3,2], x = [2,2], y = [2,1].
It varies positive row scalings, a positive problem multiplier, and positive
variable substitutions. The resulting 9 × 3 × 9 = **243 accepted fixtures**
must preserve primal feasibility, dual feasibility, equal certificate values,
and certification.

Four controls refuse negative or zero scales, dimension mismatch, and an
uncertified original primal witness.

The executable verifier is tests/test_coordinate_transport_family_r002.py.
These bounded counts do not extend either claim beyond the recorded premises.
