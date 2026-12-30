
from analyzer import (
    calculate_strength,
    check_length,
    check_character_types,
    analyze_password,
    is_common_password,
    generate_recommendations
)


def test_password_length():
    assert check_length("hello123") is False
    assert check_length("HelloWorld12") is True
    assert check_length("") is False


def test_character_types():
    result = check_character_types("Hello123!")

    assert result["uppercase"] is True
    assert result["lowercase"] is True
    assert result["digits"] is True
    assert result["special"] is True


def test_missing_character_types():
    result = check_character_types("hello123")

    assert result["uppercase"] is False
    assert result["lowercase"] is True
    assert result["digits"] is True
    assert result["special"] is False


def test_analyze_password():
    result = analyze_password("HelloWorld123!")

    assert result["length_ok"] is True
    assert result["character_types"]["uppercase"] is True

def test_common_password_detection():
    assert is_common_password("password123") is True
    assert is_common_password("PASSWORD123") is True

    # Common passwords with added numbers or symbols
    assert is_common_password("Password123!") is True
    assert is_common_password("admin2026!") is True

    # Unrelated passwords should not be flagged
    assert is_common_password("HelloMyNewPassword987!") is False
    assert is_common_password("PurpleSunset2026!") is False


def test_common_password_is_weak():
    result = calculate_strength("password123")

    assert result["rating"] == "Weak"


def test_strength_score_range():
    result = calculate_strength("HelloWorld123!")

    assert 0 <= result["score"] <= 100


def test_strength_returns_rating():
    result = calculate_strength("HelloWorld123!")

    assert result["rating"] in ["Weak", "Moderate", "Strong"]



def test_short_password_recommendations():
    recommendations = generate_recommendations("hello123")

    assert any(
        "12 characters" in recommendation
        for recommendation in recommendations
    )


def test_common_password_recommendations():
    recommendations = generate_recommendations("password123")

    assert any(
        "common passwords" in recommendation
        for recommendation in recommendations
    )


def test_missing_character_recommendations():
    recommendations = generate_recommendations("hello123")

    assert any(
        "uppercase" in recommendation
        for recommendation in recommendations
    )


def test_recommendations_return_list():
    recommendations = generate_recommendations("HelloWorld123!")

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0

def test_long_predictable_password_is_not_strong():
    result = calculate_strength("passwordpassword123!")

    assert result["rating"] == "Weak"
