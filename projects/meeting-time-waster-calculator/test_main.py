import pytest
from main import calculate_wasted_time, suggest_alternative_activity

def test_calculate_wasted_time():
    assert calculate_wasted_time([60, 90]) == 150
    assert calculate_wasted_time([30, 45, 75]) == 150
    assert calculate_wasted_time([]) == 0

def test_suggest_alternative_activity():
    assert suggest_alternative_activity(30) == 'Less than an hour? Keep focused!'
    assert suggest_alternative_activity(90) == 'Try meditation or a short walk.'
    assert suggest_alternative_activity(180) == 'Consider reading a book or learning a new skill.'
    assert suggest_alternative_activity(360) == 'Maybe it's time for a full day off.'
