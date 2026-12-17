# test_main.py
import time
from main import CoffeeCup

def test_coffee_cup_cooldown(monkeypatch):
    cup = CoffeeCup()
    # First sip should be allowed immediately
    assert cup.sip() == 'Enjoy your sip!'
    # Simulate a 2-minute wait
    time.sleep(120)
    # Second sip should be allowed after cooldown
    assert cup.sip() == 'Enjoy your sip!'
    # Simulate an immediate third sip attempt
    assert cup.sip().startswith('Please wait')
