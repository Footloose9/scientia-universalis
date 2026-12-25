import unittest
from examples.assumption_sensitivity import experiment

class Sensitivity(unittest.TestCase):
    def test_four_vertices(self):
        rows=experiment(4)
        for row in rows.values():
            self.assertEqual(row["cases"],4096)
            self.assertLessEqual(row["inconsistent"],row["excluded_truth"])
        self.assertEqual(rows["connected"]["excluded_truth"],(64-38)*64)
        self.assertEqual(rows["tree"]["excluded_truth"],(64-16)*64)
        self.assertGreater(rows["connected"]["false_presence"],0)
        self.assertGreater(rows["acyclic"]["false_absence"],0)
        self.assertEqual(rows["connected"]["false_absence"],0)
        self.assertEqual(rows["acyclic"]["false_presence"],0)
    def test_single_vertex(self):
        for row in experiment(1).values():
            self.assertEqual(row["cases"],1)
            self.assertEqual(row["excluded_truth"],0)
