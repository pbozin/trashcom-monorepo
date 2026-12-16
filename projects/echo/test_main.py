import pytest
from main import echo
def test_echo():
    assert echo('hello') == 'hello'
    assert echo('123') == '123'
    assert echo('') == ''
    assert echo('!@#$%^&*()') == '!@#$%^&*()'
    with pytest.raises(ValueError):
        echo(123)
def test_large_input():
    large_input = 'a' * 10000
    assert echo(large_input) == large_input
