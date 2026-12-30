import unittest

import argv_parser


class ParseLongOptions(unittest.TestCase):
    def test_os_scan_long(self):
        parsed = argv_parser.parse(["checkpot", "-t", "127.0.0.1", "--os-scan"])
        self.assertTrue(parsed["scan_os"])

    def test_ports_long(self):
        parsed = argv_parser.parse(["checkpot", "-t", "127.0.0.1", "--ports", "20-100"])
        self.assertEqual(parsed["port_range"], "20-100")

    def test_ports_long_equals(self):
        parsed = argv_parser.parse(["checkpot", "-t", "127.0.0.1", "--ports=20-100"])
        self.assertEqual(parsed["port_range"], "20-100")

    def test_short_options_still_work(self):
        parsed = argv_parser.parse(["checkpot", "-t", "127.0.0.1", "-O", "-p", "20-100"])
        self.assertTrue(parsed["scan_os"])
        self.assertEqual(parsed["port_range"], "20-100")


if __name__ == "__main__":
    unittest.main()
