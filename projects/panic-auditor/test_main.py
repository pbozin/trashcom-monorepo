import pytest
from main import detect_compliance_incidents

def test_forgot_to_drink_water():
    input_logs = ['forgot to drink water']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_left_coffee_on_desk():
    input_logs = ['left coffee on desk']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_meeting_notes():
    input_logs = ['meeting notes', 'good morning']
    expected = ['I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_multiple_incidents():
    input_logs = ['left coffee on desk', 'forgot to drink water']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_water_bottle_was_full():
    input_logs = ['coffee spilled on report', 'water bottle was full']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_case_insensitive():
    input_logs = ['WATER BOTTLE FULL', 'COFFEE ON DESK']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_no_keywords():
    input_logs = ['how are you?', 'let’s go for a walk']
    expected = ['I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_empty_input():
    input_logs = []
    expected = ['I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_cup_mention():
    input_logs = ['I left my cup on the desk']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_spilled_coffee():
    input_logs = ['coffee spilled on report']
    expected = ['Level 5 Incident: Team Lead: Water Hydration Protocol Violation', 'I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_empty_log():
    input_logs = ['']
    expected = ['I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected

def test_malformed_input():
    input_logs = ['--logs', 'invalid']
    expected = ['I'm sorry.']
    assert detect_compliance_incidents(input_logs) == expected