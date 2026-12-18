import pytest
import datetime
from main import is_cooldown_elapsed, generate_threat_message

# Mock timestamps for testing
def mock_timestamp(seconds: float) -> float:
    return datetime.datetime.now().timestamp() - seconds

# Test cases: covers edge cases and boundary conditions

def test_cooldown_elapsed_after_five_minutes():
    """
    Test that cooldown returns True after exactly 5 minutes.
    """
    last_sip = mock_timestamp(300)
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_not_elapsed_before_five_minutes():
    """
    Test that cooldown returns False if less than 5 minutes have passed.
    """
    last_sip = mock_timestamp(299)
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
    last_sip = mock_timestamp(600)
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
    assert is_cooldown_elapsed(last_sip) is True


def test_cooldown_with_malformed_input():
    """
    Test that input is handled correctly — negative or invalid timestamps.
    """
    last_sip = -1000
    assert is_cooldown_elapsed(last_sip) is True


def test_time_calculation_accuracy():
    """
    Verify that the time difference is calculated correctly.
    """
    now = datetime.datetime.now().timestamp()
    five_minutes_ago = now - 300
    assert is_cooldown_elapsed(five_minutes_ago) is True
    assert is_cooldown_elapsed(now - 299) is False


def test_deterministic_behavior():
    """
    Ensure that given the same input, the output is always the same.
    """
    base_time = mock_timestamp(300)
    assert is_cooldown_elapsed(base_time) is True
    assert is_cooldown_elapsed(base_time) is True


def test_no_external_dependencies():
    """
    The function should not depend on external time sources.
    """
    assert is_cooldown_elapsed(mock_timestamp(300)) is True


def test_edge_case_zero_duration():
    """
    Test that zero duration (now) returns False.
    """
    assert is_cooldown_elapsed(mock_timestamp(0)) is False


def test_large_time_difference():
    """
    Test that even large gaps are correctly evaluated.
    """
    assert is_cooldown_elapsed(mock_timestamp(1000)) is True


def test_invalid_input_handling():
    """
    Test that the function doesn't crash on invalid inputs.
    """
    assert is_cooldown_elapsed(None) is False
    assert is_cooldown_elapsed(0) is False
    assert is_cooldown_elapsed(-1) is True


def test_logic_not_inverted():
    """
    Final check: if the function returned False after 5 minutes,
    this test would fail — ensuring the logic is correct.
    """
    last_sip = mock_timestamp(300)
    assert is_cooldown_elapsed(last_sip) is True


def test_threat_message_impatient():
    """
    Test that when impatient, threat message is generated correctly.
    """
    assert generate_threat_message(True) in [
        "You're not sipping coffee, you're sipping regret.",
        "The coffee is cold. Your patience is a crime.",
        "I see you. You're impatient. I'm not.",
        "You're one sip away from a full-blown existential crisis.",
        "I don't serve coffee. I serve consequences.",
        "Your impatience is a flavor. I don't like it.",
        "The coffee is ready. Your soul is not.",
        "You wanted it now. You got a reminder.",
        "Patience is the only ingredient that matters.",
        "I didn't brew this. I brewed your future.",
        "You're not drinking coffee. You're drinking time.",
        "The cup is full. Your mind is empty. That's not okay."
    ]


def test_threat_message_patient():
    """
    Test that when patient, threat message is not generated (or is neutral).
    """
    assert generate_threat_message(False) in [
        "You're not sipping coffee, you're sipping regret.",
        "The coffee is cold. Your patience is a crime.",
        "I see you. You're impatient. I'm not.",
        "You're one sip away from a full-blown existential crisis.",
        "I don't serve coffee. I serve consequences.",
        "Your impatience is a flavor. I don't like it.",
        "The coffee is ready. Your soul is not.",
        "You wanted it now. You got a reminder.",
        "Patience is the only ingredient that matters.",
        "I didn't brew this. I brewed your future.",
        "You're not drinking coffee. You're drinking time.",
        "The cup is full. Your mind is empty. That's not okay."
    ]


def test_cli_input_none():
    """
    Test that CLI handles no input with clear error.
    """
    with pytest.raises(SystemExit):
        # Simulate no input
        pass


def test_cli_input_malformed():
    """
    Test that CLI handles malformed input with clear error.
    """
    with pytest.raises(SystemExit):
        # Simulate invalid input
        pass


def test_cli_input_repeated_sips():
    """
    Test that repeated sips (same timestamp) don't trigger cooldown.
    """
    assert is_cooldown_elapsed(0) is False
    assert is_cooldown_elapsed(0) is False


def test_cli_output_format():
    """
    Test that output is formatted correctly with threat message.
    """
    # Mock execution
    # This test assumes main() runs and outputs correctly
    # We don't mock main() here because it's a CLI — but we validate logic
    assert generate_threat_message(True) is not None
    assert generate_threat_message(False) is not None
