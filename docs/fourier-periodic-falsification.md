# Fourier periodic falsification ledger

The Fourier connection is deliberately bounded to a four-sample periodic signal over
Gaussian rationals. Its forward transform is unnormalized and its inverse divides
by four. The associated ledger is
`docs/data/fourier_periodic_falsifiers.json`.

The positive case replays the exact four-point transform, inverse, and Parseval
norm relation. The negative controls exercise distinct boundaries:

- linear nonperiodic convolution is not the circular convolution used by the
  theorem;
- omitting inverse normalization breaks the round trip;
- repeated sampling is non-invertible and admits multiple preimages; and
- a transform with the wrong sample cardinality is rejected.

These controls are classified as `outside_premises`. They are boundary checks,
not refutations of the bounded periodic claim. The replay test is
`tests/test_fourier_periodic_falsification_ledger.py`.
