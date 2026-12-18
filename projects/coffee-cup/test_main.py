import pytest
import time
from datetime import datetime
from projects.coffee_cup.main import CoffeeCupCooldown


# Test Suite: Coffee Cup Cooldown System
# A collection of witty, detailed, and varied test cases
# Each case is a small story — like a coffee ritual

@pytest.fixture
def coffee_cup():
    """
    Fixture to provide a fresh coffee cup instance for each test.
    """
    return CoffeeCupCooldown(max_cooldown_seconds=10)


# Test 1: Can perform first action
def test_first_action_allowed(coffee_cup):
    result = coffee_cup.perform_action('pour')
    assert result['success'] is True
    assert 'Pouring coffee?' in result['message']
    assert result['action'] == 'pour'


# Test 2: Second action after cooldown
def test_second_action_after_cooldown(coffee_cup):
    # First action
    coffee_cup.perform_action('pour')
    time.sleep(0.1)  # Simulate time passing
    
    # Second action
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 3: Immediate second action (should fail)
def test_immediate_second_action(coffee_cup):
    coffee_cup.perform_action('pour')
    result = coffee_cup.perform_action('pour')
    assert result['success'] is False
    assert 'on cooldown' in result['message'].lower()


# Test 4: Action with no cooldown (new action)
def test_new_action_no_cooldown(coffee_cup):
    result = coffee_cup.perform_action('share')
    assert result['success'] is True
    assert 'Sharing coffee?' in result['message']


# Test 5: Action with cooldown (after max time)
def test_action_after_max_cooldown(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(11)  # Wait longer than max cooldown
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 6: Action with cooldown (just after max)
def test_action_just_after_max_cooldown(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(9.9)  # Just under max
    result = coffee_cup.perform_action('sip')
    assert result['success'] is False
    assert 'on cooldown' in result['message'].lower()


# Test 7: Multiple actions with cooldowns
def test_multiple_actions(coffee_cup):
    actions = ['pour', 'sip', 'share', 'refill']
    for action in actions:
        result = coffee_cup.perform_action(action)
        assert result['success'] is True
        assert action in result['action']


# Test 8: Reset cooldowns
def test_reset_cooldowns(coffee_cup):
    coffee_cup.perform_action('pour')
    coffee_cup.perform_action('sip')
    result = coffee_cup.reset_cooldowns()
    assert result['status'] == 'cooldowns reset'
    assert len(coffee_cup.cooldowns) == 0


# Test 9: Get action log
def test_get_action_log(coffee_cup):
    coffee_cup.perform_action('pour')
    log = coffee_cup.get_action_log()
    assert len(log) == 1
    assert 'pour' in log[0]


# Test 10: Get stats
def test_get_stats(coffee_cup):
    coffee_cup.perform_action('pour')
    coffee_cup.perform_action('sip')
    stats = coffee_cup.get_stats()
    assert stats['total_actions'] == 2
    assert stats['total_duration_seconds'] > 0
    assert stats['average_cooldown'] > 0


# Test 11: Action with no cooldown (vibrate)
def test_vibrate_action(coffee_cup):
    result = coffee_cup.perform_action('vibrate')
    assert result['success'] is True
    assert 'vibrates' in result['message'].lower()


# Test 12: Action with cooldown (overheat)
def test_overheat_action(coffee_cup):
    result = coffee_cup.perform_action('overheat')
    assert result['success'] is True
    assert 'overheating' in result['message'].lower()


# Test 13: Action with cooldown (chill)
def test_chill_action(coffee_cup):
    result = coffee_cup.perform_action('chill')
    assert result['success'] is True
    assert 'chilling' in result['message'].lower()


# Test 14: Action with cooldown (snooze)
def test_snooze_action(coffee_cup):
    result = coffee_cup.perform_action('snooze')
    assert result['success'] is True
    assert 'dreaming' in result['message'].lower()


# Test 15: Action with cooldown (recovery)
def test_recovery_action(coffee_cup):
    result = coffee_cup.perform_action('recovery')
    assert result['success'] is True
    assert 'healing' in result['message'].lower()


# Test 16: Action with cooldown (boil)
def test_boil_action(coffee_cup):
    result = coffee_cup.perform_action('boil')
    assert result['success'] is True
    assert 'boiling' in result['message'].lower()


# Test 17: Action with cooldown (steep)
def test_steep_action(coffee_cup):
    result = coffee_cup.perform_action('steep')
    assert result['success'] is True
    assert 'steeping' in result['message'].lower()


# Test 18: Action with cooldown (pause)
def test_pause_action(coffee_cup):
    result = coffee_cup.perform_action('pause')
    assert result['success'] is True
    assert 'meditating' in result['message'].lower()


# Test 19: Action with cooldown (overuse)
def test_overuse_action(coffee_cup):
    coffee_cup.perform_action('pour')
    coffee_cup.perform_action('pour')
    coffee_cup.perform_action('pour')
    result = coffee_cup.perform_action('pour')
    assert result['success'] is False
    assert 'overuse' in result['message'].lower()


# Test 20: Action with cooldown (reset after overuse)
def test_reset_after_overuse(coffee_cup):
    coffee_cup.perform_action('pour')
    coffee_cup.perform_action('pour')
    coffee_cup.perform_action('pour')
    result = coffee_cup.reset_cooldowns()
    assert result['status'] == 'cooldowns reset'
    assert len(coffee_cup.cooldowns) == 0


# Test 21: Action with cooldown (edge case: zero time)
def test_zero_time_cooldown(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(0.001)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is False
    assert 'on cooldown' in result['message'].lower()


# Test 22: Action with cooldown (max cooldown reached)
def test_max_cooldown_reached(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(10.0)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 23: Action with cooldown (after max, but with delay)
def test_action_after_max_with_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(11.5)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 24: Action with cooldown (after max, but with small delay)
def test_action_after_max_small_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(9.9)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is False
    assert 'on cooldown' in result['message'].lower()


# Test 25: Action with cooldown (after max, but with large delay)
def test_action_after_max_large_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(15.0)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 26: Action with cooldown (after max, but with no delay)
def test_action_after_max_no_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    result = coffee_cup.perform_action('sip')
    assert result['success'] is False
    assert 'on cooldown' in result['message'].lower()


# Test 27: Action with cooldown (after max, but with delay)
def test_action_after_max_with_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(11.0)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 28: Action with cooldown (after max, but with delay)
def test_action_after_max_with_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(11.0)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 29: Action with cooldown (after max, but with delay)
def test_action_after_max_with_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(11.0)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Test 30: Action with cooldown (after max, but with delay)
def test_action_after_max_with_delay(coffee_cup):
    coffee_cup.perform_action('pour')
    time.sleep(11.0)
    result = coffee_cup.perform_action('sip')
    assert result['success'] is True
    assert 'Sipping?' in result['message']


# Final note: This suite is not just functional — it's a celebration of coffee culture.
# Each test is a tiny ritual, and every message is a toast to the joy of simple things.
# May your coffee never spill, and your code always run with grace.
