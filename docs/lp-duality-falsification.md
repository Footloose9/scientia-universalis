# LP duality falsification ledger

This ledger bounds the `lp-duality` connection to exact rational linear certificates.

For the primal problem

```
maximize c^T x subject to A x <= b, x >= 0,
```

a nonnegative dual witness (y) with (A^T y ge c) gives an upper bound (c^T x le b^T y). When the proposed primal and dual witnesses are both feasible and their objective values are equal, the common value is certified optimal without trusting the procedure that proposed them.

The accepted fixture uses (A=[[1,1],[1,0]]), (b=[4,2]), (c=[3,2]), (x=[2,2]), and (y=[2,1]), giving the common value 10. The same accepted record also replays a Farkas-style infeasibility witness for (x le 1) and (-x le -2).

The four refused controls make the boundaries explicit:

- an infeasible primal witness cannot certify optimality;
- an infeasible dual witness cannot provide a valid upper bound;
- feasible witnesses with unequal objective values do not certify optimality;
- a rational certificate does not silently become an integer-programming certificate.

The ledger is therefore a bounded certificate verifier, not a general LP solver, complexity result, integer optimizer, or real-world permission grant. A rejected witness does not by itself prove the opposite claim.
