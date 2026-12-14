import itertools
import unittest
from fractions import Fraction as Q
from examples.graph_diffusion import step
from examples.structural_invariants import (
    fourier4, circular_convolution4, norm2, mul, matmul,
    change_bilinear_basis, bilinear, parity_relations, project,
)


class StructuralTests(unittest.TestCase):
    def test_fourier_exact(self):
        for x in itertools.product(range(-1,2),repeat=4):
            a=tuple((Q(v),Q(0)) for v in x)
            A=fourier4(a)
            self.assertEqual(fourier4(A,inverse=True),a)
            self.assertEqual(norm2(A),4*norm2(a))
        a=((Q(1,2),Q(1,3)),(0,1),(2,-3),(0,0))
        self.assertEqual(fourier4(fourier4(a),inverse=True),a)
        self.assertEqual(norm2(fourier4(a)),4*norm2(a))

    def test_convolution(self):
        signals=[tuple((v,0) for v in x)
                 for x in itertools.product((0,1),repeat=4)]
        for a,b in itertools.product(signals,repeat=2):
            self.assertEqual(fourier4(circular_convolution4(a,b)),
                tuple(mul(x,y) for x,y in zip(fourier4(a),fourier4(b))))

    def test_symmetry_equivariance(self):
        edges=[(0,1,1),(1,2,2)]
        for x in itertools.product(range(-1,2),repeat=3):
            y=step(x,edges,Q(1,4))
            for p in itertools.permutations(range(3)):
                inv={old:new for new,old in enumerate(p)}
                e=[(inv[i],inv[j],w) for i,j,w in edges]
                self.assertEqual(step([x[i] for i in p],e,Q(1,4)),
                                 tuple(y[i] for i in p))

    def test_bilinear_coordinate_invariance(self):
        G=((2,1),(1,3))
        for a,b,c,d in itertools.product((-1,0,1),repeat=4):
            if a*d-b*c==0:
                continue
            P=((a,b),(c,d))
            H=change_bilinear_basis(G,P)
            for u,v in itertools.product(itertools.product((-1,0,1),repeat=2),repeat=2):
                x=tuple(row[0] for row in matmul(P,tuple((t,) for t in u)))
                y=tuple(row[0] for row in matmul(P,tuple((t,) for t in v)))
                self.assertEqual(bilinear(G,x,y),bilinear(H,u,v))

    def test_projection_counterexample(self):
        full,even=parity_relations()
        self.assertEqual((len(full),len(even)),(8,4))
        for k in (1,2):
            for I in itertools.combinations(range(3),k):
                self.assertEqual(project(full,I),project(even,I))
                for value in project(full,I):
                    self.assertEqual(Q(sum(tuple(x[i] for i in I)==value for x in full),len(full)),
                        Q(sum(tuple(x[i] for i in I)==value for x in even),len(even)))
        self.assertNotEqual(project(full,(0,1,2)),project(even,(0,1,2)))

    def test_invalid_domains(self):
        with self.assertRaises(ValueError):
            change_bilinear_basis(((1,0),(0,1)),((1,2),(2,4)))
        with self.assertRaises(ValueError):
            fourier4([(1,0)])
