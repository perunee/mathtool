import unittest
from calc.selection import stats


class StatisticTests(unittest.TestCase):
    def test_all_ranks(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(stats(values, 1), 11)
        self.assertEqual(stats(values, 4), 35)
        self.assertEqual(stats(values, 9), 87)
    def test_one(self):
        values = [5]
        self.assertEqual(stats(values, 1, seed=1), 5)
    def test_elem(self):
        values = [5, 2, 4, 9]
        self.assertEqual(stats(values, 2, seed=1), 4)
    def test_pryam(self):
        values = [1, 2, 3, 4, 5]
        self.assertEqual(stats(values, 2, seed=1), 2)
    def test_obrat(self):
        values = [5, 4, 3, 2, 1]
        self.assertEqual(stats(values, 2, seed=1), 2)
    def test_otriz(self):
        values = [-3, -4 ,-1 ,-5 ,-2]
        self.assertEqual(stats(values, 4, seed=1), -2)
    def test_dubl(self):
        values = [5, 2, 3, 2, 1]
        self.assertEqual(stats(values, 3, seed=1), 2)
    def test_n(self):
        values = [3,3,3,3,3,3,3,3]
        self.assertEqual(stats(values, 4, seed=1), 3)
    def test_invalid_len(self):
        with self.assertRaises(ValueError):
            stats([], 3,seed = 1)    
    def test_invalid_zero_rank(self):
        with self.assertRaises(ValueError):
            stats([1, 2, 3], 0)    
    def test_invalid_nrank(self):
        with self.assertRaises(ValueError):
            stats([1, 2, 3], -2)    
    def test_invalid_mrank(self):
        with self.assertRaises(ValueError):
            stats([1, 2, 3], 4)    
    def test_invalid_nezelrank(self): 
        with self.assertRaises(ValueError):
            stats([1, 2, 3], 1.5,seed=1)    
    def test_invalid_brank(self):
        with self.assertRaises(ValueError):
            stats([1, 2, 3], k = True)    
    def test_all1_k(self):
        values = [[5, -1, 2, 2],[13,42,5],[124,53,2,5],[2,-4,1,-433]]
        for original in values:
            expected = sorted(original)
            for seed in range(1,3):
                for k in range(1, len(original) + 1):
                    with self.subTest(k=k):
                        values = original[:]
                        result = stats(values, k, seed)
                        self.assertEqual(result, expected[k - 1])
                        self.assertEqual(sorted(values), expected)
    def test_izemn(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        values = original
        stats(values, 4, seed=50)
        self.assertEqual(sorted(values), sorted(original))

if __name__ == "__main__":
    unittest.main()
# python -m unittest discover -s tests -v