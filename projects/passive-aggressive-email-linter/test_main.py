# test_main.py

import pytest
from main import is_passive_aggressive

def test_is_passive_aggressive():
    assert not is_passive_aggressive('Hello, how are you?')
    assert is_passive_aggressive('I think you might have forgotten something.')
    # Add more tests here
