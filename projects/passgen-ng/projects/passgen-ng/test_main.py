import unittest
from passgen_ng import generate_passphrase

class TestPassphraseLength(unittest.TestCase):
    def test_length(self):
        passphrase = generate_passphrase()
        self.assertEqual(len(passphrase), 12)  # Adjust length as needed
