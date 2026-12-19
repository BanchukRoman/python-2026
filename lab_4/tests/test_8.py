import pytest
from lab_4.tasks.task_8 import flatten_list

def test_flatten_nested_lists():
    assert flatten_list([1, [2, 3], [4, [5, 6]], 7]) == [1, 2, 3, 4, 5, 6, 7]


def test_flatten_deeply_nested():
    assert flatten_list([[[[1]]], 2, [[3]]]) == [1, 2, 3]


def test_flatten_empty_and_empty_sublists():
    assert flatten_list([]) == []
    assert flatten_list([[], [[]], []]) == []


def test_flatten_already_flat():
    assert flatten_list([1, "a", True]) == [1, "a", True]


def test_flatten_non_list_raises():
    with pytest.raises(TypeError):
        flatten_list(123)