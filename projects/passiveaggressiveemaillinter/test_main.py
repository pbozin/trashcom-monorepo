import pytest
from main import generate_passive_aggressive_phrases


def test_empty_input():
    assert generate_passive_aggressive_phrases('') == []


def test_none_input():
    assert generate_passive_aggressive_phrases(None) == []


def test_no_keywords():
    result = generate_passive_aggressive_phrases('Hello, how are you?')
    assert result == []


def test_with_keyword_send():
    result = generate_passive_aggressive_phrases('Can you please send the report?')
    assert len(result) > 0
    assert 'I’m sure you’ll find it in the shared drive.' in result


def test_with_keyword_report():
    result = generate_passive_aggressive_phrases('I need the report by Friday.')
    assert len(result) > 0
    assert 'I’ve already reviewed the report — it’s not what you think.' in result


def test_with_keyword_update():
    result = generate_passive_aggressive_phrases('Please send the latest update.')
    assert len(result) > 0
    assert 'I’ve seen your latest update — it’s quite impressive, actually.' in result


def test_with_keyword_schedule():
    result = generate_passive_aggressive_phrases('What’s the schedule for the meeting?')
    assert len(result) > 0
    assert 'I’ve reviewed the schedule — it’s quite comprehensive, I must say.' in result


def test_with_multiple_keywords():
    result = generate_passive_aggressive_phrases('Send the report and update the schedule.')
    assert len(result) > 0
    assert 'I’ve already reviewed the report — it’s not what you think.' in result
    assert 'I’ve reviewed the schedule — it’s quite comprehensive, I must say.' in result


def test_all_phrases():
    result = generate_passive_aggressive_phrases('I need to send the report and update the schedule.')
    assert len(result) >= 5


def test_no_match():
    result = generate_passive_aggressive_phrases('This is a great day.')
    assert result == []