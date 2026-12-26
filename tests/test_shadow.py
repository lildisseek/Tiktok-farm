"""python3 -m unittest discover tests — тень и прогноз: таблица, прогноз, риск, сообщение после выхода поста."""
import datetime as dt
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import tt_format as f  # noqa: E402
import tt_shadow as s  # noqa: E402

NOW = 1798254720.0                                  # 26.12.2026, 06:12 МСК
H = 3600


def vid(k, age_h, views, text="Под кроватью вы не одни. И звонит какой-то шеф. #shm_project"):
    return {"id": str(7000 + k), "video_description": text, "create_time": int(NOW - age_h * H), "view_count": views, "like_count": 20, "comment_count": 2, "share_count": 1,
            "share_url": f"https://www.tiktok.com/@shm_project/video/{7000 + k}"}


class Report(unittest.TestCase):
    def run_check(self, vids, dark=(), user="shm_project", log=None, closed=(), **k):
        def page(u, i):
            v = next(x for x in vids if x["id"] == i)
            return None if i in closed else {"indexEnabled": i not in dark, "locationCreated": "CH", "aigcLabelType": 1, "brandOrganicType": 3002, "authorStats": {"followerCount": 2806, "heartCount": 119200, "videoCount": 79},
                                             "stats": {"playCount": v["view_count"], "diggCount": 25, "commentCount": 3, "shareCount": 2, "collectCount": "4"}}
        self.log = log or {"videos": {"1": {"u": "shm_project", "t": 1, "i": 1}, "2": {"u": "shm_project", "t": 2, "i": 1}}}
        import tg_stats
        with mock.patch.object(tg_stats, "public_videos", lambda u: vids), mock.patch.object(s, "page", page):
            return s.check(user, NOW, self.log, **k)

    def test_table(self):
        vids = [vid(1, 30, 971), vid(2, 50, 928), *[vid(i, 24 * i, 1000 + i) for i in range(4, 12)]]
        r = self.run_check(vids)
        t = f.table_report([r], dt.datetime.fromtimestamp(NOW, f.MSK))
        for x in ("🩺 Тень и прогноз", "👻 Тень", "✅ нет", "0 из 8", "🔮 ~", "▶️", "❤️", "💬", "🔃", "💾", "🇨🇭 Швейцария", "2 806", "🤖", "📢", "👌 обычно", "🛠 <b>Совет:</b>"):
            self.assertIn(x, t)
        self.assertEqual(t.count("<table"), 2)
        self.assertEqual((t.count("<tr>"), t.count("</tr>")), (t.count("</tr>"), t.count("<tr>")))
        self.assertEqual(r.status, ("💚", "в порядке"))
        self.assertNotIn("Скачив", t)
        text = f.render_account(r)
        self.assertIn("├ Тень: НЕТ ✅", text)

    def test_dark(self):
        """Последний ролик в тени: статус, риск по переходам и совет выдержать паузу; прогноза у него нет."""
        log = {"videos": {str(i): {"u": "x", "t": i, "i": v} for i, v in enumerate((0, 0, 0, 1, 1))}}
        r = self.run_check([vid(1, 5, 0), vid(2, 30, 300)], dark=("7001",), log=log)
        self.assertEqual(r.status[1], "в тени")
        self.assertIn("в тени 1 из 2".split()[2], f.table_account(r))
        self.assertIsNone(r.posts[0].forecast)
        self.assertGreater(r.next_post_risk, 50)
        self.assertRegex(r.advice, r"не раньше 28\.12, 01:12")
        r = self.run_check([vid(1, 5, 90), vid(2, 30, 0)], dark=("7002",))
        self.assertIn("последний ролик уже без неё", r.status[1])

    def test_page_did_not_open(self):
        r = self.run_check([vid(1, 5, 90), vid(2, 30, 500)], closed=("7001",))
        self.assertIsNone(r.posts[0].shadow)
        self.assertIn("❔", f.table_posts(r.posts))
        self.assertNotIn("7001", self.log["videos"])          # не видели — в журнал не пишем
        self.assertEqual(self.run_check([vid(1, 5, 90)], closed=("7001",)).status[1], "не открылся")

    def test_foreign_account_is_not_stored(self):
        self.run_check([vid(1, 30, 971)], user="someone")
        self.assertEqual(sorted(self.log["videos"]), ["1", "2"])

    def test_asked_video_goes_first(self):
        vids = [vid(i, 24 * i + 1, 900) for i in range(1, 15)]
        r = self.run_check(vids, only="7012")
        self.assertTrue(r.posts[0].mark and "7012" in r.posts[0].url)
        self.assertEqual(len(r.posts), 8)

    def test_forecast_is_kept_and_checked(self):
        """Первый прогноз держим как был и сверяем через трое суток, а не подгоняем задним числом."""
        old = [vid(i, 24 * i, 1000) for i in range(5, 14)]
        self.run_check([vid(1, 26, 800), *old])
        e, h = self.log["videos"]["7001"]["f"]
        self.assertEqual(h, 26.0)
        self.assertTrue(900 < e < 1050)
        log = self.log
        for v in log["videos"].values():
            v["t"] = v["t"] - 60 * H
        r = self.run_check([vid(1, 86, 1050), *old], log=log)
        self.assertEqual((log["videos"]["7001"]["f"], log["videos"]["7001"]["ok"]), ([e, 26.0], 1))
        self.assertEqual((r.forecasts_hit, r.forecasts_total), (1, 1))
        self.assertIn("✅", f.outcome(next(p for p in r.posts if "7001" in p.url)))


class Numbers(unittest.TestCase):
    def test_human(self):
        self.assertEqual([f.human(x) for x in (999, 1300, 83352, 999_949, 999_950, 1_124_632)], ["999", "1,3 тыс.", "83,4 тыс.", "999,9 тыс.", "1 млн", "1,1 млн"])
        self.assertEqual([f.about(x) for x in (971, 1043, 7512, 83352)], ["970", "1 050", "7 500", "83 500"])
        self.assertEqual([f.verdict(x)[1] for x in (299, 300, 1000, 5000, 20000, 50000)], ["провал", "слабо", "обычно", "хорошо", "сильно", "хит"])

    def test_forecast_curve(self):
        self.assertAlmostEqual(s.grown(72), 1.0)
        self.assertTrue(all(s.grown(a) < s.grown(b) for a, b in zip((.2, 1, 5, 24, 60, 90), (1, 5, 24, 60, 90, 180))))
        self.assertIsNone(s.forecast(5, .5, None))                     # новый аккаунт, полчаса: гадать не на чем
        self.assertEqual(s.forecast(0, 1, None), None)
        self.assertTrue(900 < s.forecast(90, 1, 1000) < 1100)          # свежий ролик тянется к медиане аккаунта
        self.assertAlmostEqual(s.forecast(810, 24, 5000), 1000, delta=2)      # через сутки — только его собственные цифры

    def test_risk_from_our_log(self):
        """Журнал в репозитории: 80 раз после ролика без тени тени не было, после тени — 4 из 5."""
        m = s.moves(json.load(open(s.LOG, encoding="utf-8")))
        self.assertGreaterEqual(m["ok"][1], 80)
        self.assertLess(s.risk({"videos": {str(i): {"u": "a", "t": i, "i": 1} for i in range(80)}}, False)[0], 3)


class AfterPost(unittest.TestCase):
    def go(self, shadow, n=1, was=None, when=1.0):
        import tg
        sent, log = [], {"videos": {"9": {"i": was}} if was is not None else {}}
        rep = f.AccountReport("mogglox", "Mogg City", [f.Post(1, dt.datetime.fromtimestamp(NOW - when * H, f.MSK), "Соседний робот", "https://www.tiktok.com/@mogglox/video/9", 143, shadow=shadow, age_h=when)], advice="Совет.")
        with mock.patch.object(s, "check", lambda *a, **k: rep), mock.patch.object(tg, "call", lambda m, **k: sent.append(k)):
            s.after_post({"who": "mogglox", "n": n, "since": NOW - 1.5 * H, "chats": "42,77"}, NOW, log)
        return sent

    def test_silent_unless_dark(self):
        self.assertEqual(self.go(False), [])
        self.assertEqual(self.go(None), [])
        got = self.go(True)
        self.assertEqual([x["chat_id"] for x in got], ["42", "77"])
        self.assertIn("ролик в тени", got[0]["text"])
        self.assertIn("проверю ещё раз", got[0]["text"])
        self.assertIn("тень ушла", self.go(False, n=2, was=0)[0]["text"])
        self.assertEqual(self.go(False, n=2, was=1), [])
        self.assertIn("Совет.", self.go(True, n=2, was=0)[0]["text"])
        self.assertEqual(self.go(True, when=30), [])                   # новый ролик ещё не виден, старый не обсуждаем


if __name__ == "__main__":
    unittest.main()
