import json
import unittest
from fractions import Fraction
from pathlib import Path
from examples.resistive_network import solve_series

ROOT = Path(__file__).resolve().parents[1]


class AtlasTests(unittest.TestCase):
    def test_published_fixture(self):
        d = json.loads((ROOT / "docs/data/connections.json").read_text(encoding="utf-8"))
        e = d["connections"][0]["evidence"]
        a = e["inputs"]
        f, m = solve_series(a["left"], a["right"], a["r1"], a["r2"])
        self.assertEqual(f, Fraction(e["expected"]["flow"]))
        self.assertEqual(m, Fraction(e["expected"]["middle"]))

    def test_balance_and_boundaries(self):
        for l in range(-3, 4):
            for r in range(-3, 4):
                for a in range(1, 5):
                    for b in range(1, 5):
                        f, m = solve_series(l, r, a, b)
                        self.assertEqual((l-m)/a, f)
                        self.assertEqual((m-r)/b, f)
                        self.assertLessEqual(min(l,r), m)
                        self.assertLessEqual(m, max(l,r))

    def test_linearity(self):
        f, m = solve_series(10, 2, 2, 3)
        g, n = solve_series(30, 6, 2, 3)
        self.assertEqual((g,n),(3*f,3*m))

    def test_invalid_resistance(self):
        for a,b in ((0,1),(1,0),(-1,2),(2,-1)):
            with self.assertRaises(ValueError):
                solve_series(10,0,a,b)

    def test_sources(self):
        d = json.loads((ROOT / "docs/data/sources.json").read_text(encoding="utf-8"))
        self.assertEqual(d["schema_version"], 1)
        ids = set()
        for s in d["sources"]:
            self.assertNotIn(s["id"], ids)
            ids.add(s["id"])
            self.assertRegex(s["revision"], r"^[0-9a-f]{40}$")
            self.assertEqual(s["acquisition"], "reference_only")
            self.assertTrue(s["rights"] and s["scope"])

    def test_connections(self):
        d = json.loads((ROOT / "docs/data/connections.json").read_text(encoding="utf-8"))
        self.assertEqual(d["schema_version"], 1)
        for c in d["connections"]:
            for k in ("premises","invariants","non_transfer","mapping","evidence"):
                self.assertTrue(c[k])
            for k in ("script","test"):
                self.assertTrue((ROOT / c["evidence"][k]).is_file())
