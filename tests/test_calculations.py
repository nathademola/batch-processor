import unittest
from batch_processor.calculations import (
    calculate_total,
    calculate_average,
    calculate_largest
)

class TestCalculations(unittest.TestCase):

    def test_calculate_total(self):
        self.assertEqual(calculate_total([100, 200, 300]), 600)

    def test_calculate_total_empty(self):
        self.assertEqual(calculate_total([]), 0)

    def test_calculate_average(self):
        self.assertEqual(calculate_average([100, 200]), 150)

    def test_calculate_average_empty(self):
        self.assertIsNone(calculate_average([]))

    def test_calculate_largest(self):
        self.assertEqual(calculate_largest([10, 50, 20]), 50)

    def test_calculate_largest_empty(self):
        self.assertIsNone(calculate_largest([]))


if __name__ == "__main__":
    unittest.main()