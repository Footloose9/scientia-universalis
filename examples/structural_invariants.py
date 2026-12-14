"""Small exact reference computations, not general scientific solvers."""
from fractions import Fraction as Q
from itertools import product

# Gaussian rational arithmetic on pairs (real, imaginary).
def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def fourier4(values, inverse=False):
    """Unnormalized forward DFT; inverse uses 1/4, exact on Q(i)."""
    x = tuple((Q(a), Q(b)) for a,b in values)
    if len(x) != 4:
        raise ValueError("Exactly four complex samples required")
    roots = [(1,0),(0,-1),(-1,0),(0,1)]
    out = []
    for k in range(4):
        y = (Q(0), Q(0))
        for j, v in enumerate(x):
            y = add(y, mul(v, roots[((-1 if inverse else 1)*j*k)%4]))
        out.append(tuple(t/4 for t in y) if inverse else y)
    return tuple(out)


def circular_convolution4(a, b):
    a, b = tuple(a), tuple(b)
    if len(a) != 4 or len(b) != 4:
        raise ValueError("Exactly four samples per signal required")
    return tuple(
        tuple(sum(mul(a[j], b[(k-j)%4])[c] for j in range(4))
              for c in range(2)) for k in range(4))


def norm2(values):
    return sum(Q(a)**2+Q(b)**2 for a,b in values)


def matmul(a, b):
    """Rectangular matrices over rational numbers."""
    a,b = tuple(tuple(map(Q,r)) for r in a),tuple(tuple(map(Q,r)) for r in b)
    if not a or not b or not a[0] or not b[0]:
        raise ValueError("Nonempty matrices required")
    if any(len(r)!=len(a[0]) for r in a) or any(len(r)!=len(b[0]) for r in b):
        raise ValueError("Ragged matrix")
    if len(a[0])!=len(b):
        raise ValueError("Incompatible dimensions")
    return tuple(tuple(sum(u*v for u,v in zip(row,col)) for col in zip(*b))
                 for row in a)


def transpose(a):
    return tuple(zip(*a))


def change_bilinear_basis(g, p):
    """Bilinear form G under x = P u; restrict to invertible 2x2 P."""
    g,p = tuple(tuple(map(Q,r)) for r in g),tuple(tuple(map(Q,r)) for r in p)
    if len(g)!=2 or len(p)!=2 or any(len(r)!=2 for r in (*g,*p)):
        raise ValueError("Two-dimensional example")
    if p[0][0]*p[1][1]-p[0][1]*p[1][0]==0:
        raise ValueError("Singular basis change")
    return matmul(matmul(transpose(p),g),p)


def bilinear(g, x, y):
    return matmul(matmul((x,),g),transpose((y,)))[0][0]


def parity_relations():
    """Full binary cube and even-parity subspace; uniform samples if used."""
    full = set(product((0,1),repeat=3))
    return full, {row for row in full if sum(row)%2==0}


def project(rows, coordinates):
    return {tuple(row[i] for i in coordinates) for row in rows}
