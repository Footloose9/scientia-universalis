import itertools
import json
import unittest
from fractions import Fraction as Q
from pathlib import Path

from examples.structural_invariants import (
    bilinear,
    change_bilinear_basis,
    matmul,
    transpose,
)


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs/data/bilinear_coordinate_invariance_family_r002.json"


def matrix(values):
    return tuple(tuple(Q(value) for value in row) for row in values)


def vector_transform(matrix_value, vector):
    columns = tuple((value,) for value in vector)
    return tuple(row[0] for row in matmul(matrix_value, columns))


class BilinearCoordinateInvarianceFamilyR002Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(LEDGER.read_text(encoding="utf-8"))

    def test_manifest_is_bounded_and_mechanical(self):
        self.assertEqual(
            self.ledger["family_id"],
            "scientia.bilinear-coordinate-invariance.r002",
        )
        self.assertEqual(self.ledger["accepted_family"]["fixture_count"], 11664)
        self.assertEqual(len(self.ledger["boundary_controls"]), 5)
        for control in self.ledger["boundary_controls"]:
            self.assertEqual(control["expected_classification"], "outside_premises")
            self.assertEqual(control["expected_promotion"], "refused")

    def test_parameterized_family_preserves_scalar(self):
        bases = []
        for entries in itertools.product(range(-1, 2), repeat=4):
            candidate = (entries[:2], entries[2:])
            determinant = (
                candidate[0][0] * candidate[1][1]
                - candidate[0][1] * candidate[1][0]
            )
            if determinant:
                bases.append(candidate)

        vectors = tuple(itertools.product(range(-1, 2), repeat=2))
        forms = tuple(matrix(values) for values in self.ledger["parameter_domain"]["form_family"])
        fixtures = 0

        for g in forms:
            for p_values in bases:
                p = matrix(p_values)
                h = change_bilinear_basis(g, p)
                for u_values in vectors:
                    u = tuple(Q(value) for value in u_values)
                    x = vector_transform(p, u)
                    for v_values in vectors:
                        v = tuple(Q(value) for value in v_values)
                        y = vector_transform(p, v)
                        self.assertEqual(
                            bilinear(g, x, y),
                            bilinear(h, u, v),
                        )
                        fixtures += 1

        self.assertEqual(len(forms), 3)
        self.assertEqual(len(bases), 48)
        self.assertEqual(len(vectors), 9)
        self.assertEqual(fixtures, 11664)

    def test_singular_basis_control_is_refused(self):
        g = matrix(self.ledger["parameter_domain"]["form_family"][0])
        with self.assertRaisesRegex(ValueError, "Singular basis change"):
            change_bilinear_basis(g, matrix(((1, 2), (2, 4))))
        self.assertEqual(
            self.ledger["boundary_controls"][0]["expected_promotion"],
            "refused",
        )

    def test_dimension_mismatch_control_is_refused(self):
        g = matrix(self.ledger["parameter_domain"]["form_family"][0])
        with self.assertRaisesRegex(ValueError, "Two-dimensional example"):
            change_bilinear_basis(g, matrix(((1, 0, 0), (0, 1, 0))))
        self.assertEqual(
            self.ledger["boundary_controls"][4]["expected_promotion"],
            "refused",
        )

    def test_wrong_orientation_control_is_refused(self):
        g = matrix(self.ledger["parameter_domain"]["form_family"][0])
        p = matrix(((1, 1), (0, 1)))
        u = (Q(1), Q(2))
        v = (Q(2), Q(-1))
        correct = change_bilinear_basis(g, p)
        wrong = matmul(matmul(p, g), transpose(p))
        self.assertNotEqual(bilinear(correct, u, v), bilinear(wrong, u, v))
        self.assertEqual(
            self.ledger["boundary_controls"][1]["expected_promotion"],
            "refused",
        )

    def test_one_sided_and_norm_controls_are_refused(self):
        g = matrix(self.ledger["parameter_domain"]["form_family"][0])
        p = matrix(((1, 1), (0, 1)))
        u = (Q(1), Q(2))
        v = (Q(2), Q(-1))
        h = change_bilinear_basis(g, p)
        x = vector_transform(p, u)
        self.assertNotEqual(bilinear(g, x, v), bilinear(h, u, v))
        self.assertNotEqual(
            sum(value * value for value in x),
            sum(value * value for value in u),
        )
        self.assertEqual(
            self.ledger["boundary_controls"][2]["expected_promotion"],
            "refused",
        )
        self.assertEqual(
            self.ledger["boundary_controls"][3]["expected_promotion"],
            "refused",
        )


if __name__ == "__main__":
    unittest.main()
