import json, sys, tempfile, unittest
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
            (d / "text.txt").write_text("текст " + n, "utf-8"); (d / "image.png").write_bytes(b"x")

    def go(self, on, side=None):
        (self.ch / "state.json").write_text(json.dumps({"on": on}))
        with mock.patch.object(cp, "api", side_effect=side) as a:
            return cp.run(self.root, "42"), a

    def test_off(self):
        code, a = self.go(False)
        self.assertEqual((code, a.call_count, len(list((self.ch / "queue").iterdir()))), (0, 0, 2))

    def test_on_sends_in_order_and_clears(self):
        code, a = self.go(True)
        self.assertEqual([c.args[1]["caption"] for c in a.call_args_list], ["текст 01-a", "текст 02-b"])
        self.assertIn("copy_text", a.call_args.args[1]["reply_markup"])
        self.assertEqual(json.loads((self.ch / "sent.json").read_text()), ["01-a", "02-b"])
        self.assertEqual(list((self.ch / "queue").iterdir()), [])

    def test_failed_stays(self):
        code, _ = self.go(True, [RuntimeError("x"), {}])
        self.assertEqual((code, [p.name for p in (self.ch / "queue").iterdir()]), (1, ["01-a"]))

    def test_long_text_separately(self):
        (self.ch / "queue/01-a/text.txt").write_text("я" * 1100, "utf-8")
        _, a = self.go(True)
        self.assertEqual([c.args[0] for c in a.call_args_list], ["sendPhoto", "sendMessage", "sendPhoto"])


if __name__ == "__main__":
    unittest.main()
