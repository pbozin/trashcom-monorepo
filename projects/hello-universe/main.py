def greet(name='Universe'):
    return f'Hello, {name}!'

def main():
    import sys
    if len(sys.argv) > 1:
        name = ' '.join(sys.argv[1:])
    else:
        name = 'Universe'
    print(greet(name))
