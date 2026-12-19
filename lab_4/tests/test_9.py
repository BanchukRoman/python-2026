import pytest
from lab_4.tasks.task_9 import word_frequency

def test_word_frequency_basic():
    text = "Hello, world! Hello Python. Python, python?"
    assert word_frequency(text) == {
        "hello": 2,
        "world": 1,
        "python": 3,
    }


def test_word_frequency_empty_and_punctuation_only():
    assert word_frequency("") == {}
    assert word_frequency("   ") == {}
    assert word_frequency("!@#$%^&*()") == {}


@pytest.mark.parametrize("bad_input", [None, 123, ["hello", "world"]])
def test_word_frequency_non_string(bad_input):
    assert word_frequency(bad_input) == {}