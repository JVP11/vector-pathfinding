import unittest
from benchmark import benchmark
class BenchmarkTests(unittest.TestCase):
    def test_agreement(self):
        r=benchmark(12,8,42)
        self.assertEqual(r["cost_agreement"],8)
        self.assertTrue(all(x>=0 for x in r["median_ms"].values()))
