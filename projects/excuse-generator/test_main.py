import pytest
from main import generate_excuse

# Test cases for valid inputs
@pytest.mark.parametrize("input_reason,expected_output", [
    ('network issues', '2024-04-05T14:30:00Z\nDue to unforeseen interdepartmental alignment challenges, the requested action has been deferred to a subsequent operational window.\nSincerely, A Member of the Operations Team.'),
    ('lunch break', '2024-04-05T14:30:00Z\nThe team has experienced a natural midday pause in workflow coordination, which has resulted in a temporary suspension of scheduled deliverables.\nSincerely, A Member of the Operations Team.'),
    ('personal matters', '2024-04-05T14:30:00Z\nAn unforeseen personal circumstance has necessitated a temporary realignment of operational priorities.\nSincerely, A Member of the Operations Team.'),
    ('meeting', '2024-04-05T14:30:00Z\nA critical cross-functional meeting has been rescheduled to accommodate emergent strategic priorities.\nSincerely, A Member of the Operations Team.'),
    ('illness', '2024-04-05T14:30:00Z\nAn unexpected health-related incident has prompted a temporary reallocation of responsibilities within the operational framework.\nSincerely, A Member of the Operations Team.'),
    ('family emergency', '2024-04-05T14:30:00Z\nA sudden family emergency has required immediate attention, resulting in a temporary deviation from scheduled workflow protocols.\nSincerely, A Member of the Operations Team.'),
    ('travel', '2024-04-05T14:30:00Z\nA pre-arranged travel itinerary has been adjusted to accommodate unforeseen logistical constraints.\nSincerely, A Member of the Operations Team.'),
    ('technical failure', '2024-04-05T14:30:00Z\nA cascading technical failure across multiple subsystems has necessitated a full system recalibration.\nSincerely, A Member of the Operations Team.'),
    ('holiday', '2024-04-05T14:30:00Z\nThe team has observed a natural workflow pause in alignment with established seasonal operational rhythms.\nSincerely, A Member of the Operations Team.'),
    ('unplanned downtime', '2024-04-05T14:30:00Z\nAn unforeseen system-wide downtime has resulted in a temporary suspension of all scheduled activities.\nSincerely, A Member of the Operations Team.')
])
def test_generate_excuse_with_valid_input(input_reason, expected_output):
    result = generate_excuse(input_reason)
    assert result == expected_output

# Test case for empty input
def test_generate_excuse_with_empty_input():
    result = generate_excuse('')
    assert result == '2024-04-05T14:30:00Z\nAn unforeseen operational disruption has necessitated a temporary realignment of deliverables and timelines.\nSincerely, A Member of the Operations Team.'

# Test case for invalid input (non-existent reason)
def test_generate_excuse_with_invalid_input():
    result = generate_excuse('made-up reason')
    assert result == '2024-04-05T14:30:00Z\nAn unforeseen operational disruption has necessitated a temporary realignment of deliverables and timelines.\nSincerely, A Member of the Operations Team.'