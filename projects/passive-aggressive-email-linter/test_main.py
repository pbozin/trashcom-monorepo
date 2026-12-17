# test_main.py

import pytest
from main import is_passive_aggressive

def test_is_passive_aggressive():
    assert not is_passive_aggressive('Hello, how are you?')
    assert is_passive_aggressive('I think you might have forgotten something.')
    # Edge cases
    assert not is_passive_aggressive('')  # Empty email
    assert not is_passive_aggressive('Just a friendly reminder!')
    assert is_passive_aggressive('Did you remember to do the thing?')
    assert not is_passive_aggressive('I am so excited for our meeting!')
    assert not is_passive_aggressive('It seems like something was overlooked.')
    assert not is_passive_aggressive('Have a great day!')
    assert is_passive_aggressive('You may have missed the memo.')
    assert not is_passive_aggressive('Looking forward to our next catch-up.')
    assert not is_passive_aggressive('It appears there was an omission.')
    assert not is_passive_aggressive('Wishing you all the best!')
    # Non-ASCII characters
    assert not is_passive_aggressive('Bonjour, comment ça va?')
    assert is_passive_aggressive('Il semble que quelque chose ait été oublié.')
