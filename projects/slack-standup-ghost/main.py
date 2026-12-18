import random
import markdown

EXCUSES = [
    'in a meeting with the void',
    'debugging a ghost loop',
    'on a cosmic llama ride',
    'solving the equation of nothingness',
    'in a deep existential conversation with a tree',
    'troubleshooting the universe',
    'lost in a library of infinite books',
    'conducting a ritual in the basement of time',
    'writing a poem about silence',
    'hiding from the void',
    'in a conference with the moon',
    'exploring the dimensions of absence',
    'tending to a garden of shadows',
    'on a mission to find the origin of zero',
    'synchronized with the hum of the cosmos'
]

def select_ghost_and_excuse(team):
    if not team or len(team) < 1:
        raise ValueError('Team must have at least one member')
    
    ghost = random.choice(team)
    excuse = random.choice(EXCUSES)
    
    markdown_block = f'🚫 **ghost**: {ghost} - {excuse}'
    
    return markdown_block

if __name__ == '__main__':
    team = ['alice', 'bob']
    print(select_ghost_and_excuse(team))
