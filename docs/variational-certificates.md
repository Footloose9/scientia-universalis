# Variational principles, conservation and certificates

Four elementary derivations illustrate different mathematical claims about an evolving or optimized system. These are original public teaching examples, not verification of upstream research papers.

## 1. Stationary quadratic energy and network balance

For fixed endpoints l,r and positive resistances a,b, define E(m) = ((l-m)^2/a + (m-r)^2/b)/2. Its derivative is (m-l)/a+(m-r)/b. The unique stationary point is the same middle potential returned by the existing series-network calculation.

At the stationary point m*, E(m*+d)-E(m*) = d^2(1/a+1/b)/2. This proves a strict global minimum for this quadratic, not just a numerical observation. For l=10,r=0,a=2,b=3, the solution is m*=6 and E(m*)=10. This is a Dirichlet functional; physical dissipated power has its own units and factors. Stationarity in a general variational problem does not imply a minimum, especially in mechanics.

## 2. Hamiltonian mechanics and structure-preserving integration

For the normalized oscillator H(q,p)=(q^2+p^2)/2, Hamilton's equations are q'=p, p'=-q. Applying the implicit midpoint rule gives q1-q0=h(p0+p1)/2 and p1-p0=-h(q0+q1)/2. Subtracting the two quadratic energies and substituting these equations shows exact cancellation.

Writing a=h/2, the resulting matrix is [[1-a^2,2a],[-2a,1-a^2]]/(1+a^2). It has determinant one and orthogonal columns of unit length, so it preserves area and quadratic energy, and the step with -h inverts the step with h. For q=1,p=0,h=1, the next state is (3/5,-4/5).

This is a rational numerical map, not the exact continuous oscillator trajectory for arbitrary h. The midpoint rule does not generally conserve a nonquadratic Hamiltonian exactly. Energy conservation and symplectic preservation are different properties.

## 3. Optimization and independently checkable witnesses

Consider maximizing c^T x with Ax <= b and x >= 0. For any y >= 0 with A^T y >= c, weak duality gives c^T x <= y^T Ax <= y^T b. Feasible primal and dual witnesses with equal objective values therefore certify optimality without trusting the algorithm that proposed them.

For A=[[1,1],[1,0]], b=[4,2], c=[3,2], the witnesses x=[2,2] and y=[2,1] give objective value 10 on both sides.

For infeasibility, a witness y >= 0, A^T y >= 0 and b^T y < 0 yields 0 <= y^T Ax <= y^T b < 0, a contradiction. The example x <= 1, -x <= -2 has witness y=[1,1]. These are exact certificates for the stated rational linear problem, not a solver, an integer optimization certificate or a grant of real-world permission. A rejected witness alone does not prove the opposite claim.

## 4. Entropy and reversible versus mixing transformations

For integer counts n_i with positive total N, Shannon entropy is H=log2(N)-(1/N)log2(product of n_i^n_i over positive counts). For equal N, comparing the integer products exactly determines entropy ordering, avoiding floating-point logarithms.

A permutation preserves the count multiset and thus H. Equalizing two counts with even sum increases H strictly if the counts differed, by strict convexity of x log x (continuously extended at zero). The integer-count example (4,0,0,0) -> (1,1,1,1) changes entropy from zero to two bits. Equal totals are essential for this comparison. A many-to-one mixing transformation need not be invertible.

This is entropy of a specified discrete probability distribution. Relating it to thermodynamic entropy requires a physical ensemble, units, assumptions and empirical applicability; no such identification is asserted. Large integer products are not proposed as a general-purpose efficient entropy algorithm.

## Reproduction

Run the existing standard-library suite with python -m unittest discover -s tests -v. The accompanying finite fixtures and negative controls demonstrate the stated computations; the algebraic derivations explain the general identities within their assumptions.
