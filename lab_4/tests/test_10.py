import pytest
from lab_4.tasks.task_10 import divide_elements

def test_divide_elements_basic():
    assert divide_elements(2, 10, 20, 30) == [5.0, 10.0, 15.0]

def test_divide_elements_float_divider():
    assert divide_elements(0.5, 1, 2, 3) == [2.0, 4.0, 6.0]

def test_divide_elements_no_args():
    assert divide_elements(5) == []

@pytest.mark.parametrize("zero", [0, 0.0])
def test_divide_elements_zero_raises_value_error(zero):
    with pytest.raises(ValueError):
        divide_elements(zero, 10, 20)

@pytest.mark.parametrize("bad_divider", ["2", None, True, [2]])
def test_divide_elements_invalid_divider_raises_type_error(bad_divider):
    with pytest.raises(TypeError):
        divide_elements(bad_divider, 10)

def test_divide_elements_invalid_arg_raises_type_error():
    with pytest.raises(TypeError):
        divide_elements(2, 10, "bad")