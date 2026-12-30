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
        ('Just kidding, I mean it', 'catastrophic overreach'),
        ('It’s fine, no worries', 'mildly questionable'),
        ('I will do it, just kidding', 'catastrophic overreach'),
        ('We can handle it, absolutely', 'mildly questionable'),
        ('He will do it, no problem', 'mildly questionable'),
        ('I can do it, just kidding', 'catastrophic overreach'),
    ]
)
def test_analyze_sarcasm(description, expected):
    result = analyze_sarcasm(description)
    assert result == expected