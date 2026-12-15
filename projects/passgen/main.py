import argparse

def generate_password(length=8, symbols=False):
    import string
    if symbols:
        chars = string.ascii_letters + string.digits + string.punctuation
    else:
        chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))
