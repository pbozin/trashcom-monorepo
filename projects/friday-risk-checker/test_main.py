import pytest
from main import calculate_risk_level

def test_critical_risk():
    assert calculate_risk_level(10, 10, 10) == (
        'Critical',
        'Deploy at your own risk — the universe is watching',
        '🌌'
    )

def test_high_risk():
    assert calculate_risk_level(9, 9, 8) == (
        'High',
        'You\'re walking on thin ice — proceed with extreme caution',
        '⚠️'
    )

def test_medium_risk():
    assert calculate_risk_level(8, 7, 7) == (
        'Medium',
        'The Friday spirit is strong — but watch your step',
        '🔥'
    )

def test_low_risk():
    assert calculate_risk_level(6, 6, 5) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_edge_cases():
    # Test edge case where score is exactly 4.5 (should be Low)
    assert calculate_risk_level(3, 4, 5) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )
    assert calculate_risk_level(4, 5, 4) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )
    assert calculate_risk_level(5, 4, 3) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_minimal_risk():
    assert calculate_risk_level(3, 3, 3) == (
        'Minimal',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_just_above_minimal():
    assert calculate_risk_level(4, 3, 3) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_just_below_low():
    assert calculate_risk_level(3, 3, 4) == (
        'Minimal',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_just_above_low():
    assert calculate_risk_level(5, 5, 5) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_just_below_medium():
    assert calculate_risk_level(6, 6, 4) == (
        'Low',
        'You\'re doing fine — but maybe skip the Friday drinks',
        '☕'
    )

def test_just_above_medium():
    assert calculate_risk_level(7, 7, 6) == (
        'Medium',
        'The Friday spirit is strong — but watch your step',
        '🔥'
    )

def test_just_below_high():
    assert calculate_risk_level(8, 7, 6) == (
        'Medium',
        'The Friday spirit is strong — but watch your step',
        '🔥'
    )

def test_just_above_high():
    assert calculate_risk_level(9, 8, 7) == (
        'High',
        'You\'re walking on thin ice — proceed with extreme caution',
        '⚠️'
    )

def test_just_below_critical():
    assert calculate_risk_level(10, 9, 8) == (
        'High',
        'You\'re walking on thin ice — proceed with extreme caution',
        '⚠️'
    )

def test_just_above_critical():
    assert calculate_risk_level(10, 10, 10) == (
        'Critical',
        'Deploy at your own risk — the universe is watching',
        '🌌'
    )
