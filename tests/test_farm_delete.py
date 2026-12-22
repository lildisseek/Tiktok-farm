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
            return [{"name": f"2026-12-22 {item} x.mp4", "url": "u", "trashed": not dry}]

        env = {"TG_CHAT_ID": str(CHAT), "GDRIVE_WEBAPP_URL": "https://x", "GITHUB_REPOSITORY": "o/r"}
        for p in (mock.patch.dict(os.environ, env), mock.patch.object(fd.tg, "call", call),
                  mock.patch.object(fd.voice_stage, "assets", lambda: {n: {"n": n} for n in self.store}),
                  mock.patch.object(fd.voice_stage, "read_json", lambda a: self.store[a["n"]]),
                  mock.patch.object(fd.voice_stage, "delete_asset", lambda a: self.store.pop(a["n"])),
                  mock.patch.object(fd.gdrive, "trash", trash),
                  mock.patch.object(fd, "INDEX_FILE", idx), mock.patch.object(fd, "SEEN_FILE", seen)):
            p.start()
            self.addCleanup(p.stop)

    def report(self):
        return next(t for m, i, t in self.calls if m == "editMessageText" and i == 500)

    def test_removes_only_this_item(self):
        fd.run(CHAT, 102, 500)
        self.assertEqual(sorted(i for m, i, _ in self.calls if m == "deleteMessage"), [101, 102, 110, 111])
        self.assertFalse([n for n in self.store if "town_e07" in n or n in ("msg_101.json", "msg_111.json", "bnq_105.json")])
        self.assertTrue({"town_e08.mp4", "msg_103.json", "bnq_106.json", "wi_013.mp4"} <= set(self.store))
        self.assertEqual(self.trash, [("town_e07", "", False)])
        self.assertIn("публикация отменена", self.report())
        self.assertIn(("editMessageText", 105, "🗑 Серия удалена — публикация отменена."), self.calls)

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
