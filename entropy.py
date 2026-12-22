import math
import string

def calculate_entropy(password):
    if not password:
        return 0.0

    character_pool_size=0

    if any(char in string.ascii_lowercase for char in password):
        character_pool_size+=26

    if any(char in string.ascii_uppercase for char in password):
        character_pool_size+=26

    if any(char in string.digits for char in password):
        character_pool_size+=10

    if any(char in string.punctuation for char in password):
        character_pool_size+=12

    entropy=len(password)*math.log2(character_pool_size)

    return round(entropy,2)

