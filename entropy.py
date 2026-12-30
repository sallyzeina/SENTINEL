import math
import string

def calculate_entropy(password):
    if not password:
        return 0.0

    character_pool_size = 0

    if any(char in string.ascii_lowercase for char in password):
        character_pool_size += len(string.ascii_lowercase)

    if any(char in string.ascii_uppercase for char in password):
        character_pool_size += len(string.ascii_uppercase)

    if any(char in string.digits for char in password):
        character_pool_size += len(string.digits)

    if any(char in string.punctuation for char in password):
        character_pool_size += len(string.punctuation)

    # Account for characters outside the standard ASCII categories.
    if any(not char.isascii() for char in password):
        character_pool_size += 100

    if character_pool_size == 0:
        return 0.0

    entropy = len(password) * math.log2(character_pool_size)

    return round(entropy, 2)
