import unittest
from main import add, subtract, multiply, divide, average

class TestCalculator(unittest.TestCase):
    # Корректные данные (3 теста)
    def test_add(self):
        self.assertEqual(add(5, 3), 8)
        self.assertEqual(add(-2, 2), 0)

    def test_multiply(self):
        self.assertEqual(multiply(6, 7), 42)

    def test_average_normal(self):
        self.assertEqual(average([10, 20, 30]), 20)

    # Ошибочные и граничные (2 теста)
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_average_empty(self):
        with self.assertRaises(ValueError):
            average([])

if __name__ == '__main__':
    unittest.main()
