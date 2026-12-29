# Dirichlet minimum falsification ledger

This ledger bounds the claim in the `dirichlet-minimum` connection: with fixed endpoint values and positive constant resistances, the interior balance solution is the unique minimizer of the specified quadratic functional

```
E(m) = ((left - m)^2 / r1 + (m - right)^2 / r2) / 2.
```

For the published fixture `left=10`, `right=0`, `r1=2`, and `r2=3`, the balance solution is `m=6` and `E(m)=10`. For every perturbation `d`,

```
E(m + d) - E(m) = (1/r1 + 1/r2) d^2 / 2 = (5/12)d^2.
```

That exact nonnegative difference establishes a strict minimum within the stated finite model. It does not promote every stationary point in every variational problem to a minimum.

The four refused controls identify the boundaries explicitly:

- zero resistance violates the positive-resistance premise;
- variable endpoints remove the fixed-boundary problem and its uniqueness claim;
- a nonconvex quadratic can have a stationary point that is not a minimum;
- the Dirichlet functional must not be silently identified with an unhalved physical power expression, whose factor and units require their own convention.

The ledger classifies only the bounded mathematical statement. It does not assert a universal physical law or transfer a numerical functional value across incompatible units.
