import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bank_statement_parser as m
class T(unittest.TestCase):
    def test_parse(self):
        got = m.parse("""date: sample-date
description: sample-description
amount: sample-amount""")
        self.assertEqual(got["date"], "sample-date")
        self.assertEqual(len(got), 3)
    def test_missing(self):
        with self.assertRaises(ValueError):
            m.parse("date: only")
    def test_blank_value(self):
        with self.assertRaises(ValueError):
            m.parse("date: ")
