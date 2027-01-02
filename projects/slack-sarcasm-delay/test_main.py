import unittest
from slack_sarcasm_delay import delay_message

class TestDelayMessage(unittest.TestCase):
    def test_delay_message(self):
        self.assertEqual(delay_message('Hello', 1), 'Hello')

if __name__ == '__main__':
    unittest.main()