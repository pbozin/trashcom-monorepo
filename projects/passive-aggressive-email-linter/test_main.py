# test_main.py

import pytest
from main import is_passive_aggressive

def test_is_passive_aggressive():
    assert not is_passive_aggressive('Hello, how are you?')
    assert is_passive_aggressive('I think you might have forgotten something.')
    assert not is_passive_aggressive('Unfortunately, I had to cancel the meeting.')
    assert not is_passive_aggressive('Please find attached the requested document.')
    assert not is_passive_aggressive('It seems like there was a misunderstanding.')
    assert not is_passive_aggressive('')  # Edge case: empty email
    assert is_passive_aggressive('I believe you overlooked this detail.')
    assert not is_passive_aggressive('Great job on the project!')
    assert is_passive_aggressive('It appears that the deadline has been missed.')
    assert not is_passive_aggressive('Have a nice day!')
    assert is_passive_aggressive('I noticed some inconsistencies in the report.')
    assert not is_passive_aggressive('Looking forward to our next meeting.')
    assert is_passive_aggressive('It looks like we need to discuss this further.')
    assert not is_passive_aggressive('Thank you for your hard work.')
    assert is_passive_aggressive('I think there was a miscommunication earlier.')
