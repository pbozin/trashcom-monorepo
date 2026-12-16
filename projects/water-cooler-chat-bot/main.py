import random

def generate_conversation_starter(topics=None):
    if topics is None:
        topics = ['The weather today', 'Lunch ideas', 'Weekend plans', 'Sports teams']
    return f'What do you think about {random.choice(topics)}?'

def main():
    try:
        print(generate_conversation_starter())
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()
