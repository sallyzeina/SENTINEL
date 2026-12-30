
import secrets
import string


def generate_password(
    length=16,
    use_lowercase=True,
    use_uppercase=True,
    use_digits=True,
    use_symbols=True
):
    if not isinstance(length, int) or isinstance(length, bool):
        raise ValueError("Password length must be an integer.")

    if length < 12:
        raise ValueError("Password length must be at least 12.")

    character_sets = []

    if use_lowercase:
        character_sets.append(string.ascii_lowercase)

    if use_uppercase:
        character_sets.append(string.ascii_uppercase)

    if use_digits:
        character_sets.append(string.digits)

    if use_symbols:
        character_sets.append(string.punctuation)

    if len(character_sets) < 2:
        raise ValueError("Select at least two character types.")

    if length < len(character_sets):
        raise ValueError("Password length is too short for selected options.")

    # Guarantee at least one character from each selected category.
    password = [
        secrets.choice(characters)
        for characters in character_sets
    ]

    # Combine the selected character sets.
    all_characters = "".join(character_sets)

    # Fill the remaining positions.
    for _ in range(length - len(password)):
        password.append(secrets.choice(all_characters))

    # Securely shuffle the password.
    secrets.SystemRandom().shuffle(password)

    return "".join(password)
