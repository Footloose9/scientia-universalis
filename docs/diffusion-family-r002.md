# Diffusion foundation family ledger — R002

This ledger generalizes the three foundational R001 connections over a bounded,
exact-rational fixture family. It does not replace or rewrite any R001 ledger.
The R001 ledgers remain the single-connection promotion records; this file is a
family-level research ledger that tests whether their stated invariants survive
parameter variation.

## Accepted family scope

- Graph diffusion: 26 nonzero length-three path states over {0,1,2} × 2
  positive edge-weight choices × 3 admissible steps = **156 fixtures**.
- Spectral diffusion: 81 length-four cycle states over {-1,0,1} × 4 stated
  steps = **324 fixtures**.
- Conserved-mass entropy is exercised in the graph family through the same
  156 nonzero nonnegative path fixtures.

The verifier uses exact rational arithmetic and checks mass preservation,
nonnegative output, entropy non-decrease, agreement between the spectral and
direct operators, and cycle-energy non-increase.

## Refused boundary controls

| ID | Boundary | Expected result |
| --- | --- | --- |
| DF-R002-N01 | Explicit-Euler step outside the convex-combination bound | Refused |
| DF-R002-N02 | Signed state supplied to the nonnegative-mass entropy composition | Refused |
| DF-R002-N03 | Unit-weight spectral claim applied after changing cycle weights | Refused |
| DF-R002-N04 | Strict energy decay claimed at the non-strict alternating-mode endpoint | Refused |

The executable ledger test is tests/test_diffusion_family_r002.py. A passing
test establishes only the bounded family recorded here; it does not extend the
claims beyond the stated parameter domain.
