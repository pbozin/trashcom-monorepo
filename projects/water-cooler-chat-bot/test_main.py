import pytest
from main import generate_conversation_starter

def test_generate_conversation_starter():
    starter = generate_conversation_starter()
    assert isinstance(starter, str)
    assert any(topic in starter for topic in ['The weather today', 'Lunch ideas', 'Weekend plans', 'Sports teams'])
