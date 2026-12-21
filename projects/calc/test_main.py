import pytest

def test_add():
    assert add(2, 3) == 5
    assert add(0, 0) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(10, 10) == 0

def test_multiply():
    assert multiply(4, 5) == 20
    assert multiply(0, 10) == 0

def test_divide():
    with pytest.raises(ValueError):
        divide(5, 0)
    with pytest.raises(ValueError):
        divide(0, 0)
    assert divide(10, 2) == 5.0
    assert divide(9, 3) == 3.0