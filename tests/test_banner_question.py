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

        staged = {"id": "town_e05", "posted": False, "video": __file__, "cover": __file__, "caption": "Текст", "title": "Серия",
                  "caption_msg_id": CARD, "sent_caption": "", "raw_meta": {}}
        for p in (mock.patch.dict(os.environ, {"TG_CHAT_ID": str(CHAT), "TG_TOPIC_DESC": "4", "GDRIVE_WEBAPP_URL": ""}),
                  mock.patch.object(vp.tg, "call", call), mock.patch.object(vp.voice_stage, "fetch_staged", lambda *a: dict(staged)),
                  mock.patch.object(vp.voice_stage, "save_json", self.saved.__setitem__),
                  mock.patch.object(vp.voice_stage, "load_json", lambda n: self.saved.get(n)),
                  mock.patch.object(vp.voice_stage, "mark_staged_posted", lambda *a: None),
                  mock.patch.object(vp.banner, "check", lambda v: {"banner": self.has_banner}),
                  mock.patch.object(vp.describe, "zernio_publish", lambda *a, **k: self.published.append(k["item_id"]) or {})):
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


if __name__ == "__main__":
    unittest.main()
