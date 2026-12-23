import re, sys, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import channel_post, channel_win as cw
W = {"key": "g1", "kind": "game", "player": "Bot<1>", "is_bot": True, "game": "Bark & Roll", "game_key": "bark", "link": "/bark", "title": "Bark & Roll", "amount": 7939, "multiplier": 793.9, "stake": 10}


class Win(unittest.TestCase):
    def test_bot_is_demo_without_nick(self):
        for flag in (True, None):
            post, card = cw.make({**W, "is_bot": flag})
            h = channel_post.build(post)
            self.assertIn("демо-пост", h); self.assertNotIn("Bot", h); self.assertIsNone(card[2])

    def test_real_player(self):
        post, card = cw.make({**W, "is_bot": False, "player": "QveR 🍀"})
        h = channel_post.build(post)
        self.assertIn("QveR 🍀", h); self.assertNotIn("демо", h); self.assertEqual(card[2], "QveR")
        self.assertEqual(card[3:], ("×793,9", "СТАВКА 10 ₽", "+7 939 ₽"))

    def test_note_has_text(self):
        notes = {cw.make({**W, "key": f"g{i}", "is_bot": b})[0]["note"] for i in range(200) for b in (True, False)}
        self.assertEqual(len(notes), len(cw.NOTE_REAL) + len(cw.NOTE_DEMO))
        self.assertTrue(all(channel_post.emoji(n) and re.match(r"[«A-ZА-Я]", n) for n in notes))

    def test_below_min_never_sent(self):
        with mock.patch.object(channel_post, "send") as send:
            for w in ({**W, "multiplier": 49.99}, {**W, "is_bot": None, "multiplier": 30}, {**W, "is_bot": False, "multiplier": 24.99}, None):
                cw.main(w)
        send.assert_not_called()
        self.assertTrue(cw.passes({**W, "is_bot": False, "multiplier": 25}))
        self.assertTrue(cw.passes({**W, "multiplier": 50}))

    def test_real_nick_everywhere(self):
        """Ник живого игрока — в тексте любого варианта; странные символы не ломают пост."""
        for i in range(40):
            for kind in ("game", "case"):
                post, card = cw.make({**W, "key": f"g{i}", "kind": kind, "is_bot": False, "player": ":x100: {a} <Лёха>", "title": "A:win:B"})
                h = channel_post.build(post)
                self.assertIn("&#58;x100&#58; {a} &lt;Лёха&gt;", h); self.assertNotIn("демо", h); self.assertIn("Лёха", card[2])

    def test_case(self):
        post, card = cw.make({**W, "kind": "case", "game": "Зуб тигра", "link": "/case/cs-tigertooth", "title": "龍王 (Dragon King)", "stake": 1290})
        self.assertEqual((post["game"], card[1], card[4]), ("📦 Зуб тигра", "ЗУБ ТИГРА", "КЕЙС 1 290 ₽"))


if __name__ == "__main__":
    unittest.main()
