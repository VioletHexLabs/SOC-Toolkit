import unittest
import tempfile
import os

from unittest.mock import patch
from failed_login_detector import detector


class TestFailedLoginDetector(unittest.TestCase):

    def test_counts_failed_logins(self):
        logs = """FAILED_LOGIN 192.168.1.10
FAILED_LOGIN 192.168.1.10
FAILED_LOGIN 10.0.0.5
SUCCESS_LOGIN 192.168.1.20
"""

        with tempfile.NamedTemporaryFile(
            mode="w", delete=False
        ) as file:
            file.write(logs)
            filename = file.name

        try:
            with patch.object(detector, "LOG_FILE", filename):
                results = detector.load_logs()

            self.assertEqual(results["192.168.1.10"], 2)
            self.assertEqual(results["10.0.0.5"], 1)
            self.assertNotIn("192.168.1.20", results)

        finally:
            os.remove(filename)
    def test_finds_suspicious_ips(self):
        failed_attempts = {
            "192.168.1.10": 7,
            "10.0.0.5": 2,
            "172.16.0.8": 5
        }

        results = detector.find_suspicious_ips(failed_attempts)

        self.assertEqual(results, {
            "192.168.1.10": 7,
            "172.16.0.8": 5
        })

if __name__ == "__main__":
    unittest.main()
    

