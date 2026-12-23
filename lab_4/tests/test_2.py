import unittest
from lab_4.tasks.task_2 import find_common_elements

class TestFindCommonElements(unittest.TestCase):
    def test_common_elements_preserves_order(self):
        self.assertEqual(
            find_common_elements([3, 1, 2, 4, 1], [4, 2, 5, 3]),
            [3, 2, 4],
        )

    def test_disjoint_lists(self):
        self.assertEqual(find_common_elements([1, 2, 3], [4, 5, 6]), [])

    def test_empty_lists(self):
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements([1, 2], []), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_duplicates_in_inputs(self):
        self.assertEqual(
            find_common_elements([1, 1, 2, 2, 3], [2, 2, 2, 1]),
            [1, 2],
        )
unittest.main()