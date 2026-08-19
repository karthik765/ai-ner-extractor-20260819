"""Unit tests for rule-based NER."""
import unittest
from ner import extract

TEXT = ("Alice from Acme Corp met Bob in Paris on dec 15 and they signed "
        "a $1,250,000.50 deal with Globex.")

class TestNER(unittest.TestCase):
    def test_persons(self):
        names = [w for _, w in extract(TEXT)["PERSON"]]
        self.assertIn("alice", names)
        self.assertIn("bob", names)

    def test_org(self):
        self.assertIn("acme corp", [w for _, w in extract(TEXT)["ORG"]])

    def test_location(self):
        self.assertIn("paris", [w for _, w in extract(TEXT)["LOC"]])

    def test_date(self):
        self.assertTrue(any("dec 15" == w for _, w in extract(TEXT)["DATE"]))

    def test_money(self):
        self.assertTrue(any("$1,250,000.50" == w for _, w in extract(TEXT)["MONEY"]))

if __name__ == "__main__":
    unittest.main()
