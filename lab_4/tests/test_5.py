import pytest
from lab_4.tasks.task_5 import group_by_length

def test_group_by_length_basic():
    data = ["cat", "dog", "apple", "hi", "pear", "banana"]
    assert group_by_length(data) == {
        3: ["cat", "dog"],
        5: ["apple"],
        2: ["hi"],
        4: ["pear"],
        6: ["banana"],
    }

def test_group_by_length_empty_list():
    assert group_by_length([]) == {}

def test_group_by_length_skips_empty_strings_by_default():
    assert group_by_length(["", "a", "", "bb"]) == {1: ["a"], 2: ["bb"]}

def test_group_by_length_non_iterable_raises():
    with pytest.raises(TypeError):
        group_by_length(123)

def test_group_by_length_with_none_and_duplicates():
    data = [None, "cat", "dog", "cat", "", "a", "bb"]
    assert group_by_length(data) == {
        3: ["cat", "dog", "cat"],
        1: ["a"],
        2: ["bb"],
    }
