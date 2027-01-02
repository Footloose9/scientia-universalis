import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.connection_promotion import validate_ledger
from examples.structural_invariants import (
    bilinear,
    change_bilinear_basis,
    matmul,
    transpose,
)


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/bilinear_coordinate_invariance_falsifiers.json"


def vector_transform(matrix, vector):
    columns = tuple((value,) for value in vector)
    return tuple(row[0] for row in matmul(matrix, columns))


def matrix(values):
    return tuple(tuple(Q(value) for value in row) for row in values)


class BilinearCoordinateInvarianceLedgerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with LEDGER.open(encoding="utf-8") as handle:
            cls.ledger = json.load(handle)
        cls.cases = {
            case["claim_id"]: case for case in cls.ledger["cases"]
        }

    def test_ledger_has_mechanical_dispositions(self):
        self.assertEqual(
            validate_ledger(
                self.ledger, connection_id="bilinear-coordinate-invariance"
            ),
            {"accepted": 1, "refused": 5, "case_count": 6},
        )

    def test_consistent_congruence_preserves_scalar(self):
        case = self.cases["BCI-R001-P01"]
        G = matrix(case["inputs"]["G"])
        P = matrix(case["inputs"]["P"])
        u = tuple(case["inputs"]["u"])
        v = tuple(case["inputs"]["v"])

        H = change_bilinear_basis(G, P)
        x = vector_transform(P, u)
        y = vector_transform(P, v)

        self.assertEqual(H, matrix(case["expected"]["H"]))
        self.assertEqual(x, tuple(case["expected"]["x"]))
        self.assertEqual(y, tuple(case["expected"]["y"]))
        self.assertEqual(
            bilinear(G, x, y),
            Q(case["expected"]["original_scalar"]),
        )
        self.assertEqual(
            bilinear(H, u, v),
            Q(case["expected"]["transformed_scalar"]),
        )
        self.assertEqual(
            bilinear(G, x, y),
            bilinear(H, u, v),
        )
        self.assertTrue(case["expected"]["scalar_invariant"])

    def test_singular_basis_change_is_rejected(self):
        case = self.cases["BCI-R001-N01"]
        with self.assertRaisesRegex(ValueError, "Singular basis change"):
            change_bilinear_basis(
                matrix(case["inputs"]["G"]),
                matrix(case["inputs"]["P"]),
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_dimension_mismatch_basis_is_rejected(self):
        case = self.cases["BCI-R001-N05"]
        with self.assertRaisesRegex(ValueError, "Two-dimensional example"):
            change_bilinear_basis(
                matrix(case["inputs"]["G"]),
                matrix(case["inputs"]["P"]),
            )
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_wrong_congruence_orientation_changes_scalar(self):
        case = self.cases["BCI-R001-N02"]
        G = matrix(case["inputs"]["G"])
        P = matrix(case["inputs"]["P"])
        u = tuple(case["inputs"]["u"])
        v = tuple(case["inputs"]["v"])

        correct = change_bilinear_basis(G, P)
        wrong = matmul(matmul(P, G), transpose(P))
        self.assertEqual(correct, matrix(case["expected"]["H_correct"]))
        self.assertEqual(wrong, matrix(case["expected"]["H_wrong"]))
        self.assertEqual(
            bilinear(correct, u, v),
            Q(case["expected"]["correct_scalar"]),
        )
        self.assertEqual(
            bilinear(wrong, u, v),
            Q(case["expected"]["wrong_scalar"]),
        )
        self.assertFalse(case["expected"]["scalar_invariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_one_sided_coordinate_change_changes_scalar(self):
        case = self.cases["BCI-R001-N03"]
        G = matrix(case["inputs"]["G"])
        P = matrix(case["inputs"]["P"])
        u = tuple(case["inputs"]["u"])
        v = tuple(case["inputs"]["v"])

        x = vector_transform(P, u)
        y = v
        H = change_bilinear_basis(G, P)
        self.assertEqual(x, tuple(case["expected"]["x"]))
        self.assertEqual(y, tuple(case["expected"]["y"]))
        self.assertEqual(
            bilinear(G, x, y),
            Q(case["expected"]["original_scalar"]),
        )
        self.assertEqual(
            bilinear(H, u, v),
            Q(case["expected"]["transformed_scalar"]),
        )
        self.assertNotEqual(bilinear(G, x, y), bilinear(H, u, v))
        self.assertFalse(case["expected"]["scalar_invariant"])
        self.assertEqual(case["expected"]["promotion"], "refused")

    def test_ordinary_coordinate_norm_is_not_invariant(self):
        case = self.cases["BCI-R001-N04"]
        P = matrix(case["inputs"]["P"])
        u = tuple(Q(value) for value in case["inputs"]["u"])
        x = vector_transform(P, u)
        self.assertEqual(x, tuple(case["expected"]["x"]))
        u_norm = sum(value * value for value in u)
        x_norm = sum(value * value for value in x)
        self.assertEqual(u_norm, Q(case["expected"]["u_squared_norm"]))
        self.assertEqual(x_norm, Q(case["expected"]["x_squared_norm"]))
        self.assertFalse(case["expected"]["norm_preserved"])
        self.assertEqual(case["expected"]["promotion"], "refused")


if __name__ == "__main__":
    unittest.main()
