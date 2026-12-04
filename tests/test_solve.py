import unittest
from calc.equation import solve

class StatisticTests(unittest.TestCase):
    def test_solve(self):
        znach = [
            [0,0,0],
            [0,0,1],
            [1,1000000,2]
        ]
        for s in znach:
            with self.assertRaises(ValueError):
                solve(s[0],s[1],s[2])
    def test_ssolve1(self):
        a = -5
        b = 4 
        c = 1
        self.assertEqual(solve(a,b,c)[2], [-0.2,1]) 
    def test_ssolve2(self):
        a = 0
        b = 5
        c = 5
        self.assertEqual(solve(a,b,c)[2][0], -1) 
    def test_ssolve3(self):
        a = 100
        b = 1
        c = 5
        self.assertEqual(solve(a,b,c)[2],[]) 