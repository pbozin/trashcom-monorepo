import string
import random

def generate_password(length=8, symbols=True):
    if not length:
        raise ValueError('Length must be greater than zero')
    chars = string.ascii_letters + (string.digits if symbols else '')
    return ''.join(random.choice(chars) for _ in range(length))
