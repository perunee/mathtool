import unittest
from calc.arrays import double_search

class StatisticTests(unittest.TestCase):
    def test_search(self):
        values = [12, 15, 16, 31, 51, 166, 1373, 1371471]
        target = 51
        self.assertEqual(values[double_search(values,target)],target)
        self.assertIsNone(double_search(values,20))



if __name__ == "__main__":
    unittest.main()

# python -m unittest discover -s tests -v