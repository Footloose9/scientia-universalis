import itertools
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.composed_transfers import CYCLE, cycle_energy, diffusion_entropy, spectral_cycle_step
from examples.graph_diffusion import step


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/diffusion_family_r002.json"


class DiffusionFamilyR002Tests(unittest.TestCase):
    def setUp(self):
        self.ledger = json.loads(LEDGER.read_text(encoding="utf-8"))

    def test_manifest_shape_and_counts(self):
        self.assertEqual(self.ledger["family_id"], "scientia.diffusion-foundation.r002")
        self.assertEqual(self.ledger["ledger_type"], "parameterized_family_falsification")
        self.assertEqual(
            [row["fixture_count"] for row in self.ledger["accepted_families"]],
            [156, 324],
        )
        self.assertEqual(len(self.ledger["boundary_controls"]), 4)
        for row in self.ledger["boundary_controls"]:
            self.assertEqual(row["expected_classification"], "outside_premises")
            self.assertEqual(row["expected_promotion"], "refused")

    def test_parameterized_graph_and_entropy_family(self):
        states = 0
        for x in itertools.product(range(3), repeat=3):
            if not sum(x):
                continue
            for w in (1, 2):
                for h in (Q(0), Q(1, 4), Q(1, 8)):
                    y, delta = diffusion_entropy(x, ((0, 1, 1), (1, 2, w)), h)
                    self.assertEqual(sum(y), sum(x))
                    self.assertTrue(all(v >= 0 for v in y))
                    self.assertGreaterEqual(delta, 0)
                    states += 1
        self.assertEqual(states, 156)

    def test_parameterized_spectral_family(self):
        states = 0
        for x in itertools.product(range(-1, 2), repeat=4):
            for h in (Q(0), Q(1, 8), Q(1, 4), Q(1, 2)):
                spectral = spectral_cycle_step(x, h)
                direct = step(x, CYCLE, h)
                self.assertEqual(spectral, direct)
                self.assertEqual(sum(spectral), sum(x))
                self.assertLessEqual(cycle_energy(spectral), cycle_energy(x))
                states += 1
        self.assertEqual(states, 324)

    def test_boundary_controls_are_refused(self):
        with self.assertRaises(ValueError):
            step((1, 0, 0, 0), CYCLE, Q(3, 4))

        with self.assertRaises(ValueError):
            diffusion_entropy((-1, 2), ((0, 1, 1),), Q(1, 4))

        weighted_cycle = tuple((i, j, 2) for i, j, _ in CYCLE)
        weighted = step((1, 0, 0, 0), weighted_cycle, Q(1, 4))
        unit_spectral = spectral_cycle_step((1, 0, 0, 0), Q(1, 4))
        self.assertNotEqual(weighted, unit_spectral)

        alternating = (1, -1, 1, -1)
        endpoint = spectral_cycle_step(alternating, Q(1, 2))
        self.assertEqual(cycle_energy(endpoint), cycle_energy(alternating))
