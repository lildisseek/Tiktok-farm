"""python3 -m unittest discover tests — вопрос «с баннером / без» перед публикацией приходит заметно."""
import json
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import voice_post as vp  # noqa: E402

CHAT, CARD, ACK = -100, 99, 128
PAYLOAD = {"chat_id": CHAT, "thread_id": 4, "reply_to_id": CARD, "ack_id": ACK, "message_id": None, "from_reaction": True,
           "audio_file_id": None, "note": ""}


class Question(unittest.TestCase):
    def setUp(self):
        self.calls, self.saved, self.published, self.cant_delete = [], {}, [], False

        def call(method, files=None, **p):
            if method == "deleteMessage" and self.cant_delete:
                raise RuntimeError("Telegram deleteMessage: Bad Request: message can't be deleted")
            self.calls.append((method, p))
            return {"message_id": 140}

        self.item, self.caption = "town_e05", "Ты бы вышел?\n\n#вэтомгороде #shm_project #WinDrop"
        staged = lambda *a: {"id": self.item, "posted": False, "video": __file__, "cover": __file__, "caption": self.caption,
                             "title": "Серия", "caption_msg_id": CARD, "sent_caption": "", "raw_meta": {}}

        def publish(video, cover, caption, cover_ms=0, item_id="", ad=True):
            self.published.append(item_id)
            self.post = {"caption": caption, "ad": ad}
            return {}
        for p in (mock.patch.dict(os.environ, {"TG_CHAT_ID": str(CHAT), "TG_TOPIC_DESC": "4", "GDRIVE_WEBAPP_URL": "",
                                               "HASHTAGS": "#SHM_PROJECT #WinDrop #Сериал"}),
                  mock.patch.object(vp.tg, "call", call), mock.patch.object(vp.voice_stage, "fetch_staged", staged),
                  mock.patch.object(vp.voice_stage, "save_json", self.saved.__setitem__),
                  mock.patch.object(vp.voice_stage, "load_json", lambda n: self.saved.get(n)),
                  mock.patch.object(vp.voice_stage, "mark_staged_posted", lambda *a: None),
                  mock.patch.object(vp.banner, "check", lambda v: {"banner": self.has_banner}),
                  mock.patch.object(vp.banner, "insert", lambda *a, **k: {}),
                  mock.patch.object(vp.describe, "send_album", lambda *a, **k: {"message_id": 150}),
                  mock.patch.object(vp.describe, "zernio_publish", publish)):
            p.start()
            self.addCleanup(p.stop)
        self.has_banner = False

    def ask(self):
        vp.run_telegram_voice(json.dumps(PAYLOAD))
        return next(p for m, p in self.calls if m == "sendMessage")

    def test_new_message_with_buttons(self):
        """Правка старого сообщения приходит без уведомления — вопрос должен быть новым сообщением под карточкой."""
        q = self.ask()
        self.assertEqual([b["callback_data"] for b in q["reply_markup"]["inline_keyboard"][0]], ["bn:add", "bn:skip"])
        self.assertEqual((q["chat_id"], q["message_thread_id"], q["reply_parameters"]["message_id"]), (CHAT, "4", CARD))
        self.assertIn("ещё не опубликована", q["text"])
        self.assertFalse(q.get("disable_notification"))
        self.assertIn(("deleteMessage", {"chat_id": CHAT, "message_id": ACK}), self.calls)
        self.assertEqual(self.published, [])

    def test_answer_finds_the_question(self):
        self.ask()
        self.assertEqual(list(self.saved), ["bnq_140.json"])
        vp.run_telegram_voice(json.dumps({"chat_id": CHAT, "banner_q": 140, "banner": "skip"}))
        self.assertEqual(self.published, ["town_e05"])
        done = [p for m, p in self.calls if m == "editMessageText"][-1]
        self.assertEqual(done["message_id"], 140)
        self.assertIn("Загружено", done["text"])

    def test_ack_not_deletable(self):
        self.cant_delete = True
        self.ask()
        ack = [p for m, p in self.calls if m == "editMessageText" and p["message_id"] == ACK]
        self.assertIn("ещё не опубликована", ack[0]["text"])

    def test_banner_inside_no_question(self):
        self.has_banner = True
        vp.run_telegram_voice(json.dumps(PAYLOAD))
        self.assertEqual((self.saved, self.published), ({}, ["town_e05"]))

    def answer(self, choice, note=""):
        vp.run_telegram_voice(json.dumps({**PAYLOAD, "note": note}))
        vp.run_telegram_voice(json.dumps({"chat_id": CHAT, "banner_q": 140, "banner": choice}))
        return self.post

    def test_town_without_banner_is_not_an_ad(self):
        """Без баннера серия «В этом городе» идёт без #WinDrop в подписи — и поэтому без пометки «рекламный контент»."""
        post = self.answer("skip")
        self.assertFalse(post["ad"])
        self.assertNotIn("windrop", post["caption"].lower())
        self.assertTrue(post["caption"].startswith("Ты бы вышел?\n\n#вэтомгороде #shm_project"))
        self.assertIn("#Сериал", post["caption"])
        q = next(p for m, p in self.calls if m == "sendMessage")
        self.assertIn("без пометки «рекламный контент»", q["text"])

    def test_with_banner_stays_marked(self):
        post = self.answer("add")
        self.assertTrue(post["ad"])
        self.assertIn("#WinDrop", post["caption"])
        self.has_banner = True
        vp.run_telegram_voice(json.dumps(PAYLOAD))
        self.assertTrue(self.post["ad"])
        self.assertIn("#WinDrop", self.post["caption"])

    def test_other_series_keep_the_tag_and_the_mark(self):
        self.item = "gd_1CfAJH1F1vq2"
        post = self.answer("skip")
        self.assertTrue(post["ad"])
        self.assertIn("#WinDrop", post["caption"])

    def test_brand_in_own_text_keeps_the_mark(self):
        """Владелец сам написал про WinDrop — текст не режем, пометка остаётся."""
        post = self.answer("skip", note="пост Заходи на WinDrop")
        self.assertTrue(post["ad"])
        self.assertIn("Заходи на WinDrop", post["caption"])


class Zernio(unittest.TestCase):
    def kind(self, **k):
        sent = []

        class R:
            ok, status_code, text = True, 200, ""

            def __init__(self, j):
                self.j = j

            def json(self):
                return self.j

        def post(url, **kw):
            sent.append(kw["json"])
            return R({"uploadUrl": "u", "publicUrl": "p"} if "presign" in url else
                     {"post": {"_id": "1", "platforms": [{"platform": "tiktok", "status": "published"}]}})
        with mock.patch.dict(os.environ, {"ZERNIO_API_KEY": "k", "SPONSOR_THIRD_PARTY": "0"}), \
                mock.patch.object(vp.describe.requests, "post", post), \
                mock.patch.object(vp.describe.requests, "put", lambda *a, **kw: R({})):
            vp.describe.zernio_publish(__file__, __file__, "Текст", item_id="town_e06", **k)
        return sent[-1]["tiktokSettings"]["commercialContentType"]

    def test_mark(self):
        self.assertEqual(self.kind(ad=False), "none")
        self.assertEqual(self.kind(), "brand_organic")


if __name__ == "__main__":
    unittest.main()
