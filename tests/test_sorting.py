import unittest
from calc.sorting import *

class StatisticTests(unittest.TestCase):
    def test_prw(self):
        arreys = [
            [5, 2, 3, 2, 1],
            [7],
            [1, 2, 3, 4],
            [4, 3, 2, 1], ]
        for func in METHODS:
            for arr in arreys:
                for desc in (False,True):
                    original = arr.copy()
                    values = arr.copy()

                    expected = sorted(original, reverse=desc)
                    result = METHODS[func](values, desc)

                    self.assertEqual(values, expected)
                    self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
# python -m unittest discover -s tests -v