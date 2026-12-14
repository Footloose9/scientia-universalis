# Composing scientific relationships

An exact transfer is valid only for its declared observables and premises. If a map f transfers one structure into another and a map g transfers the intermediate structure again, composition g(f(x)) is justified only where the output of f lies in the domain of g and the required identities hold. Equality of one observable is not universal equivalence. These four examples reuse the existing public mathematical functions; dependency links refer to supporting atlas records, not new general proof certificates.

## 1. Graph diffusion, Fourier modes and energy

On the four-cycle with unit edge weights, the weighted graph Laplacian is circulant: (Lx)_j = 2x_j - x_(j-1) - x_(j+1). The four-point Fourier transform diagonalizes L, with eigenvalues 0,2,4,2. Therefore the explicit step I-hL multiplies these modes by 1,1-2h,1-4h,1-2h. For 0 <= h <= 1/2 these multipliers have absolute value at most one. The zero mode is preserved, and the quadratic Dirichlet functional E=x^T L x/2 cannot increase because each spectral contribution is multiplied by the squared multiplier. The existing graph update and Fourier code compute identical rational states.

At h=1/2, the alternating mode changes sign with no attenuation. Nonincreasing energy therefore does not imply strict decrease or convergence. Arbitrary graphs need not be diagonalized by the four-point DFT.

## 2. Conservation and information mixing

For symmetric positive weights and admissible explicit step, the diffusion matrix is doubly stochastic. On nonnegative rational masses with positive total, divide by that total to obtain a probability distribution. The same matrix acts on probabilities. Concavity of -p log2(p) and the row and column sum identities imply nondecreasing Shannon entropy. The existing integer-count entropy comparison is applicable after using a common denominator for both mass vectors; no logarithm approximation is needed for ordering.

For initial mass (4,0,0,0) on the four-cycle and h=1/4, the result is (2,1,0,1), with unchanged total and entropy rising from zero to 1.5 bits. Signed states are allowed in graph diffusion but are outside this entropy interpretation. Conservation alone does not establish entropy increase.

## 3. Coordinate transformations and Hamiltonian invariance

Let x=P u, with rational invertible P, and let R_h be the normalized oscillator midpoint map. The new-coordinate step is P inverse R_h P. The energy metric becomes G=P^T P. Since R_h^T R_h=I, the transformed step preserves u^T G u/2. Replacing h with -h inverts the step. Consecutive basis changes P and Q act by the product P Q; the form transforms consistently as Q^T P^T G P Q.

For P=diag(2,1), u=(1,0), h=1, the next coordinate vector is (3/5,-8/5). Its ordinary Euclidean squared norm is not one, but its transformed quadratic energy is still two. This is a concrete failure of transferring an untransformed observable. The midpoint step is not an exact continuous-time trajectory.

## 4. Transporting optimization certificates

For the existing rational linear maximization problem, substitute x=D z with positive diagonal D. Then Ax<=b becomes AD z<=b, z>=0 is equivalent to x>=0, and c^T x=(Dc)^T z. A dual witness y stays unchanged: (AD)^T y>=Dc is equivalent to A^T y>=c because D is positive diagonal. Primal and dual feasibility, objectives and the optimality certificate therefore agree under this substitution. Two positive diagonal substitutions compose by multiplying their scales.

For the example with optimum x=(2,2), objective 10, D=diag(2,1/2) gives z=(1,4) and the same dual witness (2,1). Negative or singular diagonal scales do not preserve the stated nonnegative domain. The example does not justify arbitrary coordinate changes of inequalities or integer optimization.

## Reproduction and boundaries

Run the existing unittest suite. These are exact finite demonstrations and elementary derivations. They do not verify the advanced research manuscripts in the external catalogue, assert new scientific discoveries, or establish physical applicability without the appropriate model and evidence.
