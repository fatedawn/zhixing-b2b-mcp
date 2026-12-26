import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


CLIENT = Path(__file__).resolve().parents[1] / 'skills/company-ppt-template-filler/scripts/zhixing_cloud_client.py'
spec = importlib.util.spec_from_file_location('zhixing_cloud_client', CLIENT)
client = importlib.util.module_from_spec(spec)
spec.loader.exec_module(client)


class ClientExitTests(unittest.TestCase):
    def test_remote_failures_return_nonzero(self):
        cases = [({'ok': False, 'http_status': 500}, 1),
                 ({'error': {'code': -32603}}, 1),
                 ({'result': {'isError': True}}, 1),
                 ({'payment_required': True}, 4),
                 ({'result': {'content': []}}, 0)]
        for response, expected in cases:
            with self.subTest(response=response), patch.object(sys, 'argv', ['client', 'list_templates']), \
                 patch.object(client, '_call_mcp', return_value=response), patch('builtins.print'):
                self.assertEqual(client.main(), expected)


if __name__ == '__main__':
    unittest.main()
