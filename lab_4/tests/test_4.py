import pytest
from lab_4.tasks.task_4 import is_pangram


@pytest.mark.parametrize(
    "text",
    [
        "The quick brown fox jumps over the lazy dog",
        "Pack my box with five dozen liquor jugs.",
        "abcdefghijklmnopqrstuvwxyz",
    ],
)
def test_is_pangram_true(text):
    assert is_pangram(text) is True

@pytest.mark.parametrize(
    "text",
    [
        "",
        "I love python",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaddddddddddds",
        "1234567890!@#",
    ],
)
def test_is_pangram_false(text):
    assert is_pangram(text) is False

@pytest.mark.parametrize("bad_input", [None, 123, ["a", "b"]])
def test_is_pangram_non_string(bad_input):
    assert is_pangram(bad_input) is False