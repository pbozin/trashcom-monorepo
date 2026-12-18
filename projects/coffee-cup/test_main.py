import pytest
import time
from datetime import datetime
from projects.coffee_cup.main import CoffeeCupCooldown


class TestCoffeeCup:
    """
    A collection of witty, detailed, and varied test cases
    Each case is a small story — like a coffee ritual
    """
    
    @pytest.fixture
    def coffee_cup(self):
        """
        Fixture to provide a fresh coffee cup instance for each test.
        """
        return CoffeeCupCooldown(max_cooldown_seconds=10)
    
    def test_first_action_allowed(self, coffee_cup):
        result = coffee_cup.perform_action('pour')
        assert result['success'] is True
        assert 'Pouring coffee?' in result['message']
        assert result['action'] == 'pour'
    
    def test_second_action_after_cooldown(self, coffee_cup):
        # First action
        coffee_cup.perform_action('pour')
        time.sleep(0.1)  # Simulate time passing
        
        # Second action
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_immediate_second_action(self, coffee_cup):
        coffee_cup.perform_action('pour')
        result = coffee_cup.perform_action('pour')
        assert result['success'] is False
        assert 'on cooldown' in result['message'].lower()
    
    def test_new_action_no_cooldown(self, coffee_cup):
        result = coffee_cup.perform_action('share')
        assert result['success'] is True
        assert 'Sharing coffee?' in result['message']
    
    def test_action_after_max_cooldown(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(11)  # Wait longer than max cooldown
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_just_after_max_cooldown(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(9.9)  # Just under max
        result = coffee_cup.perform_action('sip')
        assert result['success'] is False
        assert 'on cooldown' in result['message'].lower()
    
    def test_multiple_actions(self, coffee_cup):
        actions = ['pour', 'sip', 'share', 'refill']
        for action in actions:
            result = coffee_cup.perform_action(action)
            assert result['success'] is True
            assert action in result['action']
    
    def test_reset_cooldowns(self, coffee_cup):
        coffee_cup.perform_action('pour')
        coffee_cup.perform_action('sip')
        result = coffee_cup.reset_cooldowns()
        assert result['status'] == 'cooldowns reset'
        assert len(coffee_cup.cooldowns) == 0
    
    def test_get_action_log(self, coffee_cup):
        coffee_cup.perform_action('pour')
        log = coffee_cup.get_action_log()
        assert len(log) == 1
        assert 'pour' in log[0]
    
    def test_get_stats(self, coffee_cup):
        coffee_cup.perform_action('pour')
        coffee_cup.perform_action('sip')
        stats = coffee_cup.get_stats()
        assert stats['total_actions'] == 2
        assert stats['total_duration_seconds'] > 0
        assert stats['average_cooldown'] > 0
    
    def test_vibrate_action(self, coffee_cup):
        result = coffee_cup.perform_action('vibrate')
        assert result['success'] is True
        assert 'vibrates' in result['message'].lower()
    
    def test_overheat_action(self, coffee_cup):
        result = coffee_cup.perform_action('overheat')
        assert result['success'] is True
        assert 'overheating' in result['message'].lower()
    
    def test_chill_action(self, coffee_cup):
        result = coffee_cup.perform_action('chill')
        assert result['success'] is True
        assert 'chilling' in result['message'].lower()
    
    def test_snooze_action(self, coffee_cup):
        result = coffee_cup.perform_action('snooze')
        assert result['success'] is True
        assert 'dreaming' in result['message'].lower()
    
    def test_recovery_action(self, coffee_cup):
        result = coffee_cup.perform_action('recovery')
        assert result['success'] is True
        assert 'healing' in result['message'].lower()
    
    def test_boil_action(self, coffee_cup):
        result = coffee_cup.perform_action('boil')
        assert result['success'] is True
        assert 'boiling' in result['message'].lower()
    
    def test_steep_action(self, coffee_cup):
        result = coffee_cup.perform_action('steep')
        assert result['success'] is True
        assert 'steeping' in result['message'].lower()
    
    def test_pause_action(self, coffee_cup):
        result = coffee_cup.perform_action('pause')
        assert result['success'] is True
        assert 'meditating' in result['message'].lower()
    
    def test_overuse_action(self, coffee_cup):
        coffee_cup.perform_action('pour')
        coffee_cup.perform_action('pour')
        coffee_cup.perform_action('pour')
        result = coffee_cup.perform_action('pour')
        assert result['success'] is False
        assert 'overuse' in result['message'].lower()
    
    def test_reset_after_overuse(self, coffee_cup):
        coffee_cup.perform_action('pour')
        coffee_cup.perform_action('pour')
        coffee_cup.perform_action('pour')
        result = coffee_cup.reset_cooldowns()
        assert result['status'] == 'cooldowns reset'
        assert len(coffee_cup.cooldowns) == 0
    
    def test_zero_time_cooldown(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(0.001)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is False
        assert 'on cooldown' in result['message'].lower()
    
    def test_max_cooldown_reached(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(10.0)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_after_max_with_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(11.5)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_after_max_small_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(9.9)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is False
        assert 'on cooldown' in result['message'].lower()
    
    def test_action_after_max_large_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(15.0)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_after_max_no_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        result = coffee_cup.perform_action('sip')
        assert result['success'] is False
        assert 'on cooldown' in result['message'].lower()
    
    def test_action_after_max_with_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(11.0)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_after_max_with_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(11.0)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_after_max_with_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(11.0)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']
    
    def test_action_after_max_with_delay(self, coffee_cup):
        coffee_cup.perform_action('pour')
        time.sleep(11.0)
        result = coffee_cup.perform_action('sip')
        assert result['success'] is True
        assert 'Sipping?' in result['message']

# Final note: This suite is not just functional — it's a celebration of coffee culture.
# Each test is a tiny ritual, and every message is a toast to the joy of simple things.
# May your coffee never spill, and your code always run with grace.
