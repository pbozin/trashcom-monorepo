def multiply(a, b):
    return a * b

def main():
    import sys
    try:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        result = multiply(a, b)
        print(f'Result: {result}')
    except ValueError:
        print('Error: Both inputs must be numbers.')
    except IndexError:
        print('Usage: python main.py <number1> <number2>')

if __name__ == '__main__':
    main()
