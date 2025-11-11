import unittest

from part_2.main import Calculator


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(Calculator(3, 5, '+').calculate(), 8)

    def test_subtraction(self):
        self.assertEqual(Calculator(10, 4, '-').calculate(), 6)

    def test_multiplication(self):
        self.assertEqual(Calculator(2, 3, '*').calculate(), 6)

    def test_division(self):
        self.assertEqual(Calculator(8, 2, '/').calculate(), 4)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            Calculator(5, 0, '/').calculate()

    def test_invalid_operation(self):
        with self.assertRaises(ValueError):
            Calculator(3, 3, '%').calculate()

    def test_negative_numbers(self):
        self.assertEqual(Calculator(-3, -2, '+').calculate(), -5)

    def test_floating_point(self):
        self.assertAlmostEqual(Calculator(3.5, 2.5, '+').calculate(), 6.0, places=2)

    def test_large_numbers(self):
        self.assertEqual(Calculator(1e10, 1e10, '+').calculate(), 2e10)


if __name__ == "__main__":
    unittest.main()