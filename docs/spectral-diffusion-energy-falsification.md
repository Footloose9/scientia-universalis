# Spectral diffusion energy falsification ledger

This ledger bounds the `spectral-diffusion-energy` connection to a unit-weight four-cycle with rational real states and an explicit step (0 le h le 1/2).

The cycle Laplacian has Fourier eigenvalues (0,2,4,2). Consequently, the four DFT modes are multiplied by

```
1, 1 - 2h, 1 - 4h, 1 - 2h.
```

For the published fixture ((4,0,0,0)) with (h=1/4), the direct and spectral updates both equal ((2,1,0,1)); the cycle Dirichlet energy falls from 16 to 2 while the total remains 4.

The five refused controls identify the boundaries:

- a step below zero or above (1/2) is outside the admissible explicit-update domain;
- changing unit weights invalidates the stated four-cycle spectrum;
- at (h=1/2), the alternating mode flips sign without energy decay, so nonincrease is not strict decrease;
- omitting the inverse DFT factor (1/4) breaks the direct/spectral equality and mass scale.

This ledger does not claim that arbitrary graphs have this Fourier basis, that energy always decays strictly, or that a spectral representation substitutes for the specified physical model.
