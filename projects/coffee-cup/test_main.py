import pytest
from main import CoffeeCup

def test_first_sip_always_allowed():
    cup = CoffeeCup()
    assert cup.sip(0) is True

def test_second_sip_after_cooldown_allowed():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(300) is True  # 5 minutes = 300 seconds

def test_second_sip_before_cooldown_denied():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(240) is False  # 4 minutes = 240 seconds

def test_multiple_sips_with_proper_cooldowns():
    cup = CoffeeCup()
    assert cup.sip(0) is True
    assert cup.sip(300) is True
    assert cup.sip(600) is True

def test_sip_at_exact_cooldown_boundary():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(299) is False  # Just under 5 minutes
    assert cup.sip(300) is True   # Exactly 5 minutes

def test_cooldown_resets_after_each_sip():
    cup = CoffeeCup()
    cup.sip(0)
    cup.sip(300)
    assert cup.sip(600) is True
    assert cup.sip(900) is True

def test_sip_before_first_sip():
    cup = CoffeeCup()
    assert cup.sip(0) is True
    assert cup.sip(100) is True  # Even though 100 < 300, it's the first sip

def test_large_time_gap():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(10000) is True

def test_zero_cooldown():
    cup = CoffeeCup(cooldown_minutes=0)
    assert cup.sip(0) is True
    assert cup.sip(0) is True

    

def test_negative_timestamps():
    cup = CoffeeCup()
    cup.sip(-100)
    assert cup.sip(-50) is False
    assert cup.sip(0) is True

def test_cooldown_with_fractional_seconds():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(299.9) is False
    assert cup.sip(300.1) is True

def test_sip_at_cooldown_edge_case():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(299.999) is False
    assert cup.sip(300.001) is True

def test_multiple_consecutive_sips():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(300) is True
    assert cup.sip(600) is True
    assert cup.sip(900) is True
    assert cup.sip(1200) is True

def test_sip_after_long_pause():
    cup = CoffeeCup()
    cup.sip(0)
    cup.sip(300)
    assert cup.sip(10000) is True

def test_sip_at_zero_timestamp():
    cup = CoffeeCup()
    assert cup.sip(0) is True
    assert cup.sip(0) is True  # First sip at 0, second at 0
