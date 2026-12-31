import unittest
from unittest.mock import patch, MagicMock
from main import main
from core_logic import audit_breakroom_appliance_quotas

class TestMain(unittest.TestCase):
    @patch('core_logic.audit_breakroom_appliance_quotas', return_value=True)
    def test_valid_quota(self, mock_audit):
        with patch('argparse.ArgumentParser.parse_args', return_value=MagicMock(quota=100)):
            main()

    @patch('core_logic.audit_breakroom_appliance_quotas', side_effect=ValueError('Invalid quota'))
    def test_invalid_quota(self, mock_audit):
        with patch('argparse.ArgumentParser.parse_args', return_value=MagicMock(quota='invalid')):
            main()

if __name__ == '__main__':
    unittest.main()