def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

def divide_numbers(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero')
    return a / b

import sys

def main():
    if len(sys.argv) != 4:
        print('Usage: python main.py <operation> <num1> <num2>')
        sys.exit(1)
    operation = sys.argv[1]
    try:
        num1 = float(sys.argv[2])
        num2 = float(sys.argv[3])
    except ValueError:
        print('Both operands must be numbers')
        sys.exit(1)

    if operation == 'add':
        result = add_numbers(num1, num2)
    elif operation == 'subtract':
        result = subtract_numbers(num1, num2)
    elif operation == 'multiply':
        result = multiply_numbers(num1, num2)
    elif operation == 'divide':
        try:
            result = divide_numbers(num1, num2)
        except ValueError as e:
            print(e)
            sys.exit(1)
    else:
        print('Invalid operation')
        sys.exit(1)

    print(f'Result: {result}')

if __name__ == '__main__':
    main()
