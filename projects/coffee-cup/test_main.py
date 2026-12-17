# test_main.py
import pytest
from main import sip_coffee

def test_sip_coffee_no_cooldown():
    assert sip_coffee() == True

def test_sip_coffee_with_cooldown():
    assert sip_coffee(cool_down=True) == False
