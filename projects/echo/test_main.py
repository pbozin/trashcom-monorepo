import pytest
from main import echo
def test_echo():
    assert echo('hello') == 'hello'
    assert echo('123') == '123'
    assert echo('') == ''
