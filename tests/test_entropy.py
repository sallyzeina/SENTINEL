
from entropy import calculate_entropy


def test_empty_password():
    assert calculate_entropy("") == 0.0


def test_lowercase_password():
    result = calculate_entropy("abcdefgh")

    assert result > 0


def test_more_character_types():
    lowercase = calculate_entropy("abcdefgh")
    mixed = calculate_entropy("Abcd1234!")

    assert mixed > lowercase


def test_longer_password():
    short = calculate_entropy("Abc123!")
    long = calculate_entropy("Abc123!xyz456")

    assert long > short
