import markdown

def select_ghost_and_excuse(team):
    if not team or len(team) < 1:
        raise ValueError("Team must have at least one member.")
    
    import random
    ghost = random.choice(team)
    
    excuses = [
        "in a meeting with the void",
        "debugging a ghost loop",
        "on a cosmic call with the moon",
        "solving the riddle of entropy",
        "trapped in a recursive function",
        "exploring the edge of the universe",
        "in a deep meditation with silence",
        "running a parallel universe simulation",
        "lost in a dimension of zero",
        "talking to a sentient potato",
        "on a spiritual journey to the center of the Earth",
        "trying to prove 1+1=3",
        "in a debate with time itself",
        "writing a poem about nothing",
        "hiding from the void of accountability"
    ]
    
    excuse = random.choice(excuses)
    
    markdown_block = f'🚫 **ghost**: {ghost} - {excuse}'
    
    return markdown_block