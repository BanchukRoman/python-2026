import pytest
from lab_4.tasks.task_7 import is_strong_password
@pytest.mark.parametrize(
    "password",
    [
        "Abcdef1!",
        "Str0ng@Pass",
        "P@ssw0rd#2026",
    ],
)
def test_strong_password_valid(password):
    assert is_strong_password(password) is True

@pytest.mark.parametrize(
    "password",
    [
        "",
        "Ab1!",
        "abcdefg1!",
        "ABCDEFG1!",
        "Abcdefgh!",
        "Abcdefgh1",
    ],
)
def test_strong_password_weak(password):
    assert is_strong_password(password) is False

@pytest.mark.parametrize("bad_input", [None, 123456789])
def test_strong_password_non_string(bad_input):
    assert is_strong_password(bad_input) is False