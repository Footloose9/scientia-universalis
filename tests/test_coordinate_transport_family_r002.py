import itertools
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.composed_transfers import oscillator_in_basis, transport_lp


ROOT = Path(__file__).resolve().parents[1]
COORDINATE_LEDGER = ROOT / "docs/data/coordinate_hamiltonian_family_r002.json"
TRANSPORT_LEDGER = ROOT / "docs/data/transport_optimization_certificates_family_r002.json"


class CoordinateTransportFamilyR002Tests(unittest.TestCase):
    def setUp(self):
        self.coordinate = json.loads(COORDINATE_LEDGER.read_text(encoding="utf-8"))
        self.transport = json.loads(TRANSPORT_LEDGER.read_text(encoding="utf-8"))

    def test_manifests_are_bounded_and_mechanical(self):
        self.assertEqual(self.coordinate["family_id"], "scientia.coordinate-hamiltonian.r002")
        self.assertEqual(self.coordinate["accepted_family"]["fixture_count"], 1728)
        self.assertEqual(len(self.coordinate["boundary_controls"]), 5)
        self.assertEqual(self.transport["family_id"], "scientia.transport-optimization-certificates.r002")
        self.assertEqual(self.transport["accepted_family"]["fixture_count"], 243)
        self.assertEqual(len(self.transport["boundary_controls"]), 4)
        for ledger in (self.coordinate, self.transport):
            for control in ledger["boundary_controls"]:
                self.assertEqual(control["expected_classification"], "outside_premises")
                self.assertEqual(control["expected_promotion"], "refused")

    def test_coordinate_hamiltonian_parameterized_family(self):
        bases = []
        for entries in itertools.product(range(-1, 2), repeat=4):
            P = (entries[:2], entries[2:])
            determinant = P[0][0] * P[1][1] - P[0][1] * P[1][0]
            if determinant:
                bases.append(P)

        fixtures = 0
        for P in bases:
            for u in itertools.product(range(-1, 2), repeat=2):
                for h in (Q(-1, 2), Q(0), Q(1, 4), Q(1)):
                    v, before, after = oscillator_in_basis(u, P, h)
                    self.assertEqual(before, after)
                    recovered, _, _ = oscillator_in_basis(v, P, -h)
                    self.assertEqual(recovered, u)
                    fixtures += 1
        self.assertEqual(len(bases), 48)
        self.assertEqual(fixtures, 1728)

    def test_coordinate_boundary_controls_are_refused(self):
        with self.assertRaises(ValueError):
            oscillator_in_basis((1, 0), ((1, 2), (2, 4)), 1)

        with self.assertRaises(ValueError):
            oscillator_in_basis((1, 0), ((1, 0, 0), (0, 1, 0)), 1)

        correct, _, _ = oscillator_in_basis((1, 0), ((2, 0), (0, 1)), 1)
        one_sided = (correct[0], correct[1] / 2)
        self.assertNotEqual(correct, one_sided)

        transformed, before, after = oscillator_in_basis((1, 0), ((2, 0), (0, 1)), 1)
        self.assertNotEqual(sum(v * v for v in transformed), 1)
        self.assertEqual(before, after)

        sheared, before, after = oscillator_in_basis((1, 0), ((1, 1), (0, 1)), 1)
        self.assertNotEqual(sum(v * v for v in sheared), before)
        self.assertEqual(before, after)

    def test_transport_parameterized_family(self):
        row_values = (Q(1, 2), Q(1), Q(2))
        problem_values = (Q(1, 2), Q(1), Q(2))
        variable_values = (Q(1, 2), Q(1), Q(2))
        fixtures = 0

        for r0, r1 in itertools.product(row_values, repeat=2):
            for k in problem_values:
                A = ((r0, r0), (r1, Q(0)))
                b = (4 * k * r0, 2 * k * r1)
                c = (3 * k, 2 * k)
                x = (2 * k, 2 * k)
                y = (2 * k / r0, k / r1)
                for scales in itertools.product(variable_values, repeat=2):
                    z, original, transformed = transport_lp(A, b, c, x, y, scales)
                    self.assertTrue(original["certified_optimal"])
                    self.assertTrue(transformed["certified_optimal"])
                    self.assertEqual(original, transformed)
                    self.assertEqual(z, tuple(v / s for v, s in zip(x, scales)))
                    fixtures += 1
        self.assertEqual(fixtures, 243)

    def test_transport_boundary_controls_are_refused(self):
        A = ((1, 1), (1, 0))
        b = (4, 2)
        c = (3, 2)
        x = (2, 2)
        y = (2, 1)

        with self.assertRaises(ValueError):
            transport_lp(A, b, c, x, y, (-1, 1))
        with self.assertRaises(ValueError):
            transport_lp(A, b, c, x, y, (0, 1))
        with self.assertRaises(ValueError):
            transport_lp(A, b, c, x, y, (2,))
        z, original, transformed = transport_lp(A, b, c, (3, 2), y, (2, Q(1, 2)))
        self.assertFalse(original["primal_feasible"])
        self.assertFalse(original["certified_optimal"])
        self.assertFalse(transformed["certified_optimal"])
        self.assertEqual(z, (Q(3, 2), Q(4)))
