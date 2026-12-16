import random

def generate_conversation_starter():
    topics = ['The weather today', 'Lunch ideas', 'Weekend plans', 'Sports teams']
    return f'What do you think about {random.choice(topics)}?'
