
import pytest
from generator import generate_password


def test_default_password_length():
    password = generate_password()

    assert len(password) == 16


def test_custom_password_length():
    password = generate_password(20)

    assert len(password) == 20


def test_all_character_types_present():
    password = generate_password()

    assert any(char.islower() for char in password)
    assert any(char.isupper() for char in password)
    assert any(char.isdigit() for char in password)
    assert any(not char.isalnum() for char in password)


def test_minimum_length():
    with pytest.raises(ValueError):
        generate_password(8)


def test_invalid_length():
    with pytest.raises(ValueError):
        generate_password(0)
