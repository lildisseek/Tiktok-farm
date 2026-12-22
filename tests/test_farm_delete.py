"""python3 -m unittest discover tests — удаление серии по 👎 на поддельных Телеграме, GitHub и Диске."""
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import farm_delete as fd  # noqa: E402

CHAT = -100


def card(item, ids, **k):
    return {"id": item, "title": f"Серия {item}", "msg_ids": ids, "caption_msg_id": ids[0],
            "video_asset": f"{item}.mp4", "cover_asset": f"{item}.cover.jpg", **k}


class Farm(unittest.TestCase):
    def setUp(self):
        self.store = {}
        for item, ids, k in (("town_e07", [101, 102], {}), ("town_e08", [103, 104], {}), ("town_e07", [110, 111], {}),
                             ("wi_013", [63, 64], {"posted": True, "post_url": "https://t/1"}), ("gd_1CfAJH1F1vq2", [56, 57], {})):
            for m in ids:
                self.store[f"msg_{m}.json"] = card(item, ids, **k)
            self.store[f"{item}.mp4"] = self.store[f"{item}.cover.jpg"] = None
        self.store["bnq_105.json"] = {"chat_id": CHAT, "reply_to_id": 101}
        self.store["bnq_106.json"] = {"chat_id": CHAT, "reply_to_id": 103}
        self.calls, self.trash, self.no_rights = [], [], False
        # Диск: id, имя, подпапка. Серии ChatGPT лежат под своими именами, без нашего id.
        town = "В этом городе"
        self.drive = [dict(id=i, name=n, folder=f, trashed=False) for i, n, f in (
            ("v7", "2026-12-22 town_e07 Седьмая.mp4", town), ("c7", "2026-12-22 town_e07 Седьмая обложка.jpg", town),
            ("v8", "2026-12-22 town_e08 Восьмая.mp4", town), ("w13", "2026-12-18 wi_013 Что если.mp4", "Что если/2026-12"),
            ("1CfAJH1F1vq2RRR", "Свидетель — 1 серия.mp4", "Вася/Свидетель"),
            ("g1", "В этом городе — 01. Овации.mp4", town), ("v1", "2026-12-20 town_e01 Овации серия 01.mp4", town),
            ("p1", "2026-12-20 town_ep01 Овации — серия 1.mp4", town),
            ("g2", "В этом городе — 02. Слабо повторить.mp4", town), ("c2", "2026-12-22 town_ep02 Слабо повторить обложка.jpg", town),
            ("g3a", "В этом городе — 03. Танцуй или съедят.mp4", town),
            ("g3b", "В этом городе — 03. Танцуй или съедят — v2. Я смог. Один раз.mp4", town),
            ("g12", "В этом городе — 12. Слабо повторить.mp4", town), ("k2", "02. Слабо повторить.mp4", "Креативы"))]
        d = tempfile.mkdtemp()
        idx, seen = os.path.join(d, "index.json"), os.path.join(d, "seen.json")
        json.dump([{"id": "wi_013", "status": "posted"}, {"id": "wi_014", "status": "delivered"}], open(idx, "w"))
        json.dump({"1CfAJH1F1vq2RRR": {"name": "Свидетель"}, "zzz": {}}, open(seen, "w"))
        self.idx, self.seen = idx, seen

        def call(method, files=None, **p):
            if method == "deleteMessage" and self.no_rights:
                raise RuntimeError("Telegram deleteMessage: Bad Request: message can't be deleted")
            if method in ("getMe", "getChatMember"):
                return {"id": 1, "status": "administrator", "can_delete_messages": True}
            self.calls.append((method, p.get("message_id"), p.get("text") or p.get("caption")))
            return {}

        def trash(item, file_id="", dry=False):
            self.trash.append((item, file_id, dry))
            hit = [f for f in self.drive if not f["trashed"] and (f["name"][11:].startswith(item + " ") or f["id"] == file_id)]
            for f in hit:
                f["trashed"] = not dry
            return [dict(f, url="u/" + f["id"]) for f in hit]

        def listing():
            return [dict(f) for f in self.drive if not f["trashed"] and f["name"].endswith(".mp4")]

        env = {"TG_CHAT_ID": str(CHAT), "GDRIVE_WEBAPP_URL": "https://x", "GITHUB_REPOSITORY": "o/r"}
        for p in (mock.patch.dict(os.environ, env), mock.patch.object(fd.tg, "call", call),
                  mock.patch.object(fd.voice_stage, "assets", lambda: {n: {"n": n} for n in self.store}),
                  mock.patch.object(fd.voice_stage, "read_json", lambda a: self.store[a["n"]]),
                  mock.patch.object(fd.voice_stage, "delete_asset", lambda a: self.store.pop(a["n"])),
                  mock.patch.object(fd.gdrive, "trash", trash), mock.patch.object(fd.gdrive, "list_videos", listing),
                  mock.patch.object(fd, "INDEX_FILE", idx), mock.patch.object(fd, "SEEN_FILE", seen)):
            p.start()
            self.addCleanup(p.stop)

    def gone(self):
        return sorted(f["id"] for f in self.drive if f["trashed"])

    def add(self, item, ids, title, **k):
        for m in ids:
            self.store[f"msg_{m}.json"] = {**card(item, ids, **k), "title": title}
        self.store[f"{item}.mp4"] = self.store[f"{item}.cover.jpg"] = None

    def report(self):
        return next(t for m, i, t in self.calls if m == "editMessageText" and i == 500)

    def test_removes_only_this_item(self):
        fd.run(CHAT, 102, 500)
        self.assertEqual(sorted(i for m, i, _ in self.calls if m == "deleteMessage"), [101, 102, 110, 111])
        self.assertFalse([n for n in self.store if "town_e07" in n or n in ("msg_101.json", "msg_111.json", "bnq_105.json")])
        self.assertTrue({"town_e08.mp4", "msg_103.json", "bnq_106.json", "wi_013.mp4"} <= set(self.store))
        self.assertEqual(self.trash, [("town_e07", "", False)])
        self.assertEqual(self.gone(), ["c7", "v7"])
        self.assertIn("публикация отменена", self.report())
        self.assertIn(("editMessageText", 105, "🗑 Серия удалена — публикация отменена."), self.calls)

    def test_removes_subtitle_free_version(self):
        for m in (103, 104):
            self.store[f"msg_{m}.json"]["nosub_asset"] = "town_e08.nosub.mp4"
        self.store["town_e08.nosub.mp4"] = None
        fd.run(CHAT, 103, 500)
        self.assertNotIn("town_e08.nosub.mp4", self.store)

    def test_dry_changes_nothing(self):
        before = dict(self.store)
        fd.run(CHAT, 101, None, dry=True)
        self.assertEqual((self.store, self.calls, self.trash), (before, [], [("town_e07", "", True)]))

    def test_posted_and_index(self):
        fd.run(CHAT, 63, 500)
        self.assertIn("пост в TikTok остался", self.report())
        rows = {r["id"]: r["status"] for r in json.load(open(self.idx))}
        self.assertEqual(rows, {"wi_013": "deleted", "wi_014": "delivered"})

    def test_drive_source(self):
        fd.run(CHAT, 56, 500)
        self.assertEqual(self.trash, [("gd_1CfAJH1F1vq2", "1CfAJH1F1vq2RRR", False)])
        seen = json.load(open(self.seen))
        self.assertIn("deleted_at", seen["1CfAJH1F1vq2RRR"])
        self.assertNotIn("deleted_at", seen["zzz"])

    def test_no_rights_marks_caption(self):
        self.no_rights = True
        fd.run(CHAT, 103, 500)
        self.assertIn(("editMessageCaption", 103), [c[:2] for c in self.calls])
        self.assertIn("Удаление сообщений", self.report())
        self.assertNotIn("town_e08.mp4", self.store)

    def test_old_drive_script(self):
        with mock.patch.object(fd.gdrive, "trash", side_effect=fd.gdrive.OldScript("x")):
            fd.run(CHAT, 103, 500)
        self.assertIn("скрипт Диска ещё не обновлён", self.report())
        self.assertNotIn("town_e08.mp4", self.store)

    def test_drive_video_without_our_id(self):
        """Серию положил на Диск ChatGPT: в имени нет id, но название и номер те же — видео тоже уходит в корзину."""
        self.add("town_ep02", [111, 112], "Слабо повторить — серия 2")
        fd.run(CHAT, 111, 500)
        self.assertEqual(self.gone(), ["c2", "g2"])
        self.assertIn("видео: 1, обложек: 1", self.report())

    def test_drive_all_versions(self):
        self.add("town_ep03", [115, 116], "Танцуй или съедят — серия 3")
        fd.run(CHAT, 115, 500)
        self.assertEqual(self.gone(), ["g3a", "g3b"])

    def test_drive_ids_from_card(self):
        """Если в карточке записан точный id файла, по названию не ищем."""
        self.add("town_ep03", [115, 116], "Танцуй или съедят — серия 3", drive_ids=["g3b"])
        fd.run(CHAT, 115, 500)
        self.assertEqual(self.gone(), ["g3b"])

    def test_same_title_two_authors(self):
        """«Овации — серия 1» есть моя (town_e01) и ChatGPT (town_ep01): 👎 убирает только свою."""
        self.add("town_e01", [91, 92], "Овации — серия 1")
        fd.run(CHAT, 91, 500)
        self.assertEqual(self.gone(), ["v1"])
        self.add("town_ep01", [95, 96], "Овации — серия 1")
        fd.run(CHAT, 95, 501)
        self.assertEqual(self.gone(), ["g1", "p1", "v1"])

    def test_no_video_on_drive(self):
        self.drive = [f for f in self.drive if f["id"] != "g2"]
        self.add("town_ep02", [111, 112], "Слабо повторить — серия 2")
        fd.run(CHAT, 111, 500)
        self.assertEqual(self.gone(), ["c2"])
        self.assertIn("видео этой серии на Диске не нашёл", self.report())

    def test_listing_failed(self):
        self.add("town_ep02", [111, 112], "Слабо повторить — серия 2")
        with mock.patch.object(fd.gdrive, "list_videos", side_effect=RuntimeError("нет списка")):
            fd.run(CHAT, 111, 500)
        self.assertEqual(self.gone(), ["c2"])
        self.assertIn("обложек: 1", self.report())
        self.assertIn("нет списка", self.report())

    def test_drive_only_by_item(self):
        """Карточки уже нет: доудалить файлы с Диска можно по id серии и названию."""
        n = dict(self.store)
        fd.run_item("town_ep02", "Слабо повторить — серия 2", dry=True)
        self.assertEqual(self.gone(), [])
        fd.run_item("town_ep02", "Слабо повторить — серия 2")
        self.assertEqual(self.gone(), ["c2", "g2"])
        self.assertEqual((self.store, self.calls), (n, []))

    def test_second_time_and_foreign_chat(self):
        fd.run(CHAT, 102, 500)
        n = len(self.trash)
        fd.run(CHAT, 102, 501)
        self.assertIn(("editMessageText", 501, "ℹ️ Эта серия уже удалена из фермы."), self.calls)
        fd.run(-200, 103, 502)
        self.assertEqual(len(self.trash), n)
        self.assertIn("town_e08.mp4", self.store)


if __name__ == "__main__":
    unittest.main()
