"""Tests for scripts/deck_batch.py that need no model calls.

Run: venv/bin/python -m unittest scripts/test_deck_batch.py
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deck_batch  # noqa: E402


class DropStaleDecksTest(unittest.TestCase):
    """2026-12-09: drop_stale_decks raised IsADirectoryError when a lesson folder already held <deck>_aids/."""

    def _touch(self, d, name):
        p = os.path.join(d, name)
        open(p, "w").close()
        return p

    def test_aids_folder_does_not_crash_and_survives(self):
        with tempfile.TemporaryDirectory() as d:
            cur = self._touch(d, "Bio_2_1_L3_New_Title.pptx")
            self._touch(d, "Bio_2_1_L3_New_Title.layout.json")
            aids = os.path.join(d, "Bio_2_1_L3_New_Title_aids")
            os.mkdir(aids)
            self._touch(aids, "worksheet.docx")
            old_aids = os.path.join(d, "Bio_2_1_L3_Old_Title_aids")
            os.mkdir(old_aids)
            stale = self._touch(d, "Bio_2_1_L3_Old_Title.pptx")
            stale_side = self._touch(d, "Bio_2_1_L3_Old_Title.quizlinks.csv")
            other = self._touch(d, "Bio_2_1_L4_Other.pptx")

            deck_batch.drop_stale_decks({"deck_path": cur, "lesson": 3})

            self.assertTrue(os.path.exists(cur))
            self.assertTrue(os.path.exists(os.path.join(d, "Bio_2_1_L3_New_Title.layout.json")))
            self.assertTrue(os.path.isdir(aids))
            self.assertTrue(os.path.exists(os.path.join(aids, "worksheet.docx")))
            self.assertTrue(os.path.isdir(old_aids))  # folders are never removed by this cleanup
            self.assertFalse(os.path.exists(stale))
            self.assertFalse(os.path.exists(stale_side))
            self.assertTrue(os.path.exists(other))

    def test_missing_deck_is_a_no_op(self):
        with tempfile.TemporaryDirectory() as d:
            deck_batch.drop_stale_decks({"deck_path": os.path.join(d, "X_L1_T.pptx"), "lesson": 1})
            deck_batch.drop_stale_decks({"deck_path": None, "lesson": 1})


if __name__ == "__main__":
    unittest.main()
