
import pytest
from main import generate_incident_report

def test_coffee_spilled_input():
    result = generate_incident_report('coffee spilled')
    assert result['incident_report']['initial_input'] == 'coffee spilled'
    assert len(result['incident_report']['cascade']) >= 3
    assert result['incident_report']['cascade'][0]['event'].startswith('coffee spilled')
    assert result['incident_report']['cascade'][1]['event'].startswith('Someone forgot to lock the door')
    assert result['incident_report']['cascade'][2]['event'].startswith('The moon is now in a bad mood')
    assert result['incident_report']['cascade'][3]['event'].startswith('The internet has been disconnected')


def test_email_sent_at_3am_input():
    result = generate_incident_report('email sent at 3am')
    assert result['incident_report']['initial_input'] == 'email sent at 3am'
    assert len(result['incident_report']['cascade']) >= 3
    assert result['incident_report']['cascade'][0]['event'].startswith('email sent at 3am')
    assert result['incident_report']['cascade'][1]['event'].startswith('Someone forgot to lock the door')
    assert result['incident_report']['cascade'][2]['event'].startswith('The moon is now in a bad mood')
    assert result['incident_report']['cascade'][3]['event'].startswith('The internet has been disconnected')


def test_timestamps_increase():
    result = generate_incident_report('coffee spilled')
    timestamps = [event['timestamp'] for event in result['incident_report']['cascade']]
    # Ensure timestamps are in increasing order
    for i in range(1, len(timestamps)):
        assert timestamps[i] >= timestamps[i-1]


def test_delay_progression():
    result = generate_incident_report('coffee spilled')
    # Verify delay progression: 10 min, 1 hour, 2 days
    # We can't directly verify time values due to dynamic now, but we can check the structure
    assert len(result['incident_report']['cascade']) == 4
    assert result['incident_report']['cascade'][0]['level'] == 1
    assert result['incident_report']['cascade'][1]['level'] == 2
    assert result['incident_report']['cascade'][2]['level'] == 3
    assert result['incident_report']['cascade'][3]['level'] == 4


def test_absurdity_sequence():
    result = generate_incident_report('coffee spilled')
    events = [event['event'] for event in result['incident_report']['cascade']]
    assert 'moon' in events[2]
    assert 'squirrel' in events[3]
    assert 'Wi-Fi' in events[2]


def test_no_time_input():
    result = generate_incident_report('a random event')
    assert result['incident_report']['initial_input'] == 'a random event'
    assert len(result['incident_report']['cascade']) >= 3


def test_event_format():
    result = generate_incident_report('email sent at 3am')
    assert isinstance(result, dict)
    assert 'incident_report' in result
    assert 'cascade' in result['incident_report']
    assert isinstance(result['incident_report']['cascade'], list)
    assert len(result['incident_report']['cascade']) >= 3
    for event in result['incident_report']['cascade']:
        assert 'level' in event
        assert 'event' in event
        assert 'timestamp' in event

if __name__ == '__main__':
    pytest.main([__file__])