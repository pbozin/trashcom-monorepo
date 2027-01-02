import unittest
from main import delay_message

@pytest.mark.parametrize('message,delay', [
    ('Hello', 1),
    ('World', 2),
    ('Test', 3)
])
class TestDelayMessage(unittest.TestCase):
    def test_delay_message(self, message, delay):
        self.assertEqual(delay_message(message, delay), message)