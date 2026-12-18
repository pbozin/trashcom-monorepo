import time
from typing import List, Dict, Any


# Coffee Cup Cooldown System
# A witty, caffeinated engine that ensures no one gets too excited too fast
# (because over-excitement leads to spilled coffee and existential dread)

class CoffeeCupCooldown:
    """
    A class that manages cooldowns for coffee cup actions.
    Each action (like pouring, sipping, or sharing) has a cooldown.
    The system is playful, with witty messages and a sense of rhythm.
    """
    
    def __init__(self, max_cooldown_seconds: int = 30):
        self.max_cooldown_seconds = max_cooldown_seconds
        self.last_action_time: float = 0
        self.action_log: List[str] = []
        self.cooldowns: Dict[str, float] = {}
        
    def _get_witty_message(self, action: str) -> str:
        """
        Returns a witty, playful message based on the action.
        """
        messages = {
            'pour': 'Pouring coffee? That’s a full-blown ritual — don’t rush it, friend.',
            'sip': 'Sipping? You’ve just unlocked the art of mindful existence.',
            'share': 'Sharing coffee? That’s not just a habit — it’s a revolution.',
            'spill': 'Oh no! A spill. The universe has spoken. Now you must rebuild with grace.',
            'refill': 'Refilling? You’re not just drinking coffee — you’re rebalancing the cosmos.',
            'overheat': 'The coffee is overheating. It’s not just hot — it’s angry.',
            'cool': 'Cooling down? That’s when the coffee learns to breathe.',
            'reset': 'Resetting? Like a phoenix, the coffee rises again — unspilled, unbroken.',
            'pause': 'Pausing? The coffee is now meditating. It will return with wisdom.',
            'overuse': 'Overuse? The coffee is now a ghost — it’s been spilled too many times.',
            'recovery': 'Recovery mode? The coffee is healing — slowly, like a good memory.',
            'vibrate': 'The cup vibrates? It’s not coffee — it’s a sentient being with feelings.',
            'snooze': 'Snooze? The coffee is now dreaming of latte art.',
            'chill': 'Chilling? The coffee is now a chilled memory — sweet, but distant.',
            'boil': 'Boiling? The coffee is now a storm — it’s not safe to touch.',
            'steep': 'Steeping? That’s when coffee learns to listen to its own soul.',
            """
        }
        return messages.get(action, f'You did {action} — a bold move, but the coffee might not agree.')
    
    def can_perform_action(self, action: str) -> bool:
        """
        Checks if the given action can be performed based on cooldown.
        Returns True if allowed, False otherwise.
        """
        current_time = time.time()
        if action not in self.cooldowns:
            self.cooldowns[action] = current_time
            return True
        
        last_action_time = self.cooldowns[action]
        elapsed = current_time - last_action_time
        
        if elapsed >= self.max_cooldown_seconds:
            self.cooldowns[action] = current_time
            return True
        
        return False
    
    def perform_action(self, action: str) -> Dict[str, Any]:
        """
        Performs an action with cooldown enforcement and returns a rich response.
        """
        if not self.can_perform_action(action):
            return {
                'success': False,
                'message': f'Action `{action}` is on cooldown. Wait a bit more — the coffee is still warm with emotion.',
                'current_cooldown': self.max_cooldown_seconds,
                'last_action': self.cooldowns.get(action, 'unknown')
            }
        
        current_time = time.time()
        self.cooldowns[action] = current_time
        
        witty_message = self._get_witty_message(action)
        
        return {
            'success': True,
            'action': action,
            'message': witty_message,
            'timestamp': current_time,
            'cooldown_duration': self.max_cooldown_seconds,
            'log_entry': f'[{current_time:.3f}] {witty_message}'
        }
    
    def get_action_log(self) -> List[str]:
        """
        Returns the full log of all actions performed.
        """
        return self.action_log.copy()
    
    def reset_cooldowns(self):
        """
        Resets all cooldowns to now — like a fresh start.
        """
        self.cooldowns.clear()
        self.last_action_time = time.time()
        self.action_log.clear()
        return {'status': 'cooldowns reset', 'message': 'The coffee is now brand new — no memory of spills.'}
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Returns a summary of cooldown usage.
        """
        total_actions = len(self.cooldowns)
        total_duration = sum(
            time.time() - self.cooldowns[action] for action in self.cooldowns
        ) if self.cooldowns else 0
        
        return {
            'total_actions': total_actions,
            'total_duration_seconds': total_duration,
            'average_cooldown': total_duration / total_actions if total_actions > 0 else 0,
            'max_cooldown': self.max_cooldown_seconds,
            'actions_performed': len(self.action_log)
        }

# Global coffee cup instance (for testing)
coffee_cup = CoffeeCupCooldown(max_cooldown_seconds=30)

# Export for use in other modules
__all__ = ['CoffeeCupCooldown']
