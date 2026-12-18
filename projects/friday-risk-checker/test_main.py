import random
from unittest.mock import patch

from main import calculate_risk_level

def test_critical_risk():
    # Test critical risk level (score >= 9)
    assert calculate_risk_level(10, 10, 10) == ("Critical: Deploy at your own risk — the universe is watching", "🌌")
    assert calculate_risk_level(9, 10, 10) == ("Critical: Deploy at your own risk — the universe is watching", "🌌")

def test_high_risk():
    # Test high risk level (7.5 <= score < 9)
    assert calculate_risk_level(8, 9, 10) == ("High: You're walking on thin ice — don't blame us if it breaks", "⚠️")
    assert calculate_risk_level(7, 8, 9) == ("High: You're walking on thin ice — don't blame us if it breaks", "⚠️")

def test_moderate_risk():
    # Test moderate risk level (6 <= score < 7.5)
    assert calculate_risk_level(6, 7, 8) == ("Moderate: Proceed with caution — your team's sanity is at stake", "😐")
    assert calculate_risk_level(5, 6, 7) == ("Moderate: Proceed with caution — your team's sanity is at stake", "😐")

def test_low_risk():
    # Test low risk level (4.5 <= score < 6)
    assert calculate_risk_level(4, 5, 6) == ("Low: You're doing fine — but maybe skip the Friday drinks", "✅")
    assert calculate_risk_level(3, 4, 5) == ("Low: You're doing fine — but maybe skip the Friday drinks", "✅")

def test_minimal_risk():
    # Test minimal risk level (score < 4.5)
    assert calculate_risk_level(2, 3, 4) == ("Minimal: Safe to deploy — your team is on cloud nine", "😊")
    assert calculate_risk_level(1, 2, 3) == ("Minimal: Safe to deploy — your team is on cloud nine", "😊")

def test_input_validation():
    # Test input validation
    try:
        calculate_risk_level(0, 5, 5)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
    
    try:
        calculate_risk_level(5, 11, 5)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
    
    try:
        calculate_risk_level(5, 5, 0)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass

def test_edge_cases():
    # Test edge cases
    assert calculate_risk_level(1, 1, 1) == ("Minimal: Safe to deploy — your team is on cloud nine", "😊")
    assert calculate_risk_level(10, 10, 10) == ("Critical: Deploy at your own risk — the universe is watching", "🌌")
    
    # Test exact boundaries
    assert calculate_risk_level(7, 8, 9) == ("High: You're walking on thin ice — don't blame us if it breaks", "⚠️")
    assert calculate_risk_level(6, 7, 8) == ("Moderate: Proceed with caution — your team's sanity is at stake", "😐")
    assert calculate_risk_level(4, 5, 6) == ("Low: You're doing fine — but maybe skip the Friday drinks", "✅")
    assert calculate_risk_level(3, 4, 5) == ("Low: You're doing fine — but maybe skip the Friday drinks", "✅")
    assert calculate_risk_level(2, 3, 4) == ("Minimal: Safe to deploy — your team is on cloud nine", "😊")
    assert calculate_risk_level(1, 2, 3) == ("Minimal: Safe to deploy — your team is on cloud nine", "😊")
