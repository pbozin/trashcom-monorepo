from typing import List

def validate_breakroom_usage(actions: List[dict]) -> List[dict]:
    """
    Validates breakroom appliance usage against policy rules.
    """
    violations = []
    for action in actions:
        timestamp = action.get("timestamp")
        appliance = action.get("appliance")
        duration = action.get("duration")
        
        # Rule 1: Coffee maker use after 3 PM
        if appliance == "coffee_maker" and timestamp >= 150000:
            violations.append({
                "action": action,
                "rule": "coffee_maker_after_3pm",
                "severity": "high"
            })
        
        # Rule 2: Microwave left on past 30 seconds
        if appliance == "microwave" and duration is not None and duration > 30:
            violations.append({
                "action": action,
                "rule": "microwave_left_on_too_long",
                "severity": "medium"
            })
    
    return violations

if __name__ == "__main__":
    # Example usage
    sample_actions = [
        {"timestamp": 150000, "appliance": "coffee_maker", "duration": 60},
        {"timestamp": 150001, "appliance": "microwave", "duration": 45},
        {"timestamp": 149999, "appliance": "coffee_maker", "duration": 30}
    ]
    print(validate_breakroom_usage(sample_actions))