import unittest
from todoparse import parse_notes, to_markdown

class TestTodoParse(unittest.TestCase):
    def test_extracts_decisions_and_actions(self):
        notes = "DECISION: Ship v1\nACTION: @alex Sign SOW by 2026-12-15\nrandom chat line\n"
        items = parse_notes(notes)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[1]["owner"], "@alex")
        self.assertEqual(items[1]["due"], "2026-12-15")
        md = to_markdown(items)
        self.assertIn("| ACTION | @alex | 2026-12-15 |", md)

if __name__ == "__main__":
    unittest.main()
