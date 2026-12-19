import unittest
from lab_4.tasks.task_3 import is_prime

class TestIsPrime(unittest.TestCase):
    def test_boundaries_and_negatives(self):
        for n in (-17, -2, -1, 0, 1):
            with self.subTest(n=n):
                self.assertFalse(is_prime(n))

    def test_small_primes(self):
        for n in (2, 3, 5, 7, 11, 13, 97):
            with self.subTest(n=n):
                self.assertTrue(is_prime(n))

    def test_composites(self):
        for n in (4, 6, 8, 9, 15, 49, 121, 169, 221):
            with self.subTest(n=n):
                self.assertFalse(is_prime(n))

    def test_large_primes(self):
        for n in (104729, 1000003):
            with self.subTest(n=n):
                self.assertTrue(is_prime(n))

unittest.main()