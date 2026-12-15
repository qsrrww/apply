import unittest

from calculcation import add, average, clamp, divide, multiply, percentage, subtract


class CalculationTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(1, 2, 3), 6)
        with self.assertRaises(ValueError):
            add()

    def test_subtract(self):
        self.assertEqual(subtract(10, 3, 2), 5)
        self.assertEqual(subtract(4), 4)

    def test_multiply(self):
        self.assertEqual(multiply(2, 3, 4), 24)
        with self.assertRaises(ValueError):
            multiply()

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_average(self):
        self.assertEqual(average(10, 20, 30), 20)
        with self.assertRaises(ValueError):
            average()

    def test_percentage(self):
        self.assertEqual(percentage(25, 200), 12.5)
        with self.assertRaises(ZeroDivisionError):
            percentage(25, 0)

    def test_clamp(self):
        self.assertEqual(clamp(-5, 0, 10), 0)
        self.assertEqual(clamp(15, 0, 10), 10)
        self.assertEqual(clamp(5, 0, 10), 5)
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)


if __name__ == "__main__":
    unittest.main()
