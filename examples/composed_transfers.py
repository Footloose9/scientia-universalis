"""Compose existing exact finite computations, with stated domains."""
from fractions import Fraction as Q
from math import lcm
from examples.graph_diffusion import step
from examples.structural_invariants import fourier4, mul, matmul, change_bilinear_basis, bilinear
from examples.variational_certificates import oscillator_midpoint, lp_certificate, compare_entropy

CYCLE = ((0,1,1),(1,2,1),(2,3,1),(3,0,1))


def cycle_energy(values):
    x=tuple(map(Q,values))
    if len(x)!=4:
        raise ValueError("Four vertices required")
    return sum((x[i]-x[j])**2 for i,j,w in CYCLE)/2


def spectral_cycle_step(values,h):
    """Four-cycle diffusion via DFT diagonalization, same domain as step."""
    x=tuple(map(Q,values))
    h=Q(h)
    if len(x)!=4 or not 0<=h<=Q(1,2):
        raise ValueError("Four-cycle and admissible step required")
    X=fourier4([(v,0) for v in x])
    weights=(1,1-2*h,1-4*h,1-2*h)
    y=fourier4([mul(v,(w,0)) for v,w in zip(X,weights)],inverse=True)
    if any(b for a,b in y):
        raise ArithmeticError("Real input must have real output")
    return tuple(a for a,b in y)


def diffusion_entropy(values,edges,h):
    """Nonnegative rational mass, same sum; compare using common denominator."""
    x=tuple(map(Q,values))
    if not x or any(v<0 for v in x) or sum(x)<=0:
        raise ValueError("Positive total nonnegative mass required")
    y=step(x,edges,h)
    if any(v<0 for v in y) or sum(x)!=sum(y):
        raise ArithmeticError("Mass invariants violated")
    scale=lcm(*(v.denominator for v in (*x,*y)))
    a=tuple(int(v*scale) for v in x)
    b=tuple(int(v*scale) for v in y)
    return y,compare_entropy(a,b)


def inverse2(P):
    a,b=P[0];c,d=P[1]
    det=a*d-b*c
    if not det:
        raise ValueError("Invertible basis required")
    return ((d/det,-b/det),(-c/det,a/det))


def apply2(P,u):
    return tuple(row[0] for row in matmul(P,tuple((v,) for v in u)))


def oscillator_in_basis(u,P,h):
    """Conjugate the existing midpoint map by an invertible rational basis."""
    P=tuple(tuple(map(Q,row)) for row in P)
    if len(P)!=2 or any(len(row)!=2 for row in P):
        raise ValueError("Two-dimensional basis required")
    G=change_bilinear_basis(((1,0),(0,1)),P)
    x=apply2(P,u)
    y=oscillator_midpoint(*x,h)
    v=apply2(inverse2(P),y)
    return v,bilinear(G,u,u)/2,bilinear(G,v,v)/2


def transport_lp(A,b,c,x,y,scales):
    """Positive diagonal substitution x=D z; reuse existing witness checker."""
    scales=tuple(map(Q,scales))
    x,c=tuple(map(Q,x)),tuple(map(Q,c))
    if not scales or len(scales)!=len(x) or len(c)!=len(x) or any(s<=0 for s in scales):
        raise ValueError("Positive diagonal scale for every variable required")
    A=tuple(tuple(map(Q,row)) for row in A)
    b,y=tuple(map(Q,b)),tuple(map(Q,y))
    original=lp_certificate(A,b,c,x,y)
    z=tuple(v/s for v,s in zip(x,scales))
    AD=tuple(tuple(v*s for v,s in zip(row,scales)) for row in A)
    Dc=tuple(v*s for v,s in zip(c,scales))
    return z,original,lp_certificate(AD,b,Dc,z,y)
