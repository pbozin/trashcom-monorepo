import pytest
from main import multiply

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-1, 5) == -5
    assert multiply(-2, -4) == 8
    assert multiply(0, 10) == 0
    assert multiply(0, 0) == 0

def test_non_numeric_input():
    with pytest.raises(ValueError):
        multiply('a', 3)
    with pytest.raises(ValueError):
        multiply(2, 'b')
