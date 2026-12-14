"""Exact finite examples of conservation, variational minima and certificates."""
from fractions import Fraction as Q
from math import prod
from examples.resistive_network import solve_series


def dirichlet_energy(left, middle, right, r1, r2):
    """Half the quadratic edge energy, not a claim about physical units."""
    l,m,r,a,b = map(Q,(left,middle,right,r1,r2))
    if min(a,b)<=0:
        raise ValueError("Positive resistances required")
    return ((l-m)**2/a+(m-r)**2/b)/2


def minimum_series(left,right,r1,r2):
    flow,middle=solve_series(left,right,r1,r2)
    return middle,dirichlet_energy(left,middle,right,r1,r2)


def oscillator_midpoint(q,p,h):
    """Implicit midpoint for q'=p, p'=-q; normalized unit oscillator."""
    q,p,h=map(Q,(q,p,h))
    a=h/2
    return (((1-a*a)*q+2*a*p)/(1+a*a),
            (-2*a*q+(1-a*a)*p)/(1+a*a))


def rational_problem(A,b,c):
    A=tuple(tuple(map(Q,row)) for row in A)
    b,c=tuple(map(Q,b)),tuple(map(Q,c))
    if not A or not c or len(A)!=len(b) or any(len(row)!=len(c) for row in A):
        raise ValueError("Nonempty rectangular problem with matching dimensions required")
    return A,b,c


def dot(a,b):
    if len(a)!=len(b):
        raise ValueError("Dimension mismatch")
    return sum((u*v for u,v in zip(a,b)),Q(0))


def lp_certificate(A,b,c,x,y):
    """Verify max c*x subject to Ax<=b,x>=0 via min b*y, A^T y>=c,y>=0."""
    A,b,c=rational_problem(A,b,c)
    x,y=tuple(map(Q,x)),tuple(map(Q,y))
    if len(x)!=len(c) or len(y)!=len(b):
        raise ValueError("Witness dimensions do not match")
    primal=all(v>=0 for v in x) and all(dot(row,x)<=v for row,v in zip(A,b))
    dual=all(v>=0 for v in y) and all(dot(col,y)>=v for col,v in zip(zip(*A),c))
    lower,upper=dot(c,x),dot(b,y)
    return {"primal_feasible":primal,"dual_feasible":dual,
            "primal_value":lower,"dual_value":upper,
            "certified_optimal":primal and dual and lower==upper}


def infeasibility_certificate(A,b,y):
    """For Ax<=b,x>=0, y>=0,A^T y>=0,b*y<0 proves infeasibility."""
    A=tuple(tuple(row) for row in A)
    if not A or not A[0]:
        raise ValueError("Nonempty constraint matrix required")
    A,b,_=rational_problem(A,b,[0]*len(A[0]))
    y=tuple(map(Q,y))
    if len(y)!=len(b):
        raise ValueError("Witness dimensions do not match")
    return all(v>=0 for v in y) and all(dot(col,y)>=0 for col in zip(*A)) and dot(b,y)<0


def entropy_product(counts):
    """H=log2(N)-log2(product n_i**n_i)/N for empirical probabilities n_i/N."""
    counts=tuple(counts)
    if not counts or any(type(n) is not int or n<0 for n in counts) or not sum(counts):
        raise ValueError("Nonnegative integer counts with positive total required")
    return prod(n**n for n in counts if n)


def compare_entropy(before,after):
    """Return +1 for entropy increase, 0 for equality, -1 for decrease, exactly."""
    before,after=tuple(before),tuple(after)
    a,b=entropy_product(before),entropy_product(after)
    if sum(before)!=sum(after):
        raise ValueError("Equal totals required for this integer comparison")
    return (a>b)-(a<b)
