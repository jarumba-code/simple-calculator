import unittest

from calculator import calculate


class CalculateTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate("1", 4, 3), 7)

    def test_subtraction(self):
        self.assertEqual(calculate("2", 4, 3), 1)

    def test_multiplication(self):
        self.assertEqual(calculate("3", 4, 3), 12)

    def test_division(self):
        self.assertEqual(calculate("4", 12, 3), 4)

    def test_division_by_zero_is_rejected(self):
        with self.assertRaises(ZeroDivisionError):
            calculate("4", 12, 0)

    def test_unknown_operation_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate("9", 1, 2)


if __name__ == "__main__":
    unittest.main()
