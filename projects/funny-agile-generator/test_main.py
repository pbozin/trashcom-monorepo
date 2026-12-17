# projects/funny-agile-generator/test_main.py
import pytest
from main import generate_agile_buzzword, sip
from datetime import timedelta

def test_generate_agile_buzzword():
    buzzword = generate_agile_buzzword()
    assert isinstance(buzzword, str)
    parts = buzzword.split()
    assert len(parts) == 2
    assert parts[0].isalpha() and parts[1].isalpha()

@pytest.mark.parametrize('cooldown_time', [
    timedelta(seconds=0),
    timedelta(minutes=4, seconds=59),
    timedelta(minutes=4, seconds=30),
    timedelta(minutes=3),
    timedelta(minutes=2, seconds=30),
    timedelta(minutes=1, seconds=45),
    timedelta(seconds=30),
])
def test_cooldown_edge_case(cooldown_time):
    remaining = sip(cooldown_time)
    assert remaining > 0

@pytest.mark.parametrize('cooldown_time', [
    timedelta(minutes=5),
    timedelta(minutes=5, seconds=1),
])
def test_exact_5_minutes(cooldown_time):
    with pytest.raises(AssertionError):
        sip(cooldown_time)
