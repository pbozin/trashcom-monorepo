def multiply(a, b):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError('Both inputs must be numbers.')
    return a * b

def main():
    import sys
    try:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        result = multiply(a, b)
        print(f'Result: {result}')
    except ValueError as e:
        print(e)
    except IndexError:
        print('Usage: python main.py <number1> <number2>')

if __name__ == '__main__':
    main()
