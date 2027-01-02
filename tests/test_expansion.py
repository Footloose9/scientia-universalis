import itertools
import json
import unittest
from fractions import Fraction
from pathlib import Path
from examples.graph_diffusion import step

ROOT = Path(__file__).resolve().parents[1]


class ExpansionTests(unittest.TestCase):
    def test_catalogue(self):
        d = json.loads((ROOT/"docs/data/openai-math.json").read_text(encoding="utf-8"))
        self.assertEqual(d["family_count"], len(d["families"]))
        self.assertEqual(d["family_count"], 379)
        ids = [f["id"] for f in d["families"]]
        papers = [p for f in d["families"] for p in f["manuscripts"]]
        self.assertEqual(len(set(ids)),379)
        self.assertEqual(len(papers),748)
        self.assertEqual(len({p["path"] for p in papers}),748)
        for p in papers:
            self.assertRegex(p["git_blob"],r"^[0-9a-f]{40}$")
            self.assertEqual(p["status"],"upstream_catalogued_not_independently_verified")
        self.assertEqual(sum(f["formalization_scope"] is not None for f in d["families"]),252)

    def test_landscape(self):
        d = json.loads((ROOT/"docs/data/landscape.json").read_text(encoding="utf-8"))
        topics = {t for g in d["domains"] for t in g["topics"]}
        for c in d["connections"]:
            self.assertIn(c["structure"],topics)
            self.assertTrue(set(c["domains"]) <= topics)
        self.assertIn("non-exhaustive",d["scope"])

    def test_diffusion_fixture(self):
        self.assertEqual(step([10,0,0],[(0,1,1),(1,2,1)],Fraction(1,4)),
                         (Fraction(15,2), Fraction(5,2), Fraction(0)))

    def test_empty_state_boundary_is_rejected(self):
        ledger = json.loads(
            (ROOT / "docs/data/graph_diffusion_falsifiers.json").read_text(
                encoding="utf-8"
            )
        )
        case = next(
            row for row in ledger["cases"] if row["claim_id"] == "GDC-R001-N06"
        )
        with self.assertRaisesRegex(ValueError, "Nonempty state"):
            step(
                case["inputs"]["values"],
                case["inputs"]["edges"],
                Fraction(case["inputs"]["dt"]),
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_diffusion_conservation_and_range(self):
        for x in itertools.product(range(-2,3),repeat=3):
            for w1,w2 in itertools.product((1,2),repeat=2):
                y=step(x,[(0,1,w1),(1,2,w2)],Fraction(1,4))
                self.assertEqual(sum(x),sum(y))
                self.assertGreaterEqual(min(y),min(x))
                self.assertLessEqual(max(y),max(x))
                self.assertLessEqual(sum(v*v for v in y),sum(v*v for v in x))

    def test_out_of_scope(self):
        with self.assertRaises(ValueError):
            step([1,0,0],[(0,1,1),(1,2,1)],1)
        with self.assertRaises(ValueError):
            step([1,0],[(0,1,-1)],Fraction(1,4))
