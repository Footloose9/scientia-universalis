# Hamiltonian midpoint falsification ledger

This ledger bounds the `hamiltonian-midpoint` connection to the normalized quadratic oscillator

```
q' = p,  p' = -q,  H(q,p) = (q^2 + p^2)/2.
```

The implicit midpoint rule produces the rational map

```
R_h = [[1-a^2, 2a], [-2a, 1-a^2]] / (1+a^2),  a=h/2.
```

For rational initial states and steps, the map has determinant one, preserves the stated quadratic energy exactly, and is inverted by replacing (h) with (-h). The published fixture ((q,p,h)=(1,0,1)) maps to ((3/5,-4/5)).

The refused controls mark four distinct boundaries:

- the same midpoint map does not preserve an unrelated nonquadratic Hamiltonian;
- explicit Euler is not the implicit midpoint update and fails the stated invariants;
- applying the same step sign twice is not time reversal;
- unit determinant or area preservation alone does not imply preservation of the quadratic energy.

The ledger therefore supports the finite normalized quadratic claim only. It does not claim exact agreement with the continuous trajectory for arbitrary step size, or exact energy preservation for general Hamiltonians.
