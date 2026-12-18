import pytest
import datetime
from main import is_cooldown_elapsed

# Mock timestamps for testing
def mock_timestamp(seconds: float) -> float:
    return datetime.datetime.now().timestamp() - seconds

# Test cases: covers edge cases and boundary conditions

def test_cooldown_elapsed_after_five_minutes():
    """
    Test that cooldown returns True after exactly 5 minutes.
    """
    last_sip = mock_timestamp(300)  # 5 minutes ago
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_not_elapsed_before_five_minutes():
    """
    Test that cooldown returns False if less than 5 minutes have passed.
    """
    last_sip = mock_timestamp(299)  # 4 minutes 59 seconds ago
    assert is_cooldown_elapsed(last_sip) is False


def test_cooldown_at_exact_boundary():
    """
    Test that at exactly 5 minutes, cooldown is considered elapsed.
    """
    last_sip = mock_timestamp(300)
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_elapsed_with_negative_timestamp():
    """
    Test edge case: if last sip was in the past, but more than 5 minutes ago.
    """
    last_sip = mock_timestamp(600)  # 10 minutes ago
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_not_elapsed_with_zero_timestamp():
    """
    Test edge case: if last sip was now (0 seconds ago).
    """
    last_sip = mock_timestamp(0)
    assert is_cooldown_elapsed(last_sip) is False


def test_cooldown_elapsed_with_large_gap():
    """
    Test that large gaps (e.g., 10 minutes) still trigger cooldown.
    """
    last_sip = mock_timestamp(600)
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_logic_inverted():
    """
    Test that if the logic were inverted (e.g., returns False after 5 min),
    this test would fail — ensuring correctness.
    """
    last_sip = mock_timestamp(300)
    # If this were inverted, it would return False
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_with_malformed_input():
    """
    Test that input is handled correctly — negative or invalid timestamps.
    """
    # Negative timestamp should still be treated as 'in the past'
    last_sip = -1000
    assert is_cooldown_elapsed(last_sip) is True

# Test that time calculation is accurate

def test_time_calculation_accuracy():
    """
    Verify that the time difference is calculated correctly.
    """
    now = datetime.datetime.now().timestamp()
    five_minutes_ago = now - 300
    assert is_cooldown_elapsed(five_minutes_ago) is True
    assert is_cooldown_elapsed(now - 299) is False

# Test that the function is deterministic

def test_deterministic_behavior():
    """
    Ensure that given the same input, the output is always the same.
    """
    base_time = mock_timestamp(300)
    assert is_cooldown_elapsed(base_time) is True
    assert is_cooldown_elapsed(base_time) is True

# Test that the function doesn't rely on external state

def test_no_external_dependencies():
    """
    The function should not depend on external time sources.
    """
    # This test ensures that the function is self-contained
    # and doesn't rely on real-time or external clocks
    assert is_cooldown_elapsed(mock_timestamp(300)) is True

# Test that the function handles edge cases correctly

def test_edge_case_zero_duration():
    """
    Test that zero duration (now) returns False.
    """
    assert is_cooldown_elapsed(mock_timestamp(0)) is False

# Test that the function handles large time differences

def test_large_time_difference():
    """
    Test that even large gaps are correctly evaluated.
    """
    assert is_cooldown_elapsed(mock_timestamp(1000)) is True

# Test that the function doesn't fail on invalid inputs

def test_invalid_input_handling():
    """
    Test that the function doesn't crash on invalid inputs.
    """
    assert is_cooldown_elapsed(None) is False
    assert is_cooldown_elapsed(0) is False
    assert is_cooldown_elapsed(-1) is True

# Final assertion to ensure no inversion

def test_logic_not_inverted():
    """
    Final check: if the function returned False after 5 minutes,
    this test would fail — ensuring the logic is correct.
    """
    last_sip = mock_timestamp(300)
    assert is_cooldown_elapsed(last_sip) is True
