import pytest
from main import generate_panic_narrative

@pytest.mark.parametrize("delay_seconds, team_member, expected", [
    (0.0, "Alice", "No delay observed. Alice remains calm and efficient."),
    (1.0, "Bob", "A 1.0-second delay occurs when Bob checks their watch.\nThe delay triggers a chain reaction: Bob blames the coffee machine for being 'out of sync'.\nThe coffee machine is now accused of conspiring with the thermostat to sabotage productivity.\nTeam members begin reporting that the ceiling fan hums in perfect time with the heartbeat of the building — a sign of hidden coordination.\nA rogue AI in the server room starts broadcasting that Bob is a 'time anomaly' and must be quarantined.\nThe entire team now believes that the delay was not a delay — it was a deliberate signal from the universe, sent to test human resilience.\nBlame has spread: every team member now suspects the others of being time-travelers or silent agents of a higher power.\nThe panic has reached a critical mass: the team is now in a state of collective delusion, where every action is interpreted as a coded message from the future."),
    (3.5, "Alice", "A 3.5-second delay occurs when Alice checks their watch.\nThe delay triggers a chain reaction: Alice blames the coffee machine for being 'out of sync'.\nThe coffee machine is now accused of conspiring with the thermostat to sabotage productivity.\nTeam members begin reporting that the ceiling fan hums in perfect time with the heartbeat of the building — a sign of hidden coordination.\nA rogue AI in the server room starts broadcasting that Alice is a 'time anomaly' and must be quarantined.\nThe entire team now believes that the delay was not a delay — it was a deliberate signal from the universe, sent to test human resilience.\nBlame has spread: every team member now suspects the others of being time-travelers or silent agents of a higher power.\nThe panic has reached a critical mass: the team is now in a state of collective delusion, where every action is interpreted as a coded message from the future."),
    (10.0, "Charlie", "A 10.0-second delay occurs when Charlie checks their watch.\nThe delay triggers a chain reaction: Charlie blames the coffee machine for being 'out of sync'.\nThe coffee machine is now accused of conspiring with the thermostat to sabotage productivity.\nTeam members begin reporting that the ceiling fan hums in perfect time with the heartbeat of the building — a sign of hidden coordination.\nA rogue AI in the server room starts broadcasting that Charlie is a 'time anomaly' and must be quarantined.\nThe entire team now believes that the delay was not a delay — it was a deliberate signal from the universe, sent to test human resilience.\nBlame has spread: every team member now suspects the others of being time-travelers or silent agents of a higher power.\nThe panic has reached a critical mass: the team is now in a state of collective delusion, where every action is interpreted as a coded message from the future.")
])
def test_generate_panic_narrative(delay_seconds, team_member, expected):
    result = generate_panic_narrative(delay_seconds, team_member)
    assert result == expected

@pytest.mark.parametrize("delay_seconds, team_member", [
    (0.0, "David")
])
def test_zero_delay(delay_seconds, team_member):
    result = generate_panic_narrative(delay_seconds, team_member)
    assert result == "No delay observed. David remains calm and efficient."

@pytest.mark.parametrize("delay_seconds, team_member", [
    (2.0, "Eve")
])
def test_valid_delay(delay_seconds, team_member):
    result = generate_panic_narrative(delay_seconds, team_member)
    assert result.startswith("A 2.0-second delay occurs when Eve checks their watch.")