import pytest

def test_add():
    assert add(2, 3) == 5
    assert add(0, 0) == 0
    assert add(-1, 1) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 0) == 0
    assert subtract(10, 10) == 0

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0
    assert multiply(-2, 3) == -6

def test_divide():
    assert divide(6, 2) == 3.0
    assert divide(10, 5) == 2.0
    with pytest.raises(ValueError):
        divide(5, 0)
    with pytest.raises(ValueError):
        divide(0, 0)

@ pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, 1, 0),
    (10, 2, 5),
    (1, 1, 1),
])
def test_add_parametrize(a, b, expected):
    assert add(a, b) == expected

@ pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),
    (0, 0, 0),
    (10, 10, 0),
    (100, 10, 90),
])
def test_subtract_parametrize(a, b, expected):
    assert subtract(a, b) == expected

@ pytest.mark.parametrize("a,b,expected", [
    (3, 4, 12),
    (0, 5, 0),
    (-2, 3, -6),
    (7, 8, 56),
])
def test_multiply_parametrize(a, b, expected):
    assert multiply(a, b) == expected

@ pytest.mark.parametrize("a,b,expected", [
    (6, 2, 3.0),
    (10, 5, 2.0),
    (1, 1, 1.0),
])
def test_divide_parametrize(a, b, expected):
    assert divide(a, b) == expected

@ pytest.mark.parametrize("a,b", [
    (5, 0),
    (0, 0),
])
def test_divide_error(a, b):
    with pytest.raises(ValueError):
        divide(a, b)