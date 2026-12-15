from main import fibo

def test_fibo():
    assert fibo(0) == []
    assert fibo(1) == [0]
    assert fibo(2) == [0, 1]
    assert fibo(3) == [0, 1, 1]
    assert fibo(4) == [0, 1, 1, 2]
    assert fibo(5) == [0, 1, 1, 2, 3]
    assert fibo(6) == [0, 1, 1, 2, 3, 5]
    assert fibo(7) == [0, 1, 1, 2, 3, 5, 8]
    assert fibo(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fibo(9) == [0, 1, 1, 2, 3, 5, 8, 13, 21]
