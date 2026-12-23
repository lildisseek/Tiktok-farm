import json, re, sys, tempfile, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import channel_post as cp


class ChannelPost(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup)
        self.root = Path(t.name); self.ch = self.root / "channel"
        for n in ("01-a", "02-b"):
            d = self.ch / "queue" / n; d.mkdir(parents=True)
            (d / "post.json").write_text(json.dumps({"title": n, "quote": "<b>A</b>", "game": "🎰 Bark & Roll", "path": "/case/cs-major"}), "utf-8"); (d / "image.png").write_bytes(b"x")

    def go(self, on, side=None):
        (self.ch / "state.json").write_text(json.dumps({"on": on}))
        with mock.patch.object(cp, "api", side_effect=side, return_value={}) as a:
            return cp.run(self.root, "42"), a

    def test_off(self):
        code, a = self.go(False)
        self.assertEqual((code, a.call_count, len(list((self.ch / "queue").iterdir()))), (0, 0, 2))

    def test_on_sends_in_order_and_clears(self):
        code, a = self.go(True)
        self.assertEqual([c.args[0] for c in a.call_args_list], ["sendRichMessage"] * 2)
        h = json.loads(a.call_args_list[0].args[1]["rich_message"])["html"]
        self.assertIn("<p><b>01-a</b></p>", h)
        self.assertEqual(re.findall(r'url="([^"]+)"', h), ["https://t.me/windrop_game?start=post",
                         "https://t.me/windrop_game?startapp=go-case__cs-major", "https://windrop.pro/?go=/case/cs-major"])
        self.assertIn("Bark &amp; Roll", h)
        self.assertNotIn("#", h)
        self.assertNotIn("18+", h)
        e = cp.build({"title": ":x100: 12:08", "quote": "Q", "game": "x", "path": "/slot"})
        self.assertIn('<p><b><tg-emoji emoji-id="6111642031602278303">💎</tg-emoji> 12:08</b></p>', e)
        self.assertRaises(KeyError, cp.build, {"title": ":nope:", "quote": "Q", "game": "x", "path": "/slot"})
        full = cp.build({"title": "T", "lead": "L", "quote": "Q", "note": "N", "game": "x", "path": "/slot"})
        self.assertIn("<p><b>T</b></p><p>L</p><blockquote>Q</blockquote><p>N</p>", full)
        self.assertEqual(h.count("<tg-button-row>"), 2)
        self.assertEqual(cp.build({"title": "x", "quote": "x", "game": "📦 Кейс «Зуб тигра»", "path": "/case/a"}).count("<tg-button-row>"), 2)
        self.assertEqual(json.loads((self.ch / "sent.json").read_text()), ["01-a", "02-b"])
        self.assertEqual(list((self.ch / "queue").iterdir()), [])

    def test_failed_stays(self):
        code, _ = self.go(True, [RuntimeError("x"), {}])
        self.assertEqual((code, [p.name for p in (self.ch / "queue").iterdir()]), (1, ["01-a"]))

    def test_mark_buttons(self):
        code, a = self.go(True, lambda *x, **k: {"message_id": 7})
        self.assertEqual([c.args[0] for c in a.call_args_list], ["sendRichMessage", "sendMessage"] * 2)
        self.assertIn("p:ok:7", a.call_args_list[1].args[1]["reply_markup"])
        self.assertNotIn("p:alt", a.call_args_list[1].args[1]["reply_markup"])  # данных поста у бота нет — менять текст нечем

    def test_raw_without_image(self):
        (self.ch / "queue/01-a/post.json").write_text(json.dumps({"raw": "<p>:win: A</p>"}))
        (self.ch / "queue/01-a/image.png").unlink()
        code, a = self.go(True)
        self.assertEqual(code, 0)
        self.assertIn("tg-emoji", json.loads(a.call_args_list[0].args[1]["rich_message"])["html"])

    def test_bad_path_stays(self):
        (self.ch / "queue/01-a/post.json").write_text(json.dumps({"title": "x", "quote": "x", "game": "x", "path": "https://evil"}))
        code, a = self.go(True)
        self.assertEqual((code, a.call_count), (1, 1))


if __name__ == "__main__":
    unittest.main()
