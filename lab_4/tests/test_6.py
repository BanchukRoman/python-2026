import unittest
from lab_4.tasks.task_6 import compress_string

class TestCompressString(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(compress_string(""), "")

    def test_single_char(self):
        self.assertEqual(compress_string("a"), "a")

    def test_runs_and_repeats(self):
        self.assertEqual(compress_string("aaabbc"), "a3b2c1")

    def test_no_repeats(self):
        self.assertEqual(compress_string("abcd"), "abcd")

    def test_case_sensitive(self):
        self.assertEqual(compress_string("AAAaaBB"), "A3a2B2")

unittest.main()