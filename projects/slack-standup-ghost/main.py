import markdown

def select_ghost_and_excuse(team):
    if not team or len(team) < 1:
        raise ValueError("Team must have at least one member.")
    
    import random
    ghost = random.choice(team)
    
    excuses = [
        'in a meeting with the void',
        'debugging a ghost loop',
        'on a cosmic call with the moon',
        'solving the problem of nothing',
        'in a deep existential chat with silence',
        'troubleshooting the universe',
        'on a spiritual retreat with shadows',
        'lost in a dimension of zero',
        'conducting a ritual with the void',
        'exploring the edge of non-existence',
        'in a conference with the absence of time',
        'running a simulation of nothingness',
        'meditating on the concept of zero',
        'in a call with the silence between stars',
        'trying to prove that 1+1=0'
    ]
    
    excuse = random.choice(excuses)
    
    markdown_block = f'🚫 **ghost**: {ghost} - {excuse}'
    
    return markdown_block
