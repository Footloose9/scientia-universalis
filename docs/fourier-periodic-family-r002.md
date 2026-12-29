# Fourier periodic family R002

This family expands the bounded `fourier-periodic-systems` claim over 881
exact Gaussian-rational fixtures.

The first accepted family exhausts all (5^4 = 625) four-sample real integer
signals with values from -2 through 2. Every exact four-point DFT round-trips
through the inverse normalized by one fourth, and every signal satisfies the
Parseval scaling relation `||F(x)||^2 = 4||x||^2).

The second accepted family exhausts all (16^2 = 256) ordered pairs of binary
four-sample signals. For every pair, the DFT of the circular convolution equals
componentwise multiplication of the two DFTs.

The four R001 boundary controls remain explicit and refused: linear
nonperiodic convolution, missing inverse normalization, noninvertible sampling,
and wrong sample cardinality. These are premise violations, not refutations of
the bounded periodic claim.
