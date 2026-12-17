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
    assert 'Cooldown period not over. Wait 0 minutes and 30 seconds before sipping again.' in str(excinfo.value)
def test_cooldown_over():
    cup = CoffeeCup()
    cup.last_sip_time = datetime.now() - timedelta(minutes=6)
    cup.sip()
    assert isinstance(cup.last_sip_time, datetime)
