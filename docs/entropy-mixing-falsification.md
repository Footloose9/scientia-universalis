# Entropy mixing falsification ledger

This ledger bounds the `entropy-mixing` connection to normalized discrete distributions represented by nonnegative integer counts with equal positive total (N).

For counts (n_i), the empirical Shannon entropy is

```
H = log2(N) - log2(product(n_i ^ n_i)) / N,
```

with zero counts omitted from the product. At fixed (N), exact comparison of the integer products determines the entropy ordering without floating-point logarithms.

The accepted fixture compares ((4,0,0,0)) with its permutation and with the equalized state ((1,1,1,1)). Permutation leaves entropy unchanged; equalizing the unequal pair increases entropy from 0 to 2 bits.

The four refused controls identify the boundaries:

- unequal totals invalidate the fixed-total comparison;
- negative or noninteger counts are outside the count representation;
- an odd pair total has no admissible integer average;
- an entropy increase does not imply that a many-to-one mixing transformation is reversible.

This is a finite exact comparison for a specified discrete probability distribution. It does not claim a general efficient entropy algorithm, identify Shannon entropy with thermodynamic entropy, or infer physical behavior without an ensemble, units, and applicability assumptions.
