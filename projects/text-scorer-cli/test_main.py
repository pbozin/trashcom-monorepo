import pytest
import sys
from io import StringIO

# Mock sys.argv for testing
@pytest.fixture
def mock_argv(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['main.py', 'The meeting was long. We discussed many topics. It was productive.'])


def test_compute_productivity_index_high_score():
    # Input: 'The meeting was long. We discussed many topics. It was productive.'
    text = 'The meeting was long. We discussed many topics. It was productive.'
    score = compute_productivity_index(text)
    assert score >= 60.0


def test_compute_productivity_index_low_score():
    # Input: 'I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one.'
    text = 'I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one.'
    score = compute_productivity_index(text)
    assert score < 60.0


def test_rewrite_text_condenses_sentences():
    # Input: multiple long sentences
    text = 'I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert len(rewritten.split(' ')) <= 3
    assert rewritten.endswith('!')


def test_rewrite_text_empty_input():
    text = ''
    rewritten = rewrite_text([])
    assert rewritten == 'This is done.'


def test_rewrite_text_single_sentence():
    text = 'This is a simple sentence.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.endswith('!')


def test_rewrite_text_with_capitalization():
    text = 'I think this is a very long sentence. It has a lot of details. This is another long one.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.count('!') == 1


def test_compute_productivity_index_with_punctuation():
    text = 'Hello! How are you? I am fine. Thanks!'
    score = compute_productivity_index(text)
    assert score > 0.0


def test_compute_productivity_index_with_no_punctuation():
    text = 'This is a long sentence with no punctuation marks.'
    score = compute_productivity_index(text)
    assert score < 100.0


def test_rewrite_text_max_three_sentences():
    text = 'This is a very long sentence with many words. This is another long one. This is a third one. This is a fourth one.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert len(rewritten.split(' ')) <= 3


def test_rewrite_text_final_exclamation():
    text = 'The meeting was long. We discussed many topics. It was productive.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.endswith('!')


def test_main_cli_usage():
    with pytest.raises(SystemExit):
        main()
    # This is a stub — actual CLI behavior is tested via input


def test_main_with_valid_input():
    # Simulate input
    input_text = 'The meeting was long. We discussed many topics. It was productive.'
    sys.argv = ['main.py', input_text]
    with pytest.raises(SystemExit):
        main()
    # We don't capture output here, but logic is tested via other functions


def test_rewrite_text_with_redundant_words():
    text = 'I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert 'very' not in rewritten
    assert 'many' not in rewritten
    assert 'details' in rewritten or 'it has' in rewritten


def test_rewrite_text_with_exclamation_only_final():
    text = 'This is long. It has many details. It is done.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.endswith('!')
    assert rewritten.count('!') == 1


def test_rewrite_text_with_no_sentences():
    text = ''
    rewritten = rewrite_text([])
    assert rewritten == 'This is done.'


def test_rewrite_text_with_single_sentence():
    text = 'This is a simple sentence.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.endswith('!')


def test_rewrite_text_with_multiple_exclamations():
    text = 'Hello! How are you? I am fine! Thanks!'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.endswith('!')
    assert rewritten.count('!') == 1


def test_compute_productivity_index_with_capitalization():
    text = 'I think this is a very long sentence. It has a lot of details. This is another long one.'
    score = compute_productivity_index(text)
    assert score < 100.0


def test_rewrite_text_with_condensed_meaning():
    text = 'I think this is a very long sentence with many words and punctuation marks. It has a lot of details. This is another long one.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert 'very' not in rewritten
    assert 'many' not in rewritten
    assert 'details' in rewritten or 'it has' in rewritten
    assert rewritten.count('!') == 1


def test_rewrite_text_with_max_three_sentences():
    text = 'This is a very long sentence. This is another long one. This is a third one. This is a fourth one.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert len(rewritten.split(' ')) <= 3


def test_rewrite_text_with_final_exclamation():
    text = 'The meeting was long. We discussed many topics. It was productive.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert rewritten.endswith('!')


def test_rewrite_text_with_no_redundant_words():
    text = 'This is a simple sentence.'
    sentences = re.split(r'\s*([.!?])\s*', text)
    sentence_contents = []
    for i, s in enumerate(sentences):
        if i % 2 == 0 and s.strip():
            sentence_contents.append(s.strip())
    rewritten = rewrite_text(sentence_contents)
    assert 'simple' in rewritten
