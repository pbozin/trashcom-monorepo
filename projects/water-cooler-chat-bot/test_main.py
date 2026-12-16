import pytest
from main import generate_conversation_starter, main

def test_generate_conversation_starter():
    starter = generate_conversation_starter()
    assert isinstance(starter, str)
    assert any(topic in starter for topic in ['The weather today', 'Lunch ideas', 'Weekend plans', 'Sports teams'])

def test_main_with_no_topics():
    # Simulate no topics available
    original_topics = main.topics if hasattr(main, 'topics') else None
    main.topics = []
    try:
        main()
    except Exception as e:
        assert str(e) == 'Error: No topics available'
    finally:
        if original_topics is not None:
            main.topics = original_topics
