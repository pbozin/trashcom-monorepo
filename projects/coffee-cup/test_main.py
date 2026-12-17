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
    assert cup.sip(299) is False
    assert cup.sip(300) is True
    assert cup.sip(599) is False
    assert cup.sip(600) is True

def test_large_time_gap_always_allowed():
    cup = CoffeeCup()
    cup.sip(0)
    assert cup.sip(10000) is True

def test_zero_cooldown_always_allowed():
    cup = CoffeeCup(cooldown_minutes=0)
    assert cup.sip(0) is True
    assert cup.sip(10000) is True

def test_negative_timestamps():
    cup = CoffeeCup()
    cup.sip(-100)
    assert cup.sip(-50) is False
    assert cup.sip(0) is True

def test_cooldown_of_one_minute():
    cup = CoffeeCup(cooldown_minutes=1)
    cup.sip(0)
    assert cup.sip(59) is False  # Just under 1 minute
    assert cup.sip(60) is True   # Exactly 1 minute

def test_cooldown_of_ten_minutes():
    cup = CoffeeCup(cooldown_minutes=10)
    cup.sip(0)
    assert cup.sip(599) is False  # Just under 10 minutes
    assert cup.sip(600) is True   # Exactly 10 minutes

def test_sip_sequence_with_varied_intervals():
    cup = CoffeeCup()
    results = [
        cup.sip(0),    # First sip
        cup.sip(100),  # Too soon
        cup.sip(300),  # Cooldown passed
        cup.sip(500),  # Too soon
        cup.sip(900),  # Cooldown passed
    ]
    assert results == [True, False, True, False, True]

def test_sip_at_timestamp_zero():
    cup = CoffeeCup()
    assert cup.sip(0) is True
    assert cup.sip(0) is False

def test_sip_at_timestamp_zero_with_large_cooldown():
    cup = CoffeeCup(cooldown_minutes=100)
    assert cup.sip(0) is True
    assert cup.sip(0) is False

def test_sip_at_timestamp_zero_with_zero_cooldown():
    cup = CoffeeCup(cooldown_minutes=0)
    assert cup.sip(0) is True
    assert cup.sip(0) is True

def test_sip_at_timestamp_zero_with_negative_cooldown():
    cup = CoffeeCup(cooldown_minutes=-1)
    assert cup.sip(0) is True
    assert cup.sip(0) is True
