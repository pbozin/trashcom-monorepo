# test_main.py
import pytest
from main import CoffeeCup

@pytest.fixture
def coffee_cup():
    return CoffeeCup()

def test_initial_sip(coffee_cup):
    assert coffee_cup.sip() == 'Sip successful! Enjoy your coffee.'

def test_sip_after_5_minutes(coffee_cup):
    time.sleep(301)
    assert coffee_cup.sip() == 'Sip successful! Enjoy your coffee.'

def test_sip_too_soon(coffee_cup):
    with pytest.raises(Exception) as exc_info:
        coffee_cup.sip()
    assert str(exc_info.value) == 'Please wait 5 minutes before sipping again.'
