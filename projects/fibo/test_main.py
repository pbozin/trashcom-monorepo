import pytest
from main import fibonacci
def test_fibonacci():
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
