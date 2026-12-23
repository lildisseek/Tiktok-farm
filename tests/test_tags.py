"""Хештеги, которые ИИ вернул одной строкой, не должны слипаться."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import describe  # noqa: E402


class Tags(unittest.TestCase):
    def test_one_string_is_split(self):
        self.assertEqual(describe.norm_tags(["#a"], ["#8бит #наука, #физика"]), ["#a", "#8бит", "#наука", "#физика"])

    def test_phrase_stays_one_tag(self):
        self.assertEqual(describe.norm_tags(["в этом городе"]), ["#в_этом_городе"])


if __name__ == "__main__":
    unittest.main()
