"""Таблица статистики: два канала в одном сообщении, прирост, новинки, повтор за тот же день."""
import datetime as dt
import json
import os
import re
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import tg_stats as st  # noqa: E402

NOW = dt.datetime(2026, 12, 23, 0, 1, tzinfo=st.MSK)
T = int(NOW.timestamp())


def vid(i, views, age_h, likes=1, text="Текст ролика"):
    return {"id": str(i), "video_description": text, "create_time": T - int(age_h * 3600), "view_count": views, "like_count": likes,
            "comment_count": 2, "share_count": 3, "share_url": f"https://www.tiktok.com/@a/video/{i}?utm=1"}


def acc(key, name, vids, f=10, before=None):
    return {"key": key, "name": name, "url": f"https://www.tiktok.com/@{name}", "has_stats": True, "followers": f, "likes": 100, "videos": len(vids or []), "vids": vids, "before": before}


BASE = {"_at": "22.12 00:01", "_ts": T - 86400, "_day": "2026-12-22", "1": {"v": 900, "l": 1}, "2": {"v": 50, "l": 2}}


class Table(unittest.TestCase):
    def html(self, accs, base=BASE, hist=None, daily=True, problems=None):
        self.hist = {"o": [{"date": "2026-12-22", "followers": 7, "likes": 90, "videos": 1, "views": 5}]} if hist is None else hist
        self.problems = [] if problems is None else problems
        body, self.snap = st.videos_html(accs, base, self.hist, "2026-12-23", NOW, daily, self.problems)
        return body.replace("\u00a0", " ")

    def test_both_channels(self):
        b = self.html([acc("o", "SHM_PROJECT", [vid(1, 1054, 60, 3), vid(2, 50, 80, 2)], 10),
                       acc("z", "Mogg City", [vid(11, 767, 3), vid(12, 93, 1)], 3, {"followers": 1, "likes": 2, "videos": 2})])
        top = b[b.index("<table"):b.index("</table>")]
        for x in ("SHM_PROJECT", "Mogg City", "Всего", "10 <i>+3</i>", "3 <i>+2</i>", "13 <i>+5</i>", "+154", "+860", "+1 014"):
            self.assertIn(x, top)
        self.assertEqual(len(re.findall("<h3>", b)), 2)
        self.assertIn("1 054 <i>+154</i>", b)
        self.assertEqual(b.count("🆕 <a"), 2)                      # оба ролика второго канала вышли за сутки
        self.assertNotIn("utm", b)
        self.assertEqual(self.snap["12"], {"v": 93, "l": 1})
        self.assertEqual(self.hist["z"][-1]["followers"], 3)
        self.assertEqual(self.hist["o"][-1]["views"], 5)           # просмотры в истории эта таблица не трогает

    def test_long_list_is_folded(self):
        b = self.html([acc("o", "A", [vid(i, i, i) for i in range(1, 16)])])
        self.assertIn("<summary>Ещё 9 видео</summary>", b)
        self.assertIn("Итого за 15", b)
        b = self.html([acc("o", "A", [vid(i, i, i) for i in range(1, 9)])])
        self.assertNotIn("<details>", b)

    def test_first_table_has_no_growth(self):
        b = self.html([acc("o", "A", [vid(1, 5, 1), vid(2, 6, 2)])], base={}, hist={})
        for x in ("🆕", "<i>+", "👁 +", "Курсив"):
            self.assertNotIn(x, b)

    def test_channel_that_failed_does_not_hide_the_other(self):
        b = self.html([acc("o", "A", [vid(1, 1000, 60)])], problems=["⚠️ Mogg City: HTTP 500"])
        self.assertIn("⚠️ Mogg City: HTTP 500", b)
        self.assertIn("1 000 <i>+100</i>", b)

    def test_valid_tags(self):
        """Только теги, которые Телеграм принимает в Rich Message, и все закрыты."""
        b = self.html([acc("o", "A<b>", [vid(i, i, i, text="Кто <там> & почему") for i in range(1, 16)]), acc("z", "B", [vid(20, 1, 1)])])
        stack = []
        for close, tag in re.findall(r"<(/?)([a-z0-9]+)[^>]*>", b):
            self.assertIn(tag, {"h2", "h3", "p", "table", "tr", "th", "td", "a", "b", "i", "details", "summary", "footer"})
            if close:
                self.assertEqual(stack.pop(), tag)
            else:
                stack.append(tag)
        self.assertEqual(stack, [])
        self.assertLess(len(b), 32000)

    def test_second_run_on_the_same_day_compares_with_yesterday(self):
        snap = {"_at": "23.12 00:01", "_ts": T, "_day": "2026-12-23", "1": {"v": 1054, "l": 3}, "_prev": BASE}
        self.assertEqual(st.baseline(snap, True, "2026-12-23"), BASE)
        self.assertNotIn("_prev", st.baseline(snap, True, "2026-12-24"))
        self.assertEqual(st.baseline(snap, True, "2026-12-24")["1"]["v"], 1054)
        self.assertEqual(st.baseline(snap, False, "2026-12-23")["1"]["v"], 1054)


class Accounts(unittest.TestCase):
    def get(self, slot_ok=True, public=None, zernio=None):
        def z(path, **p):
            if zernio:
                return zernio(path, **p)
            if p.get("metricType"):
                return {"metrics": {"follower_count": {"values": [{"date": "2026-12-22", "value": 1}, {"date": "2026-12-23", "value": 3}]}}}
            return {"metrics": {"follower_count": {"total": 3}, "likes_count": {"total": 64}, "video_count": {"total": 2}}}
        env = {"ZERNIO_API_KEY": "k1", "ZERNIO_API_KEY_2": "k2", **({"TT_REFRESH_TOKEN": "r"} if slot_ok else {})}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch.object(st, "refresh", lambda r: {"access_token": "a"}), \
                mock.patch.object(st, "user_info", lambda a: ({"open_id": "o", "display_name": "SHM_PROJECT", "follower_count": 5, "likes_count": 6, "video_count": 7}, True)), \
                mock.patch.object(st, "videos", lambda a, pages=3: [vid(1, 1, 1)]), mock.patch.object(st, "zernio", z), \
                mock.patch.object(st, "public_videos", public or (lambda u: [vid(11, 5, 1)])):
            self.problems = []
            return st.accounts("2026-12-23", self.problems)

    def test_second_channel_comes_without_a_token(self):
        keys = []

        def z(path, api_key="", **p):
            keys.append((p["accountId"], api_key))
            return {"metrics": {}} if p.get("metricType") else {"metrics": {"follower_count": {"total": 3}, "likes_count": {"total": 64}, "video_count": {"total": 2}}}
        cfg = st.tt_accounts.accounts()
        self.assertEqual([x["name"] for x in self.get(zernio=z)], [a["name"] for a in cfg.values()])
        ids = {v["id"]: k for k, v in cfg.items()}
        self.assertEqual({(ids[i], k) for i, k in keys}, {(k, "k2" if a.get("key") else "k1") for k, a in cfg.items() if k != "main"})      # у каждого аккаунта свой ключ Zernio
        a, b, *_ = self.get()
        self.assertEqual((a["name"], a["url"], a["followers"]), ("SHM_PROJECT", "https://www.tiktok.com/@shm_project", 5))
        self.assertEqual((b["name"], b["url"], b["followers"], b["likes"], b["videos"]), ("Mogg City", "https://www.tiktok.com/@mogglox", 3, 64, 2))
        self.assertEqual(b["before"]["followers"], 1)
        self.assertEqual(self.problems, [])

    def test_video_list_falls_back_to_zernio(self):
        def z(path, **p):
            if path == "analytics":
                return {"posts": [{"content": "Ворота", "publishedAt": "2026-12-22T20:57:41.370Z", "platformPostUrl": "https://www.tiktok.com/@mogglox/video/77",
                                   "analytics": {"views": 9, "likes": 2, "comments": 1, "shares": 0}}]}
            return {"metrics": {"follower_count": {"total": 3}}}

        def boom(u):
            raise RuntimeError("blocked")
        v = self.get(public=boom, zernio=z)[1]["vids"][0]
        self.assertEqual((v["id"], v["view_count"], v["like_count"]), ("77", 9, 2))

    def test_broken_second_channel(self):
        def z(path, **p):
            raise RuntimeError("Zernio: HTTP 500")
        got = self.get(zernio=z)
        self.assertEqual([a["name"] for a in got], ["SHM_PROJECT"])
        self.assertIn("Mogg City", self.problems[0])

    def test_channel_without_videos(self):
        def boom(u):
            raise RuntimeError("This account does not have any videos posted")
        got = self.get(public=boom, zernio=lambda path, **p: {"posts": []} if path == "analytics" else {"metrics": {"follower_count": {"total": 0}}})
        self.assertEqual((got[2]["vids"], self.problems), ([], []))
        body, _ = st.videos_html(got, {}, {}, "2026-12-23", NOW, True, [])
        self.assertIn("8BitAnim", body)


class Private(unittest.TestCase):
    """Кнопка «Статистика» в личке: ответ туда же, ночной снимок группы не трогаем."""
    def go(self, payload):
        import tempfile
        import tg_post
        sent, cwd = [], os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d)
            try:
                os.makedirs("stats")
                json.dump({**BASE, "_prev": {}}, open(st.VSNAP_DAILY, "w"))
                with mock.patch.dict(os.environ, {"TG_CHAT_ID": "-100", "TG_TOPIC_STATS": "3", "PAYLOAD": json.dumps(payload)}), \
                        mock.patch.object(st, "accounts", lambda *a, **k: [acc("o", "SHM_PROJECT", [vid(1, 1054, 60)])]), \
                        mock.patch.object(tg_post, "send_rich", lambda chat, thread, body, reply_to=None: sent.append((chat, thread, body))), \
                        mock.patch.object(st.tg, "call", lambda *a, **k: {}), mock.patch.object(sys, "argv", ["x"]):
                    st.main_videos()
                return sent, sorted(os.listdir("stats"))
            finally:
                os.chdir(cwd)

    def test_private(self):
        sent, files = self.go({"chat_id": 77, "ack_id": 5, "private": True})
        self.assertEqual((sent[0][:2], files), ((77, None), ["videos_daily.json"]))
        self.assertIn("прирост с 22.12 00:01", sent[0][2])

    def test_foreign_chat_is_still_refused(self):
        self.assertEqual(self.go({"chat_id": 77})[0], [])


if __name__ == "__main__":
    unittest.main()
