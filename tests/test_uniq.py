"""python3 -m unittest discover tests — уникализация: титры, кадр, откуда берём ролик."""
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import uniq  # noqa: E402

W = [(0, .3, "Каждую"), (.3, .6, "ночь"), (.6, .7, "в"), (.7, 1, "лифте"), (1, 1.4, "кто"), (1.4, 1.6, "-то"), (1.6, 2, "есть."), (2, 2.4, "И"), (3.4, 3.9, "он"), (4, 4.6, "считает")]


class Titles(unittest.TestCase):
    def test_chunks(self):
        """До трёх слов, «кто-то» не рвём, после точки и длинной паузы — новый титр."""
        got = [" ".join(w for _, _, w in c) for c in uniq.chunks(W)]
        self.assertEqual(got, ["Каждую ночь в", "лифте кто-то", "есть.", "И", "он считает"])

    def test_ass_times_follow_the_voice(self):
        rows = [r for r in uniq.ass(W, 1118).splitlines() if r.startswith("Dialogue")]
        self.assertEqual(len(rows), 9)                                     # по строке на слово
        self.assertIn("0:00:00.00,0:00:00.30", rows[0])
        self.assertIn(r"\c&H00D7FF&}КАЖДУЮ{\c&HFFFFFF&} НОЧЬ В", rows[0].replace("{\\c", "\\c", 1))
        self.assertNotIn(".", rows[4].split(",,", 1)[1].split("}")[-1])     # точку в титре не пишем
        long = uniq.ass([(0, 1, "достопримечательностями"), (1, 2, "восхищались")], 1118)
        self.assertLess(int(long.split(r"\fs")[1].split("\\")[0]), 92)      # длинное слово ужимаем под ширину


class Frame(unittest.TestCase):
    def test_layout(self):
        """Высокий ролик режем по высоте, широкий — не больше чем в 1,62 раза, целиком — на размытом фоне."""
        tall, wide = {"w": 1080, "h": 1920}, {"w": 1920, "h": 1080}
        self.assertIn("scale=1080:1920:flags=lanczos,crop=1080:1248:0:420", uniq.picture(tall, 1248, True, .219))
        self.assertIn("scale=702:1248", uniq.picture(tall, 1248, False, 0))
        self.assertIn("gblur", uniq.picture(tall, 1248, False, 0))
        self.assertIn("scale=1750:984:flags=lanczos,crop=1080:984", uniq.picture(wide, 1248, True, .4))
        self.assertNotIn("gblur", uniq.picture(tall, 1920, True, 0))
        self.assertIn("crop=1080:1248:0:672", uniq.picture(tall, 1248, True, .9))      # окно не вылезает за кадр

    def test_options(self):
        self.assertEqual(uniq.parse("s0m2z4k0"), {"s": 0, "m": 2, "z": 4, "k": 0})
        self.assertEqual(uniq.parse(None), {"s": 1, "m": 1, "z": 1, "k": 1})
        for name, pat in uniq.MUSIC.values():
            self.assertTrue(uniq.glob.glob(os.path.join(uniq.ROOT, "public", "music", pat)), name)


class Source(unittest.TestCase):
    def test_only_own_tiktok(self):
        """Короткая ссылка скрывает автора: проверяем по самому ролику и чужой не берём."""
        def ask(who):
            done = []
            with mock.patch.object(uniq.subprocess, "run", lambda *a, **k: mock.Mock(stdout=json.dumps({"uploader": who}) if who else "", returncode=0)), \
                    mock.patch.object(uniq, "run", lambda *a, **k: done.append(a)):
                uniq.own_tiktok("https://vm.tiktok.com/ZM1/", "x.mp4")
            return done
        self.assertEqual(len(ask("SHM_project")), 1)
        with self.assertRaisesRegex(RuntimeError, "@someone.*только ролики своих"):
            ask("someone")
        with self.assertRaisesRegex(RuntimeError, "не отдал"):
            ask("")


if __name__ == "__main__":
    unittest.main()
