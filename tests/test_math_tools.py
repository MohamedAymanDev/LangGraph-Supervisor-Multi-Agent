import unittest

from src.tools.math_tools import add, multiply, divide


class TestMathTools(unittest.TestCase):

    def test_add(self):
        result = add.invoke({"a": 10, "b": 5})
        self.assertEqual(result, 15)

    def test_multiply(self):
        result = multiply.invoke({"a": 10, "b": 5})
        self.assertEqual(result, 50)

    def test_divide(self):
        result = divide.invoke({"a": 10, "b": 5})
        self.assertEqual(result, 2)

    def test_divide_by_zero(self):
        result = divide.invoke({"a": 10, "b": 0})
        self.assertIn("Error", result)


if __name__ == "__main__":
    unittest.main()