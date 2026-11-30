import unittest

from netscan.scanner import ScanConfig, resolve_local_target


class ScanConfigTests(unittest.TestCase):
    def test_default_config_is_valid(self):
        ScanConfig().validate()

    def test_invalid_port_is_rejected(self):
        with self.assertRaises(ValueError):
            ScanConfig(ports=(0,)).validate()

    def test_empty_ports_are_rejected(self):
        with self.assertRaises(ValueError):
            ScanConfig(ports=()).validate()

    def test_worker_limit_is_enforced(self):
        with self.assertRaises(ValueError):
            ScanConfig(workers=1000).validate()


class TargetSafetyTests(unittest.TestCase):
    def test_loopback_is_allowed(self):
        self.assertTrue(resolve_local_target("127.0.0.1").startswith("127."))

    def test_non_loopback_is_rejected(self):
        with self.assertRaises(ValueError):
            resolve_local_target("example.com")


if __name__ == "__main__":
    unittest.main()
