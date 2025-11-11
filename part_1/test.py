import unittest

from part_1.main import *


class TestShapes(unittest.TestCase):

    def test_sphere(self):
        s = Sphere(5)
        self.assertAlmostEqual(s.calculate_area(), 4 * math.pi * 25, places=3)
        self.assertAlmostEqual(s.calculate_volume(), (4 / 3) * math.pi * 125, places=3)

    def test_cylinder(self):
        c = Cylinder(3, 7)
        self.assertAlmostEqual(c.calculate_area(), 2 * math.pi * 3 * (3 + 7), places=3)
        self.assertAlmostEqual(c.calculate_volume(), math.pi * 9 * 7, places=3)

    def test_rectangle(self):
        r = Rectangle(4, 8)
        self.assertEqual(r.calculate_area(), 32)
        self.assertEqual(r.calculate_volume(), 0)

    def test_cube(self):
        c = Cube(4)
        self.assertEqual(c.calculate_area(), 96)
        self.assertEqual(c.calculate_volume(), 64)

    def test_zero_dimensions(self):
        s = Sphere(0)
        self.assertEqual(s.calculate_area(), 0)
        self.assertEqual(s.calculate_volume(), 0)


if __name__ == "__main__":
    unittest.main()
