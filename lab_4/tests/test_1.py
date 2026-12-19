import unittest
from lab_4.tasks.task_1 import count_vowels

class TestCountVowels(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("rhythm crypt myth"), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("PyThOn EdUcAtIoN"), 6)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("Hello, 2026! World..."), 3)

    def test_vowels_only(self):
        self.assertEqual(count_vowels("aeiouAEIOU"), 10)

unittest.main()