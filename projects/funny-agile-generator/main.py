import random
from string import ascii_letters, digits

def generate_buzzword(length=20):
    buzzwords = [
        'Innovative', 'Transformative', 'Revolutionary', 'Disruptive', 'Pioneering',
        'Ambitious', 'Visionary', 'Forward-thinking', 'Daring', 'Bold',
        'Rapidly-evolving', 'Adaptive', 'Agile', 'Dynamic', 'Innovative',
        'Transformative', 'Revolutionary', 'Disruptive', 'Pioneering'
    ]

    return ''.join(random.choice(buzzwords) for _ in range(length))
