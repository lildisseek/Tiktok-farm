"""Раскладка готовых роликов по папкам Диска."""
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import gdrive  # noqa: E402


class Route(unittest.TestCase):
    def test_series(self):
        for name, want in (
            ("2026-12-23 svid_04 Пароль.mp4", "Вася/Свидетель"),
            ("2026-12-23 svid_04 Пароль обложка.jpg", "Вася/Свидетель"),
            ("Свидетель — 3 серия.mp4", "Вася/Свидетель"),
            ("2026-12-11 vasya_05 Вася.mp4", "Вася"),
            ("2026-12-23 town_e25 Лифт.mp4", "В этом городе"),
            ("2026-12-23 bit8_px07 Луна.mp4", "8BitStories"),
            ("2026-12-24 surv_08 Машина в метель.mp4", "Дожить до утра"),
            ("Дожить до утра 01 - Дом на дереве.mp4", "Дожить до утра"),
            ("2026-12-27 surv_t812 Костёр.mp4", "Дожить до утра"),
            ("баннер.mp4", "Креативы"),
        ):
            self.assertEqual(gdrive.route(name), want, name)

    def test_whatif_month(self):
        self.assertEqual(gdrive.route("wi_009 Что если", when=dt.date(2026, 12, 23)), "Что если/2026-12")

    def test_outputs_are_not_sources(self):
        self.assertTrue(gdrive.is_output("2026-12-23 svid_04 Пароль.mp4"))
        self.assertTrue(gdrive.is_output("2026-12-24 surv_10 Дом на Луне.mp4"))
        self.assertTrue(gdrive.is_output("2026-12-27 surv_t812 Костёр.mp4"))
        self.assertNotIn("Дожить до утра", gdrive.OUTPUT_FOLDERS)      # свои ролики в этой папке ферма разбирает, как в 8BitStories
        self.assertFalse(gdrive.is_output("2026-12-19 Свидетель — 3 серия.mp4"))


if __name__ == "__main__":
    unittest.main()
