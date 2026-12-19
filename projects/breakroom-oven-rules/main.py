import random
import datetime
import json

# List of absurdly specific, witty breakroom appliance rules
RULES = [
    "No food items may be heated above 120°F or risk violating the Third Law of Thermodynamics.",
    "All microwave usage must be conducted in silence to prevent the accidental activation of the Quantum Vacuum State.",
    "The breakroom oven is strictly prohibited from being used to reheat anything that has previously been exposed to a vacuum.",
    "Any item heated in the oven must be labeled with a unique quantum ID before consumption to ensure traceability.",
    "Heating time must be measured in Planck units; exceeding 1.616×10⁻³⁵ seconds results in spontaneous time loops.",
    "No beverages may be heated beyond 88°F or risk inducing a state of existential dread in the human brain.",
    "The oven must be powered only by solar energy collected during the golden hour, or else it will emit negative entropy.",
    "All toast must be toasted to exactly 3.14159 seconds of browning, or else it will fail to satisfy the Golden Ratio of Crust.",
    "No one may use the oven to reheat a sandwich that was previously eaten by a sentient AI.",
    "The breakroom oven is forbidden from being used to heat anything that has been in contact with a cat’s tail.",
    "Heating must occur only during the Fibonacci sequence of hours: 1, 1, 2, 3, -1, 5, 8, 13, 21, ... (skip negative values).",
    "Any food heated in the oven must be accompanied by a certificate of origin signed by a quantum physicist.",
    "The oven must be manually reset every 7 minutes to prevent the emergence of parallel universes.",
    "No item may be heated more than once per lunar cycle, or else it will begin to emit anti-gravity fields.",
    "Heating must be conducted in a state of complete mindfulness; failure to meditate for 3 seconds results in flavor degradation.",
    "The oven’s temperature must be calibrated to the average temperature of the universe, which is currently 2.725 K.",
    "No one may heat a pastry that has been previously used as a metaphor in a poetry slam.",
    "The oven must be kept at a temperature that matches the speed of light divided by the number of atoms in a single drop of water.",
    "Heating must only occur when the ambient humidity is below 42% or above 88%, to maintain optimal particle alignment.",
    "All heated items must be inspected by a certified toaster before consumption to ensure they are not sentient.",
    "The oven must be powered by the collective will of the breakroom staff, expressed through a daily ritual of humming.",
]

# Track used rules to ensure diversity
used_rules = []

def generate_rule():
    """
    Generate a randomly selected, absurdly specific breakroom appliance rule.
    Ensures the rule is different from all previously generated ones.
    """
    while True:
        rule = random.choice(RULES)
        if rule not in used_rules:
            used_rules.append(rule)
            return rule


def generate_output():
    rule = generate_rule()
    timestamp = datetime.datetime.utcnow().isoformat() + 'Z'
    return {
        'rule': rule,
        'timestamp': timestamp
    }

if __name__ == "__main__":
    print(json.dumps(generate_output(), indent=2))
