import unittest
from calc.arrays import shuffle

class StatisticTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

if __name__ == "__main__":
    unittest.main()
# python -m unittest discover -s tests -v