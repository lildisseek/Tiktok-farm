import contextlib, io, json, re, sys, unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import channel_make as cm, channel_post
from PIL import Image

W = {"t": "win", "key": "g1", "kind": "game", "player": "Bot<1>", "is_bot": True, "game": "Bark & Roll", "game_key": "bark", "link": "/bark",
     "title": "Bark & Roll", "amount": 7939, "multiplier": 793.9, "stake": 10}
CASE = {"slug": "cs-tigertooth", "name": "Зуб тигра", "price": 1290, "max_value": 77132, "items_count": 37, "image_url": "/a.webp"}
SITE = {
    "/api/bonuses": {"earn": {"top_rub": 305}, "giveaways": {"items": [
        {"key": "d", "round_id": 1, "period": "Каждый день", "ends_at": "2026-12-23T21:00:00+00:00", "min_rub": 700, "winners": 1, "participants": 36,
         "item": {"name": "Starcade", "subtitle": "Desert Eagle · BS", "value": 2056, "image_url": "https://x/i.png"}},
        {"key": "w", "round_id": 2, "period": "Каждую неделю ", "ends_at": "2026-12-27T15:00:00+00:00", "min_rub": 2000, "winners": 2, "participants": 6,
         "item": {"name": "A:win:B", "subtitle": "", "value": 10349, "image_url": "https://x/i.png"}}]}},
    "/api/cases": [CASE, {**CASE, "slug": "cs-ice", "name": "Лёд <3", "price": 50}],
    "/api/seo/meta?path=%2Fslot": {"title": "Конвейер — WinDrop", "description": "Слот.", "canonical": "https://windrop.pro/slot"},
    "/api/seo/meta?path=%2Fnope": {"title": "WinDrop — кейсы", "description": "", "canonical": None},
}
NOW = datetime(2026, 12, 23, 10, tzinfo=timezone.utc)
PAY = {"t": "pay", "nick": "@bablobizon", "rub": 817, "views": 9400}
PROMO = {"t": "promo", "code": "SECRET77", "what": "50 ₽ <на> баланс", "cond": ["до 2 января", "первым 100"]}


def pic():
    b = io.BytesIO(); Image.new("RGB", (40, 40), "red").save(b, "PNG"); return mock.Mock(content=b.getvalue())


class Make(unittest.TestCase):
    def setUp(self):
        for name, new in (("site", SITE.__getitem__), ("fetch", lambda u: pic())):
            p = mock.patch.object(cm, name, new); p.start(); self.addCleanup(p.stop)

    def html(self, spec):
        made = cm.KINDS[spec["t"]](spec)
        return channel_post.build(made["post"]), made

    def go(self, job, **api):
        out = io.StringIO()
        with mock.patch.object(channel_post, "api", **(api or {"return_value": {"message_id": 7}})) as a, contextlib.redirect_stdout(out):
            cm.run({"pid": "p1", **job})
        return a.call_args_list, out.getvalue()

    def test_bot_is_demo(self):
        for flag in (True, None):
            h, made = self.html({**W, "is_bot": flag})
            self.assertIn("демо-пост", h); self.assertNotIn("Bot", h); self.assertIsNone(made["card"][2]); self.assertFalse(made["story"])
        calls, _ = self.go({"act": "story", "spec": W})
        self.assertEqual(calls, [])

    def test_real_player(self):
        for v in range(12):
            for kind in ("game", "case"):
                h, made = self.html({**W, "v": v, "kind": kind, "is_bot": False, "player": ":x100: {a} <Лёха>", "title": "A:win:B", "link": "/case/cs-ice" if kind == "case" else "/bark"})
                self.assertIn("&#58;x100&#58; {a} &lt;Лёха&gt;", h); self.assertNotIn("демо", h); self.assertNotIn("18+", h); self.assertTrue(made["story"])
        self.assertEqual(made["card"][3:], ("×793,9", "КЕЙС 10 ₽", "7 939 ₽"))

    def test_limits(self):
        real, bot = {**W, "is_bot": False}, W
        self.assertTrue(cm.passes({**real, "multiplier": 25})); self.assertFalse(cm.passes({**real, "multiplier": 24.99}))
        self.assertTrue(cm.passes({**bot, "multiplier": 50})); self.assertFalse(cm.passes({**bot, "multiplier": 49.99}))
        self.assertTrue(cm.passes({**real, "multiplier": 10, "lim": {"real": 10, "bot": 0}})); self.assertFalse(cm.passes({**bot, "lim": {"real": 10, "bot": 0}}))
        self.assertEqual(self.go({"spec": {**bot, "multiplier": 49}})[0], [])

    def test_other_text_differs(self):
        for spec in (W, {**W, "is_bot": False}, PAY, PROMO, {"t": "new", "cases": ["cs-tigertooth"]}):
            a, b = (self.html({**spec, "v": v})[1]["post"] for v in (0, 1))
            self.assertNotEqual(a["title"], b["title"], spec["t"]); self.assertEqual(a["quote"], b["quote"])
        a, b = (cm.raf({"t": "raf", "per": "day", "v": v}, NOW)["post"] for v in (0, 1))
        self.assertNotEqual((a["title"], a["note"]), (b["title"], b["note"]))

    def test_pay(self):
        h, made = self.html(PAY)
        self.assertIn("@bablobizon", h); self.assertIn("t.me/windrop_clips_bot?start=post", h); self.assertIn("<b>9 400</b> просмотров — <b>817 ₽</b>", h); self.assertIn("go-earn", h)
        self.assertEqual(made["card"][2:], ("@bablobizon", "9 400", "ПРОСМОТРОВ", "+817 ₽"))

    def test_week_total(self):
        spec = {"t": "sum", "rub": 60891, "views": 627001}
        h, made = self.html(spec)
        self.assertIn("<b>60 891 ₽</b>", h); self.assertIn("<b>627 001</b> просмотр набрали", h); self.assertIn("до 305 ₽ за 1000 просмотров", h); self.assertIn("go-earn", h)
        titles = [cm.total(spec, date(2026, 12, 24) + timedelta(7 * i))["post"]["title"] for i in range(4)]
        self.assertEqual(len(set(titles)), 4)  # каждую неделю другой заголовок
        self.assertEqual(titles[0], "ВЫПЛАТИЛИ 60 891 ₽ ЗА НЕДЕЛЮ!")
        mp4 = b"\0\0\0 ftypisom"
        with mock.patch.object(cm.channel_clip, "clip", return_value=mp4) as c:
            for act, methods in (("new", ["sendRichMessage", "sendMessage"]), ("alt", ["editMessageText", "editMessageText"])):
                calls, _ = self.go({"act": act, "spec": spec, "mid": 7, "ctl": 8})
                self.assertEqual([x.args[0] for x in calls], methods)
                self.assertIn('"type": "animation"', calls[0].args[1]["rich_message"]); self.assertIn("tg://video?id=card", calls[0].args[1]["rich_message"])
                self.assertEqual(calls[0].args[2]["card"], ("card.mp4", mp4))
        self.assertEqual(c.call_args.args[0], made["card"])
        with mock.patch.object(cm.channel_clip, "hero", return_value=Image.new("RGB", (60, 60), "red")):
            calls, _ = self.go({"act": "story", "spec": spec}); self.assertEqual(calls[0].args[0], "sendPhoto")

    def test_promo_is_escaped_and_not_logged(self):
        h, _ = self.html(PROMO)
        self.assertIn("<code>SECRET77</code>", h); self.assertIn("&lt;на&gt;", h); self.assertIn("до 2 января, первым 100", h)
        for act in ("new", "alt", "story"):
            calls, out = self.go({"act": act, "spec": PROMO, "mid": 5, "ctl": 6})
            self.assertTrue(calls); self.assertNotIn("SECRET77", out)

    def test_raffle(self):
        p = cm.raf({"t": "raf", "per": "day", "stage": "new"}, NOW)
        h = channel_post.build(p["post"])
        self.assertIn("сегодня в полночь", h); self.assertIn("победитель один", h); self.assertEqual(p["card"][2:], ("Starcade", "ДО 00:00", "ОТ 700 ₽", "2 056 ₽"))
        w = cm.raf({"t": "raf", "per": "week", "stage": "new"}, NOW)
        h = channel_post.build(w["post"])
        self.assertIn("27 декабря в 18:00", h); self.assertIn("победителей 2", h); self.assertNotIn("tg-emoji emoji-id=\"None", h); self.assertEqual(w["card"][3], "ДО 27.12")
        last = cm.raf({"t": "raf", "per": "week", "stage": "last"}, datetime(2026, 12, 27, 12, 2, tzinfo=timezone.utc))
        self.assertEqual(last["card"][:2], ("ОСТАЛОСЬ", "3 ЧАСА")); self.assertEqual(last["card"][3], "ДО 18:00")
        self.assertIsNone(cm.raf({"t": "raf", "per": "day"}, datetime(2026, 12, 24, tzinfo=timezone.utc)))

    def test_raffle_midnight_words(self):
        end = datetime(2026, 12, 23, 21, tzinfo=timezone.utc)
        self.assertEqual(cm.ends(end, datetime(2026, 12, 21, tzinfo=timezone.utc)), "в полночь с 23 на 24 декабря")

    def test_new(self):
        h, made = self.html({"t": "new", "cases": ["cs-tigertooth"]})
        self.assertIn("77 132 ₽", h); self.assertIn("go-case__cs-tigertooth", h)
        h, made = self.html({"t": "new", "cases": ["cs-tigertooth", "cs-ice"], "games": ["slot"]})
        self.assertIn("Лёд &lt;3", h); self.assertIn("Конвейер", h); self.assertIn("3 НОВИНКИ", h)
        h, _ = self.html({"t": "new", "games": ["slot"]}); self.assertIn("go-slot", h)
        self.assertIsNone(cm.new({"t": "new", "games": ["nope"], "cases": ["gone"]}))

    def test_send_edit_story(self):
        calls, _ = self.go({"act": "new", "spec": PAY})
        self.assertEqual([c.args[0] for c in calls], ["sendRichMessage", "sendMessage"])
        self.assertEqual(re.findall(r"p:(\w+):7:p1", calls[1].args[1]["reply_markup"]), ["ok", "no", "alt", "sto"])
        calls, _ = self.go({"act": "new", "spec": W})
        self.assertEqual(re.findall(r"p:(\w+):7:p1", calls[1].args[1]["reply_markup"]), ["ok", "no", "alt"])
        calls, _ = self.go({"act": "alt", "spec": {**PAY, "v": 1}, "mid": 7, "ctl": 8})
        self.assertEqual([(c.args[0], c.args[1]["message_id"]) for c in calls], [("editMessageText", 7), ("editMessageText", 8)])
        calls, _ = self.go({"act": "story", "spec": PAY})
        self.assertEqual(calls[0].args[0], "sendPhoto")

    def test_failure_is_reported_without_secret(self):
        with mock.patch.dict("os.environ", {"GITHUB_EVENT_PATH": "/tmp/ev.json"}), mock.patch.object(channel_post, "api", side_effect=[RuntimeError("SECRET77"), {}]) as a, \
                contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
            Path("/tmp/ev.json").write_text(json.dumps({"client_payload": {"act": "new", "spec": PROMO, "pid": "p"}}), "utf-8")
            self.assertEqual(cm.main(), 1)
        self.assertNotIn("SECRET77", out.getvalue()); self.assertIn("Не получилось", a.call_args.args[1]["text"])

    def test_words(self):
        self.assertEqual([cm.many(n, "час", "часа", "часов") for n in (1, 2, 5, 11, 12, 21, 22, 111)], ["час", "часа", "часов", "часов", "часов", "час", "часа", "часов"])
        for lst in (cm.HEAD_REAL, cm.HEAD_DEMO, cm.NOTE_REAL, cm.NOTE_DEMO):
            for t in lst:
                channel_post.emoji(t)


if __name__ == "__main__":
    unittest.main()
