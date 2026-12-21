def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b

# Entry point for the calculator
if __name__ == "__main__":
    print("Calculator operations available:")
    print("add(a, b)")
    print("subtract(a, b)")
    print("multiply(a, b)")
    print("divide(a, b)")