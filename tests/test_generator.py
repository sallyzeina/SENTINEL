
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



def test_generator_without_symbols():
    password = generate_password(use_symbols=False)

    assert all(char not in "!@#$%^&*()_+-=[]{}|;:,.<>?/" for char in password)


def test_generator_without_digits():
    password = generate_password(use_digits=False)

    assert not any(char.isdigit() for char in password)


def test_generator_with_two_character_types():
    password = generate_password(
        use_lowercase=True,
        use_uppercase=True,
        use_digits=False,
        use_symbols=False
    )

    assert any(char.islower() for char in password)
    assert any(char.isupper() for char in password)


def test_generator_rejects_one_character_type():
    with pytest.raises(ValueError):
        generate_password(
            use_lowercase=True,
            use_uppercase=False,
            use_digits=False,
            use_symbols=False
        )
