import itertools
import json
import unittest
from pathlib import Path
from fractions import Fraction as Q
from examples.graph_diffusion import step
from examples.composed_transfers import (
    CYCLE,cycle_energy,spectral_cycle_step,diffusion_entropy,
    oscillator_in_basis,transport_lp,
)
from examples.structural_invariants import change_bilinear_basis,matmul


class CompositionTests(unittest.TestCase):
    def test_spectral_diffusion(self):
        for x in itertools.product(range(-1,2),repeat=4):
            for h in (Q(0),Q(1,8),Q(1,4),Q(1,2)):
                y=spectral_cycle_step(x,h)
                self.assertEqual(y,step(x,CYCLE,h))
                self.assertEqual(sum(y),sum(x))
                self.assertLessEqual(cycle_energy(y),cycle_energy(x))
        # At h=1/2 the alternating mode changes sign, not magnitude.
        self.assertEqual(spectral_cycle_step((1,-1,1,-1),Q(1,2)),(-1,1,-1,1))

    def test_mass_and_entropy(self):
        for x in itertools.product(range(3),repeat=3):
            if not sum(x):
                continue
            for w in (1,2):
                for h in (Q(0),Q(1,4),Q(1,8)):
                    y,d=diffusion_entropy(x,((0,1,1),(1,2,w)),h)
                    self.assertEqual(sum(y),sum(x))
                    self.assertGreaterEqual(d,0)
        self.assertEqual(diffusion_entropy((4,0,0,0),CYCLE,Q(1,4)),((2,1,0,1),1))

    def test_composed_coordinate_maps(self):
        G=((2,1),(1,3))
        bases=[((1,1),(0,1)),((2,0),(0,1)),((0,1),(1,0)),((1,0),(-1,1))]
        for P,R in itertools.product(bases,repeat=2):
            self.assertEqual(change_bilinear_basis(change_bilinear_basis(G,P),R),
                             change_bilinear_basis(G,matmul(P,R)))
        for P in bases:
            for u in itertools.product(range(-1,2),repeat=2):
                for h in (Q(0),Q(1,4),Q(1),Q(-1,2)):
                    v,e0,e1=oscillator_in_basis(u,P,h)
                    self.assertEqual(e0,e1)
                    recovered,_,_=oscillator_in_basis(v,P,-h)
                    self.assertEqual(recovered,u)
        v,e0,e1=oscillator_in_basis((1,0),((2,0),(0,1)),1)
        self.assertNotEqual(sum(z*z for z in v),1)
        self.assertEqual(e0,e1)

    def test_certificate_transport(self):
        A=((1,1),(1,0));b=(4,2);c=(3,2)
        for scales in itertools.product((Q(1,2),Q(1),Q(2)),repeat=2):
            for x,y in (((2,2),(2,1)),((1,2),(2,1)),((3,2),(2,1)),((2,2),(1,1))):
                z,old,new=transport_lp(A,b,c,x,y,scales)
                self.assertEqual(old,new)
        # Compose scale maps: applying a second one to z gives x/(d1*d2).
        for a,b_ in itertools.product((Q(1,2),Q(2)),repeat=2):
            z,old,new=transport_lp(A,b,c,(2,2),(2,1),(a,b_))
            AD=tuple(tuple(v*s for v,s in zip(row,(a,b_))) for row in A)
            Dc=tuple(v*s for v,s in zip(c,(a,b_)))
            w,_,last=transport_lp(AD,b,Dc,z,(2,1),(2,3))
            direct,_,check=transport_lp(A,b,c,(2,2),(2,1),(2*a,3*b_))
            self.assertEqual((w,last),(direct,check))
            self.assertTrue(last["certified_optimal"])

    def test_invalid_composition(self):
        with self.assertRaises(ValueError):
            spectral_cycle_step((1,0,0,0),Q(3,4))
        with self.assertRaises(ValueError):
            diffusion_entropy((-1,2),((0,1,1),),Q(1,4))
        with self.assertRaises(ValueError):
            oscillator_in_basis((1,0),((1,2),(2,4)),1)
        with self.assertRaises(ValueError):
            transport_lp(((1,),),(2,),(1,),(2,),(1,),(-1,))

    def test_catalogue_dependencies(self):
        p=Path(__file__).resolve().parents[1]/"docs/data/connections.json"
        rows=json.loads(p.read_text(encoding="utf-8"))["connections"]
        seen=set()
        for row in rows:
            self.assertNotIn(row["id"],seen)
            self.assertTrue(set(row.get("depends_on",[]))<=seen)
            seen.add(row["id"])
        self.assertEqual(len(rows),14)
        self.assertEqual(sum(bool(r.get("depends_on")) for r in rows),4)

    def test_published_composition_values(self):
        p=Path(__file__).resolve().parents[1]/"docs/data/connections.json"
        rows={r["id"]:r["evidence"] for r in json.loads(p.read_text(encoding="utf-8"))["connections"]}
        e=rows["spectral-diffusion-energy"];a=e["inputs"];b=e["expected"]
        y=spectral_cycle_step(a["state"],a["h"])
        self.assertEqual(list(map(str,y)),b["state"])
        self.assertEqual(str(cycle_energy(a["state"])),b["energy_before"])
        self.assertEqual(str(cycle_energy(y)),b["energy_after"])
        e=rows["conserved-mass-entropy"];a=e["inputs"];b=e["expected"]
        y,d=diffusion_entropy(a["state"],CYCLE,a["h"])
        self.assertEqual(list(map(str,y)),b["state"])
        self.assertEqual(d,1)
        self.assertEqual(tuple(v/sum(y) for v in y),(Q(1,2),Q(1,4),Q(0),Q(1,4)))
        self.assertEqual(b["entropy_before_bits"],"0")
        self.assertEqual(b["entropy_after_bits"],"3/2")
        e=rows["coordinate-hamiltonian"];a=e["inputs"];b=e["expected"]
        v,e0,e1=oscillator_in_basis(a["u"],a["P"],a["h"])
        self.assertEqual(list(map(str,v)),b["next_state"])
        self.assertEqual((str(e0),str(e1)),(b["energy_before"],b["energy_after"]))
        e=rows["transport-optimization-certificates"];a=e["inputs"];b=e["expected"]
        z,old,new=transport_lp(a["A"],a["b"],a["c"],a["x"],a["y"],a["scales"])
        self.assertEqual(list(map(str,z)),b["transformed_primal"])
        self.assertTrue(old["certified_optimal"] and new["certified_optimal"])
        self.assertEqual(str(new["primal_value"]),b["optimum"])
