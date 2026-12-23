"""Рабочие процессы, которые берут только часть репозитория, должны брать и config: без tiktok-accounts.json приём видео падает."""
import glob
import re
import unittest


class SparseCheckout(unittest.TestCase):
    def test_config_is_checked_out(self):
        uses_accounts = re.compile(r"describe\.py|voice_post\.py|voice_stage|gdrive_sync\.py|tg_stats\.py|tt_accounts")
        for path in glob.glob(".github/workflows/*.yml"):
            text = open(path, encoding="utf-8").read()
            m = re.search(r"sparse-checkout:[ \t]*(\|?)[ \t]*\n?((?:[ \t]+[\w./-]+\n)+|[^\n]*\n)", text)
            if m and uses_accounts.search(text):
                self.assertRegex(m[0], r"\bconfig\b", f"{path}: в sparse-checkout нет config")


if __name__ == "__main__":
    unittest.main()
