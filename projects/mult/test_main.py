import pytest
from main import multiply
def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(-1, 5) == -5
    assert multiply(-2, -4) == 8
    assert multiply(0, 10) == 0
