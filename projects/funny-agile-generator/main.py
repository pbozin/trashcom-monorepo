# projects/funny-agile-generator/main.py
import random
from datetime import timedelta

def generate_agile_buzzword():
    adjectives = [
        'innovative', 'agile', 'efficient', 'collaborative', 'transparent',
        'adaptive', 'flexible', 'dynamic', 'empowering', 'transformative'
    ]
    nouns = [
        'framework', 'process', 'methodology', 'paradigm', 'approach',
        'strategy', 'model', 'system', 'toolkit', 'ecosystem'
    ]
    return f'{random.choice(adjectives).capitalize()} {random.choice(nouns).capitalize()}'

def sip(cooldown_time):
    remaining = timedelta(minutes=5) - cooldown_time
    assert remaining < timedelta(minutes=5), f'Cooldown did not last long enough: {remaining}'
    return remaining.total_seconds()
