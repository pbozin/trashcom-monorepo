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
def test_cooldown_edge_case():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=5, seconds=-1)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 59 seconds before sipping again.' in str(excinfo.value)
def test_exact_5_minutes():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=5)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 0 seconds before sipping again.' in str(excinfo.value)
def test_cooldown_over():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=6)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_multiple_sips():
    cup = CoffeeCup()
    for _ in range(3):
        cup.sip()
        assert isinstance(cup.last_sip_time, datetime)
def test_immediate_sip_after_cooldown():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=5)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 0 seconds before sipping again.' in str(excinfo.value)
    cup.last_sip_time += timedelta(seconds=1)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_long_break():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(hours=1)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_no_last_sip_time():
    cup = CoffeeCup()
    cup.last_sip_time = None
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
def test_cooldown_with_seconds():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=4, seconds=30)
    with pytest.raises(Exception) as excinfo:
        cup.sip()
    assert 'Cooldown period not over. Wait 0 minutes and 30 seconds before sipping again.' in str(excinfo.value)
