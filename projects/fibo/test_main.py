from main import fib

def test_fibonacci_generator():
    assert fib(0) == []
    assert fib(1) == [0]
    assert fib(2) == [0, 1]
    assert fib(3) == [0, 1, 1]
    assert fib(4) == [0, 1, 1, 2]
    assert fib(5) == [0, 1, 1, 2, 3]
    assert fib(6) == [0, 1, 1, 2, 3, 5]
    assert fib(7) == [0, 1, 1, 2, 3, 5, 8]
    assert fib(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fib(9) == [0, 1, 1, 2, 3, 5, 8, 13, 21]
