import sys, unittest
sys.path.insert(0, "src")
from bot import apply_edits, commentable_lines, parse_json


class BotTests(unittest.TestCase):
    def test_lines(self):
        self.assertEqual(commentable_lines("@@ -1,2 +1,2 @@\n a\n-b\n+c"), {1, 2})

    def test_unique_edit_only(self):
        self.assertEqual(apply_edits("x=1", [{"old": "1", "new": "2"}]), ("x=2", 1))
        self.assertEqual(apply_edits("aa", [{"old": "a", "new": "b"}]), ("aa", 0))

    def test_json(self):
        self.assertEqual(parse_json('```json\n{"a": 1}\n```'), {"a": 1})


if __name__ == "__main__":
    unittest.main()
