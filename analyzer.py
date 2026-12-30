
from pathlib import Path
from functools import lru_cache

from entropy import calculate_entropy


# Minimum recommended password length
MIN_LENGTH = 12

# Load common passwords once instead of reading the file repeatedly.
@lru_cache(maxsize=1)
def load_common_passwords():
    password_file = Path(__file__).parent / "common_passwords.txt"

    with open(password_file, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip()
        }


def check_length(password):
    return len(password) >= MIN_LENGTH


def check_character_types(password):
    return {
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "digits": any(c.isdigit() for c in password),
        "special": any(not c.isalnum() for c in password)
    }


def is_common_password(password):
    normalized = password.lower()
    common_passwords = load_common_passwords()

    if normalized in common_passwords:
        return True

    # Detect common passwords followed by numbers or symbols.
    for common_password in common_passwords:
        if normalized.startswith(common_password):
            return True

    return False


def detect_predictable_patterns(password):
    lowered = password.lower()
    patterns = []

    common_words = (
        "password",
        "admin",
        "welcome",
        "letmein",
        "qwerty",
        "iloveyou"
    )

    if any(word in lowered for word in common_words):
        patterns.append("Contains a common predictable word.")

    # Detect four or more identical consecutive characters.
    for i in range(len(password) - 3):
        chunk = password[i:i + 4]

        if len(set(chunk)) == 1:
            patterns.append("Contains repeated characters.")
            break

    # Detect ascending and descending sequences.
    sequences = (
        "abcdefghijklmnopqrstuvwxyz",
        "zyxwvutsrqponmlkjihgfedcba",
        "0123456789",
        "9876543210"
    )

    if any(
        sequence[i:i + 4] in lowered
        for sequence in sequences
        for i in range(len(sequence) - 3)
    ):
        patterns.append("Contains a sequential character pattern.")

    # Detect common keyboard sequences.
    keyboard_sequences = (
        "qwerty",
        "asdf",
        "zxcv",
        "qwert",
        "12345"
    )

    if any(sequence in lowered for sequence in keyboard_sequences):
        patterns.append("Contains a keyboard sequence.")

    return patterns


def analyze_password(password):
    return {
        "length_ok": check_length(password),
        "character_types": check_character_types(password),
        "is_common": is_common_password(password),
        "estimated_entropy": calculate_entropy(password),
        "predictable_patterns": detect_predictable_patterns(password)
    }


def calculate_strength(password):
    results = analyze_password(password)

    score = 0
    character_types = results["character_types"]

    # Length contributes up to 35 points.
    if len(password) >= 12:
        score += 20

    if len(password) >= 16:
        score += 10

    if len(password) >= 20:
        score += 5

    # Character variety contributes up to 20 points.
    score += sum(character_types.values()) * 5

    # Estimated entropy contributes up to 25 points.
    entropy = results["estimated_entropy"]

    if entropy >= 80:
        score += 25
    elif entropy >= 60:
        score += 20
    elif entropy >= 40:
        score += 10

    # A common password receives a major penalty.
    if results["is_common"]:
        score -= 60

    # Predictable patterns reduce the score.
    score -= 20 * len(results["predictable_patterns"])

    score = max(0, min(score, 100))

    # Common passwords and predictable patterns cannot be Strong.
    if results["is_common"] or results["predictable_patterns"]:
        rating = "Weak"
    elif score >= 75:
        rating = "Strong"
    elif score >= 45:
        rating = "Moderate"
    else:
        rating = "Weak"

    return {
        "score": score,
        "rating": rating
    }


def generate_recommendations(password):
    results = analyze_password(password)
    recommendations = []

    if results["is_common"]:
        recommendations.append(
            "Avoid common passwords. Choose something unpredictable."
        )

    for pattern in results["predictable_patterns"]:
        recommendations.append(
            pattern + " Try a less predictable combination."
        )

    if len(password) < 12:
        recommendations.append(
            "Use at least 12 characters."
        )
    elif len(password) < 16:
        recommendations.append(
            "Consider using 16 or more characters."
        )

    character_types = results["character_types"]

    if not character_types["uppercase"]:
        recommendations.append(
            "Consider including uppercase letters."
        )

    if not character_types["lowercase"]:
        recommendations.append(
            "Consider including lowercase letters."
        )

    if not character_types["digits"]:
        recommendations.append(
            "Consider including numbers."
        )

    if not character_types["special"]:
        recommendations.append(
            "Consider including special characters."
        )

    if results["estimated_entropy"] < 60:
        recommendations.append(
            "Consider using a longer, more unpredictable password."
        )

    if not recommendations:
        recommendations.append(
            "No basic improvements detected. Use a unique password "
            "and enable multi-factor authentication."
        )

    return recommendations
