def generate_panic_narrative(delay_seconds: float, team_member: str) -> str:
    """
    Generates a narrative that escalates from a simple delay to absurd blame events.
    The narrative reflects how small delays can amplify into team-wide panic.
    """
    if delay_seconds <= 0:
        return f"No delay observed. {team_member} remains calm and efficient."

    # Base escalation steps
    steps = [
        f"A {delay_seconds}-second delay occurs when {team_member} checks their watch.",
        f"The delay triggers a chain reaction: {team_member} blames the coffee machine for being 'out of sync'.",
        f"The coffee machine is now accused of conspiring with the thermostat to sabotage productivity.",
        f"Team members begin reporting that the ceiling fan hums in perfect time with the heartbeat of the building — a sign of hidden coordination.",
        f"A rogue AI in the server room starts broadcasting that {team_member} is a 'time anomaly' and must be quarantined.",
        f"The entire team now believes that the delay was not a delay — it was a deliberate signal from the universe, sent to test human resilience.",
        f"Blame has spread: every team member now suspects the others of being time-travelers or silent agents of a higher power.",
        f"The panic has reached a critical mass: the team is now in a state of collective delusion, where every action is interpreted as a coded message from the future.",
    ]

    return "\n".join(steps)

# Example usage (not part of public API)
if __name__ == "__main__":
    print(generate_panic_narrative(3.5, "Alice"))