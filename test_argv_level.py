import unittest

import argv_parser


class ParseLevel(unittest.TestCase):
    def test_good_level(self):
        parsed = argv_parser.parse(["checkpot", "-t", "127.0.0.1", "-l", "2"])
        self.assertEqual(parsed["scan_level"], 2)

    def test_text_level_does_not_crash(self):
        self.assertIsNone(argv_parser.parse(["checkpot", "-t", "127.0.0.1", "-l", "abc"]))

    def test_zero_level_is_rejected(self):
        self.assertIsNone(argv_parser.parse(["checkpot", "-t", "127.0.0.1", "-l", "0"]))

    def test_negative_level_is_rejected(self):
        self.assertIsNone(argv_parser.parse(["checkpot", "-t", "127.0.0.1", "--level=-1"]))


if __name__ == "__main__":
    unittest.main()
