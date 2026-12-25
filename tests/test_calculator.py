import importlib.util
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "SIMPLE CALCULATOR.py"
SPEC = importlib.util.spec_from_file_location("simple_calculator", SOURCE)
calculator = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(calculator)


class CalculateTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculator.calculate("1", 8, 3), 11)

    def test_subtraction(self):
        self.assertEqual(calculator.calculate("2", 8, 3), 5)

    def test_multiplication(self):
        self.assertEqual(calculator.calculate("3", 8, 3), 24)

    def test_division(self):
        self.assertEqual(calculator.calculate("4", 8, 2), 4)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculator.calculate("4", 8, 0)

    def test_invalid_choice(self):
        with self.assertRaises(ValueError):
            calculator.calculate("9", 8, 3)


if __name__ == "__main__":
    unittest.main()
