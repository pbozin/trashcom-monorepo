import pytest
from main import CoffeeCup, datetime, timedelta
def test_first_sip():
    cup = CoffeeCup()
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_cooldown_period():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=4, seconds=59)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 1 second before sipping again.' in str(excinfo.value)
def test_cooldown_over():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=6)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_exact_5_minutes():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=5)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 0 seconds before sipping again.' in str(excinfo.value)
def test_just_under_cooldown():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=4, seconds=59)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 1 second before sipping again.' in str(excinfo.value)
def test_just_over_cooldown():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=5, seconds=1)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_multiple_sips_within_cooldown():
    cup = CoffeeCup()
    cup.sip()
    with pytest.raises(Exception):
        cup.sip()
def test_reset_after_cooldown():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=6)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_no_last_sip_time():
    cup = CoffeeCup()
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_cooldown_message_format():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=4, seconds=30)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 30 seconds before sipping again.' in str(excinfo.value)
