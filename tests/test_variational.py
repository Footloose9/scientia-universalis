import itertools
import json
import unittest
from pathlib import Path
from fractions import Fraction as Q
from examples.variational_certificates import (
    dirichlet_energy, minimum_series, oscillator_midpoint,
    lp_certificate, infeasibility_certificate, compare_entropy,
)


class VariationalTests(unittest.TestCase):
    def test_quadratic_minimum(self):
        for l,r in itertools.product(range(-2,3),repeat=2):
            for a,b in itertools.product(range(1,4),repeat=2):
                m,e=minimum_series(l,r,a,b)
                self.assertEqual((m-l)/a+(m-r)/b,0)
                for delta in (-2,-1,0,1,2):
                    self.assertEqual(dirichlet_energy(l,m+delta,r,a,b)-e,
                                     Q(delta*delta,2)*(Q(1,a)+Q(1,b)))

    def test_oscillator(self):
        for q,p in itertools.product(range(-3,4),repeat=2):
            for h in (Q(0),Q(1,4),Q(1),Q(2),Q(-1,3)):
                x,y=oscillator_midpoint(q,p,h)
                self.assertEqual(x*x+y*y,q*q+p*p)
                self.assertEqual(x-q,h*(p+y)/2)
                self.assertEqual(y-p,-h*(q+x)/2)
                self.assertEqual(oscillator_midpoint(x,y,-h),(q,p))
        for h in (Q(0),Q(1,4),Q(1),Q(2),Q(-1,3)):
            a,c=oscillator_midpoint(1,0,h)
            b,d=oscillator_midpoint(0,1,h)
            self.assertEqual(a*d-b*c,1)

    def test_lp_certificates(self):
        # Positive objective, upper-bound box. Exact witnesses plus negative controls.
        for u,v,c,d in itertools.product(range(1,4),repeat=4):
            A=((1,0),(0,1)); b=(u,v); objective=(c,d)
            result=lp_certificate(A,b,objective,(u,v),(c,d))
            self.assertTrue(result["certified_optimal"])
            self.assertFalse(lp_certificate(A,b,objective,(u-1,v),(c,d))["certified_optimal"])
            self.assertFalse(lp_certificate(A,b,objective,(u+1,v),(c,d))["certified_optimal"])
            self.assertFalse(lp_certificate(A,b,objective,(u,v),(c-1,d))["certified_optimal"])
        # Coupled constraint with optimum at (2,2).
        self.assertTrue(lp_certificate(((1,1),(1,0)),(4,2),(3,2),(2,2),(2,1))["certified_optimal"])

    def test_infeasibility(self):
        # x <= u and x >= u+gap cannot both hold.
        for u in range(4):
            for gap in range(1,4):
                A=((1,),(-1,));b=(u,-u-gap)
                self.assertTrue(infeasibility_certificate(A,b,(1,1)))
                self.assertFalse(infeasibility_certificate(A,b,(1,0)))
                self.assertFalse(infeasibility_certificate(A,(u,-u),(1,1)))

    def test_entropy(self):
        for counts in itertools.product(range(5),repeat=3):
            if not sum(counts):
                continue
            for p in itertools.permutations(counts):
                self.assertEqual(compare_entropy(counts,p),0)
            for i,j in itertools.combinations(range(3),2):
                a,b=counts[i],counts[j]
                if (a+b)%2:
                    continue
                other=list(counts);other[i]=other[j]=(a+b)//2
                self.assertEqual(compare_entropy(counts,other),int(a!=b))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            minimum_series(1,0,0,1)
        with self.assertRaises(ValueError):
            lp_certificate(((1,2),),(1,),(1,2),(1,),(1,))
        with self.assertRaises(ValueError):
            compare_entropy((1,1),(1,2))
        with self.assertRaises(ValueError):
            compare_entropy((0,0),(0,0))

    def test_published_records(self):
        path=Path(__file__).resolve().parents[1]/"docs/data/connections.json"
        records={x["id"]:x["evidence"] for x in json.loads(path.read_text(encoding="utf-8"))["connections"]}
        e=records["dirichlet-minimum"];a=e["inputs"]
        self.assertEqual(tuple(map(str,minimum_series(a["left"],a["right"],a["r1"],a["r2"]))),
                         (e["expected"]["middle"],e["expected"]["minimum_energy"]))
        e=records["hamiltonian-midpoint"];a=e["inputs"]
        self.assertEqual(list(map(str,oscillator_midpoint(a["q"],a["p"],a["h"]))),e["expected"]["next_state"])
        e=records["lp-duality"];a=e["inputs"]
        result=lp_certificate(a["A"],a["b"],a["c"],a["x"],a["y"])
        self.assertTrue(result["certified_optimal"])
        self.assertEqual(str(result["primal_value"]),e["expected"]["optimum"])
        e=records["entropy-mixing"];a=e["inputs"]
        self.assertEqual(compare_entropy(a["before"],a["after"]),e["expected"]["entropy_comparison"])
