import pytest
from main import detect_compliance_incidents

# Test case 1: Input with hydration mention → should return incident
def test_forgot_to_drink_water():
    input_logs = ['forgot to drink water']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 2: Input with desk item mention → should return incident
def test_left_coffee_on_desk():
    input_logs = ['left coffee on desk']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 3: Input with no relevant keywords → should return empty message with disclaimer
def test_meeting_notes():
    input_logs = ['meeting notes', 'good morning']
    expected = ['No incidents detected. I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 4: Multiple logs with hydration or desk items → should return multiple incidents + disclaimer
def test_multiple_incidents():
    input_logs = ['left coffee on desk', 'forgot to drink water']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected

# Test case 5: Mixed keywords including 'bottle' and 'spilled' → should trigger incident
def test_water_bottle_was_full():
    input_logs = ['coffee spilled on report', 'water bottle was full']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected

# Test case 6: Case-insensitive matching
def test_case_insensitive():
    input_logs = ['WATER BOTTLE FULL', 'COFFEE ON DESK']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected

# Test case 7: Edge case — no keywords at all
def test_no_keywords():
    input_logs = ['how are you?', 'let’s go for a walk']
    expected = ['No incidents detected. I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 8: Empty input → should return no incidents with disclaimer
def test_empty_input():
    input_logs = []
    expected = ['No incidents detected. I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 9: Single log with 'cup' → should trigger incident
def test_cup_mention():
    input_logs = ['I left my cup on the desk']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected

# Test case 10: 'spilled' triggers hydration incident
def test_spilled_coffee():
    input_logs = ['coffee spilled on report']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected

# Test case 11: Empty string input (malformed) → should return no incidents with disclaimer
def test_empty_string_input():
    input_logs = ['']
    expected = ['No incidents detected. I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 12: Multiple logs with no hydration or desk references → should return no incidents with disclaimer
def test_no_hydration_or_desk():
    input_logs = ['discussed project timeline', 'reviewed budget', 'planned next steps']
    expected = ['No incidents detected. I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

# Test case 13: Input with 'glass' or 'mug' → should trigger incident
def test_glass_or_mug():
    input_logs = ['I dropped my glass', 'mug left on table']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected

# Test case 14: Input with 'left' and 'on' → triggers desk/hydration incident
def test_left_on_desk():
    input_logs = ['left my cup on the desk']
    expected = [
        'Level 5 Incident: Team Lead: Water Hydration Protocol Violation',
        'I'm sorry.'
    ]
    assert detect_compliance_incidents(input_logs) == expected