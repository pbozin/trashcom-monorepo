import pytest
from main import analyze_sarcasm

@pytest.mark.parametrize(
    'description,expected',
    [
        ('', 'mildly questionable'),
        ('I am fine, just kidding', 'catastrophic overreach'),
        ('This project is great, no issues', 'mildly questionable'),
        ('It works perfectly, just kidding', 'catastrophic overreach'),
        ('We will do it tomorrow, maybe', 'mildly questionable'),
        ('I can do it, no problem', 'mildly questionable'),
        ('I’m fine, just kidding', 'catastrophic overreach'),
        ('This is absolutely ridiculous', 'catastrophic overreach'),
    ]
)
def test_analyze_sarcasm(description, expected):
    result = analyze_sarcasm(description)
    assert result == expected

if __name__ == '__main__':
    pytest.main([__file__])