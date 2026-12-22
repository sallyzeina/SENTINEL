from pathlib import Path
from entropy import calculate_entropy

def check_length(password):
    return len(password)>=12

def check_character_types(password):
    return {
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "digits": any(c.isdigit() for c in password),
        "special": any(not c.isalnum() for c in password)
    }

def analyze_password(password):
    return {
        "length_ok": check_length(password),
        "character_types": check_character_types(password),
        "is_common": is_common_password(password),
        "estimated_entropy": calculate_entropy(password),
        "predictable_patterns": detect_predictable_patterns(password)
    }


def is_common_password(password):
    password_file = Path(__file__).parent / "common_passwords.txt"

    with open(password_file, "r", encoding="utf-8") as file:
        common_passwords = {
            line.strip().lower()
            for line in file
            if line.strip()
        }

    normalized_password = password.lower()

    # Check exact matches first
    if normalized_password in common_passwords:
        return True

    # Check whether a common password is followed by numbers or symbols
    for common_password in common_passwords:
        if normalized_password.startswith(common_password):
            return True

    return False
    


def detect_predictable_patterns(password):
    lowered = password.lower()
    patterns = []

    # Check for common predictable words
    common_words = ("password", "admin", "welcome", "letmein")

    if any(word in lowered for word in common_words):
        patterns.append("Contains a common predictable word.")

    # Check for repeated characters (e.g. 1111 or aaaa)
    for i in range(len(password) - 3):
        chunk = password[i:i + 4]

        if len(set(chunk)) == 1:
            patterns.append("Contains repeated characters.")
            break

    # Check for ascending or descending sequences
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

    # Check for keyboard patterns
    keyboard_sequences = ("qwerty", "asdf", "zxcv")

    if any(sequence in lowered for sequence in keyboard_sequences):
        patterns.append("Contains a keyboard sequence.")

    return patterns


def calculate_strength(password):
    results = analyze_password(password)
    score=0

    if len(password)>=12:
        score+=25

    if len(password)>=16:
        score+=10

    character_types= results["character_types"]

    if character_types["uppercase"]:
        score+=10

    if character_types["lowercase"]:
        score+=10

    if character_types["digits"]:
        score += 10

    if character_types["special"]:
        score += 10

    if not results["is_common"]:
        score += 15

    if results["estimated_entropy"] >= 60:
        score += 10

    if results["predictable_patterns"]:
        score -= 40 * len(results["predictable_patterns"])

    score = max(0, score)

    if results["is_common"] or results["predictable_patterns"]:
        rating = "Weak"
    elif score >= 80:
        rating = "Strong"
    elif score >= 50:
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
        recommendations.append(pattern + " Try a less predictable combination.")

    if len(password) < 12:
        recommendations.append(
            "Use at least 12 characters."
        )

    if len(password) < 16:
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
            "No basic improvements detected. Use a unique password and enable multi-factor authentication."
        )

    return recommendations

