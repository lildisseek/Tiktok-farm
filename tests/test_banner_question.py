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
        self.calls, self.saved, self.published, self.cant_delete, self.inserted = [], {}, [], False, []

        def call(method, files=None, **p):
            if method == "deleteMessage" and self.cant_delete:
                raise RuntimeError("Telegram deleteMessage: Bad Request: message can't be deleted")
            self.calls.append((method, p))
            return {"message_id": 140}

        self.item, self.caption = "town_e05", "Ты бы вышел?\n\n#вэтомгороде #shm_project #WinDrop"
        self.card_acc = ""                       # аккаунт, записанный в карточке
        self.known, self.checks = None, 0        # has_banner в карточке; сколько раз искали баннер в ролике

        def staged(reply_to, work, subs=True):
            self.subs = subs
            return {"id": self.item, "posted": False, "video": __file__, "cover": __file__, "caption": self.caption, "title": "Серия",
                    "caption_msg_id": CARD, "sent_caption": "", "raw_meta": {}, "has_banner": self.known, "account": self.card_acc}

        def check(v):
            self.checks += 1
            return {"banner": self.has_banner}

        self.post = None
        self.gates, self.answers = [], {}        # кнопка «Отменить»: что спросили у бота и что он ответил

        def gate(chat, ack, act, acc=""):
            self.gates.append((chat, ack, act))
            self.done_acc = acc if act == "done" else ""
            v = self.answers.get(act)
            if isinstance(v, Exception):
                raise v
            return v or ("go" if act == "go" else None)

        def publish(video, cover, caption, cover_ms=0, item_id="", ad=True, ai=True, acc=None, before_post=None):
            if before_post:
                before_post()
            self.published.append(item_id)
            self.post = {"caption": caption, "ad": ad, "ai": ai, "acc": acc}
            return {}
        for p in (mock.patch.dict(os.environ, {"TG_CHAT_ID": str(CHAT), "TG_TOPIC_DESC": "4", "GDRIVE_WEBAPP_URL": "",
                                               "HASHTAGS": "#SHM_PROJECT #WinDrop #Сериал"}),
                  mock.patch.object(vp.tg, "call", call), mock.patch.object(vp.voice_stage, "fetch_staged", staged),
                  mock.patch.object(vp.voice_stage, "save_json", self.saved.__setitem__),
                  mock.patch.object(vp.voice_stage, "load_json", lambda n: self.saved.get(n)),
                  mock.patch.object(vp.voice_stage, "mark_staged_posted", lambda *a: None),
                  mock.patch.object(vp.banner, "check", check),
                  mock.patch.object(vp.banner, "insert", lambda *a, **k: self.inserted.append(k.get("kind")) or {}),
                  mock.patch.object(vp.describe, "send_album", lambda *a, **k: setattr(self, "head", " ".join(a[4])) or {"message_id": 150}),
                  mock.patch.object(vp, "gate", gate, create=True), mock.patch.object(vp.describe, "zernio_publish", publish)):
            p.start()
            self.addCleanup(p.stop)
        self.has_banner = False

    def ask(self):
        vp.run_telegram_voice(json.dumps(PAYLOAD))
        return next(p for m, p in self.calls if m == "sendMessage")

    def test_new_message_with_buttons(self):
        """Правка старого сообщения приходит без уведомления — вопрос должен быть новым сообщением под карточкой."""
        q = self.ask()
        self.assertEqual([b["callback_data"] for row in q["reply_markup"]["inline_keyboard"] for b in row], ["bn:v2", "bn:new", "bn:old", "bn:skip"])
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
        self.assertEqual(post["caption"], "Ты бы вышел?\n\n#вэтомгороде #mogglox")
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

    def test_each_account_has_its_own_tag(self):
        """На @mogglox нет ни слова про SHM, на @shm_project — про mogglox; общие теги фермы — только в основной."""
        for choice in ("skip", "add"):
            self.item, self.caption = "town_e05", "Ты бы вышел?\n\n#вэтомгороде #shm_project #WinDrop"
            cap = self.answer(choice)["caption"]
            self.assertNotIn("shm", cap.lower())
            self.assertEqual(cap.count("#mogglox"), 1)
            self.assertEqual("#WinDrop" in cap, choice == "add")
        self.item, self.caption = "gd_1CfAJH1F1vq2", "Кто звонит?\n\n#страшилки #mogglox"
        cap = self.answer("skip")["caption"]
        self.assertEqual(cap, "Кто звонит?\n\n#страшилки #shm_project #WinDrop #Сериал")
        self.item = "town_e06"
        self.assertEqual(self.answer("skip", note="пост Привет от @shm_project и SHM_PROJECT")["caption"], "Привет от @mogglox и mogglox\n\n#mogglox")

    def test_ai_mark_follows_the_panel(self):
        for item, choice, want in (("town_e06", True, True), ("town_e06", False, False), ("gd_1", False, False), ("gd_1", True, True), ("town_e06", None, False), ("gd_1", None, True)):
            self.item = item
            vp.run_telegram_voice(json.dumps({**PAYLOAD, "panel": True, "banner": "skip", **({} if choice is None else {"ai_label": choice})}))
            self.assertIs(self.post["ai"], want, (item, choice))

    def test_brand_in_own_text_keeps_the_mark(self):
        """Владелец сам написал про WinDrop — текст не режем, пометка остаётся."""
        post = self.answer("skip", note="пост Заходи на WinDrop")
        self.assertTrue(post["ad"])
        self.assertIn("Заходи на WinDrop", post["caption"])

    def go(self, banner="skip", subs=True, **k):
        """Панель после 👍: выбор уже сделан кнопками."""
        vp.run_telegram_voice(json.dumps({"panel": True, "chat_id": CHAT, "thread_id": 4, "reply_to_id": CARD, "ack_id": ACK,
                                          "banner": banner, "subs": subs, "from_reaction": True, **k}))
        return self.post

    def test_panel_publishes_without_questions(self):
        self.known = False
        post = self.go()
        self.assertEqual((self.published, self.inserted, self.saved, self.checks, self.subs), (["town_e05"], [], {}, 0, True))
        self.assertFalse(post["ad"])
        self.assertNotIn("windrop", post["caption"].lower())
        self.assertFalse([1 for m, _ in self.calls if m == "sendMessage"])

    def edits(self):
        return [p["text"] for m, p in self.calls if m == "editMessageText"]

    def test_last_moment_to_cancel(self):
        """Перед самой отправкой занимаем сообщение: дальше отменить нельзя, и кнопка пропадает."""
        self.known = False
        self.go()
        self.assertEqual(self.gates, [(CHAT, ACK, "peek"), (CHAT, ACK, "go"), (CHAT, ACK, "done")])
        self.assertEqual(self.done_acc, "town")              # по этому аккаунту бот через час проверит ролик на тень
        self.assertIn("отменить уже нельзя", self.edits()[0])
        self.assertIn("Загружено в TikTok", self.edits()[-1])

    def test_cancelled(self):
        """Отменили до начала или в последний момент — не публикуем и сообщение «Отменено» не трогаем."""
        self.known = False
        for v in ("cancel", "other"):                    # other — GitHub принял задание дважды, публикует первый запуск
            for when in ("peek", "go"):
                self.answers = {when: v}
                self.go("v2")
                self.assertEqual((self.published, self.edits()), ([], []), when)
        self.assertEqual(len(self.inserted), 2)          # отмена до начала — баннер даже не вставляли

    def fail(self, err, off=False, **k):
        """Публикация упала. off — после того, как ролик отдали на отправку. Возвращает текст и кнопку под ним."""
        def publish(*a, before_post=None, **kw):
            if off and before_post:
                before_post()
            raise err
        self.calls.clear()
        with mock.patch.object(vp.describe, "zernio_publish", publish), self.assertRaises(type(err)):
            self.go(k.pop("banner", "v2"), **k)
        last = [p for m, p in self.calls if m == "editMessageText"][-1]
        return last["text"], ((last.get("reply_markup") or {}).get("inline_keyboard") or [[{}]])[0][0].get("callback_data")

    def test_failure_needs_no_hands(self):
        """Сорвалось: автопубликация повторит сама, иначе под текстом кнопка с теми же настройками. Непонятно, вышел ли, — просим посмотреть."""
        self.known, no = False, vp.describe.NotPosted
        text, b = self.fail(OSError("обрыв"))
        self.assertRegex(text, r"^🎬 Серия\n❌ Не вышло опубликовать: обрыв$")
        self.assertRegex(b, rf"^pn:go:{CARD}:51\d1[01]$")
        self.answers = {"fail": "10:48"}
        self.assertEqual((self.fail(no("разовое", again=True), off=True)[1], "Повторю сам в 10:48" in self.fail(OSError("обрыв"))[0]), (None, True))
        self.assertNotIn("Повторю", self.fail(no("ролик длинный"), off=True)[0])      # отказ по делу сам не повторяем
        text, b = self.fail(RuntimeError("HTTP 502"), off=True)
        self.assertIn("посмотри в TikTok", text)
        self.assertNotIn("Повторю", text)
        self.assertTrue(b)

    def test_retry_button_keeps_the_settings(self):
        import re
        js = open(os.path.join(os.path.dirname(__file__), "..", "bot", "worker.js"), encoding="utf-8").read()
        acc = re.findall(r'\{ key: "(\w+)", name: "([^"]+)", user: "([\w.]+)", tag: "#(\w+)"', js)
        self.assertEqual(acc, [(k, a["name"], a["username"], a.get("tag") or a["username"]) for k, a in vp.describe.accounts().items()])
        for k, want in (({"banner": "skip", "subs": False, "account": "town", "ai_label": False, "ad_label": False}, "00100"), ({"banner": "old", "account": "bit8"}, "11211"),
                        ({"banner": "new", "account": "main", "ai_label": True}, "41011")):
            self.assertEqual(vp.retry_button({"reply_to_id": 7, **k}, False)["inline_keyboard"][0][0]["callback_data"], f"pn:go:7:{want}")
        self.assertIn(":21", vp.retry_button({"reply_to_id": 7, "banner": "skip"}, True)["inline_keyboard"][0][0]["callback_data"])

    def test_gate_is_down(self):
        """Не узнали, отменил ли владелец, — не публикуем: повторить легко, вернуть пост нельзя."""
        self.known, self.answers = False, {"go": RuntimeError("не смог проверить")}
        with self.assertRaises(RuntimeError):
            self.go()
        self.assertEqual(self.published, [])
        self.assertIn("не смог проверить", self.edits()[-1])

    def test_voice_reply_has_no_cancel_button(self):
        self.has_banner = True
        vp.run_telegram_voice(json.dumps(PAYLOAD))
        self.assertEqual((self.gates, self.published), ([], ["town_e05"]))
        self.gates.clear()
        self.has_banner = False
        self.answer("skip")                              # а у ответа на вопрос про баннер — есть, на самом вопросе
        self.assertEqual(self.gates, [(CHAT, 140, "peek"), (CHAT, 140, "go"), (CHAT, 140, "done")])

    def test_panel_without_subtitles(self):
        self.known = False
        self.go(subs=False)
        self.assertFalse(self.subs)
        done = [p for m, p in self.calls if m == "editMessageText"][-1]
        self.assertEqual(done["message_id"], ACK)
        self.assertIn("без субтитров", done["text"])

    def test_panel_inserts_banner_once(self):
        self.known = False
        post = self.go("add")
        self.assertEqual((len(self.inserted), post["ad"]), (1, True))
        self.assertIn("#WinDrop", post["caption"])
        self.known, self.has_banner = None, True      # баннер уже вшит — второй не вставляем
        self.go("add")
        self.assertEqual(len(self.inserted), 1)

    def test_chosen_banner_is_inserted(self):
        """Три баннера: V2, новый, старый; «add» присылают панели и вопросы, отправленные до них."""
        self.known = False
        for choice, want in (("v2", "v2"), ("new", "new"), ("old", "old"), ("add", "old")):
            self.inserted.clear()
            post = self.go(choice)
            self.assertEqual((self.inserted, post["ad"]), ([want], True))
            self.assertIn(f"{vp.banner.NAMES[want]} вставлен", self.head)
        self.inserted.clear()
        self.answer("v2")
        self.assertEqual(self.inserted, ["v2"])
        for files in vp.banner.SETS.values():
            self.assertTrue(files and all(os.path.exists(f) for f in files), files)

    def test_account_from_panel_or_card(self):
        """Аккаунт с панели главнее записанного в карточке, тот — главнее id серии."""
        self.known, self.item, self.caption = False, "tg_77", "Последний уровень\n\n#8бит #shm_project #WinDrop"
        self.assertEqual((self.go()["acc"], self.post["caption"]), ("main", "Последний уровень\n\n#8бит #shm_project #WinDrop #Сериал"))
        self.card_acc = "bit8"
        post = self.go()
        self.assertEqual((post["acc"], post["ad"], post["ai"], post["caption"]), ("bit8", False, False, "Последний уровень\n\n#8бит #8BitStories"))
        self.assertEqual(self.go("v2")["caption"], "Последний уровень\n\n#8бит #8BitStories #WinDrop")
        self.assertEqual(self.go(account="town")["caption"], "Последний уровень\n\n#8бит #mogglox")
        self.assertEqual(self.go(account="нет такого")["acc"], "bit8")

    def test_ad_label_follows_the_panel(self):
        """Кнопка «Рекламный контент»: без баннера — как выбрано, с баннером пометка остаётся всегда."""
        for item, choice, want in (("town_e05", None, False), ("town_e05", True, True), ("gd_1", None, True), ("gd_1", False, False)):
            self.item = item
            post = self.go(**({} if choice is None else {"ad_label": choice}))
            self.assertEqual((post["ad"], "windrop" in post["caption"].lower()), (want, want), (item, choice))
        self.assertTrue(self.go("v2", ad_label=False)["ad"])
        self.has_banner = True
        self.assertTrue(self.go("skip", ad_label=False)["ad"])

    def test_panel_finds_banner_inside(self):
        """Выбрали «без баннера», а он уже в ролике: это реклама — пометка и #WinDrop остаются."""
        self.has_banner = True
        post = self.go("skip")
        self.assertEqual(self.checks, 1)
        self.assertTrue(post["ad"])
        self.assertIn("#WinDrop", post["caption"])
        self.assertIn("баннер уже был в ролике", [p for m, p in self.calls if m == "editMessageText"][-1]["text"])


class Gate(unittest.TestCase):
    """Спрашиваем у бота, не нажали ли «Отменить»."""
    def ask(self, act, *replies):
        self.sent, self.logs, left = [], [], list(replies)

        class R:
            def __init__(self, code, v):
                self.ok, self.status_code, self.v = code == 200, code, v

            def json(self):
                return {"v": self.v}

        def post(url, **kw):
            self.sent.append((url, kw))
            r = left.pop(0)
            if isinstance(r, Exception):
                raise r
            return R(*r)
        with mock.patch.dict(os.environ, {"TG_BOT_TOKEN": " 1:t\n"}), mock.patch.object(vp.tg, "call", lambda m, **k: {"url": "https://bot.example/"}), \
                mock.patch.object(vp.requests, "post", post), mock.patch.object(vp.time, "sleep", lambda s: None), mock.patch.object(vp, "log", lambda *a: self.logs.append(" ".join(map(str, a)))):
            return vp.gate(-100, 500, act)

    def test_answer(self):
        import hashlib
        self.assertEqual(self.ask("go", (200, "cancel")), "cancel")
        (url, kw), = self.sent
        self.assertEqual((url, kw["json"]), ("https://bot.example/gate", {"key": "-100:500", "act": "go"}))
        self.assertEqual(kw["headers"], {"X-Telegram-Bot-Api-Secret-Token": hashlib.sha256(b"1:t:webhook").hexdigest()[:48]})
        self.assertIsNone(self.ask("peek", (200, None)))
        with mock.patch.dict(os.environ, {"GITHUB_RUN_ID": "11"}):
            self.assertEqual([self.ask("go", (200, "go:11")), self.ask("go", (200, "go:12")), self.ask("peek", (200, "go:12"))], ["go", "other", "other"])
            self.assertEqual(self.sent[0][1]["json"]["act"], "peek")
        self.assertIsNone(self.ask("done", *[OSError("нет сети")] * 3))      # ролик уже вышел: молчание бота публикацию не портит

    def test_bot_is_silent(self):
        self.assertEqual(self.ask("go", (500, None), OSError("https://bot.example/gate"), (200, "go")), "go")
        with self.assertRaisesRegex(RuntimeError, "ничего не выложил") as cm:
            self.ask("go", *[OSError("https://bot.example/gate")] * 3)
        self.assertNotIn("bot.example", str(cm.exception))      # журнал публичный
        self.assertIsNone(self.ask("peek", OSError("https://bot.example/gate")))
        self.assertEqual(len(self.sent), 1)
        self.assertNotIn("bot.example", " ".join(self.logs))


class Stage(unittest.TestCase):
    """Карточка хранит обе версии ролика; скачивается та, которую выбрали."""
    def test_two_versions(self):
        import tempfile
        d = tempfile.mkdtemp()
        f = {n: os.path.join(d, n) for n in ("v.mp4", "n.mp4", "c.jpg")}
        for n, p in f.items():
            open(p, "wb").write(n.encode())
        store = {}
        vs = vp.voice_stage

        def up(repo, token, rel, name, data, ctype):
            store[name] = data
        with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "o/r", "GITHUB_TOKEN": "t"}), mock.patch.object(vs, "_ensure_release", lambda *a: {}), \
                mock.patch.object(vs, "_cleanup_old_assets", lambda *a: None), mock.patch.object(vs, "_upload_asset", up):
            vs.save_staged([7, 8], "town_e06", f["v.mp4"], f["c.jpg"], "Текст", "Ворота", nosub_path=f["n.mp4"], has_banner=False)
            vs.save_staged([9], "wi_1", f["v.mp4"], f["c.jpg"], "Текст", "Что если", nosub_path=os.path.join(d, "нет.mp4"), has_banner=True)
        self.assertEqual(store["town_e06.nosub.mp4"], b"n.mp4")
        m = json.loads(store["msg_8.json"])
        self.assertEqual((m["nosub_asset"], m["has_banner"], m["video_asset"]), ("town_e06.nosub.mp4", False, "town_e06.mp4"))
        self.assertNotIn("nosub_asset", json.loads(store["msg_9.json"]))

        class R:
            status_code, ok = 200, True

            def __init__(self, body):
                self.body = body

            def json(self):
                return self.body

            def raise_for_status(self):
                pass

            def iter_content(self, n):
                yield self.body

            def __enter__(self):
                return self

            def __exit__(self, *a):
                pass

        # к готовой карточке можно добавить версию без субтитров, не присылая её заново
        rel = {"assets": []}
        with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "o/r", "GITHUB_TOKEN": "t"}), mock.patch.object(vs, "_ensure_release", lambda *a: rel), \
                mock.patch.object(vs, "_upload_asset", up), mock.patch.object(vs, "assets", lambda: {n: n for n in store}), \
                mock.patch.object(vs, "read_json", lambda n: json.loads(store[n])):
            store["msg_11.json"] = json.dumps({"id": "town_e07", "caption": "x", "video_asset": "town_e07.mp4", "msg_ids": [11, 12]}).encode()
            store["msg_12.json"] = store["msg_11.json"]
            self.assertEqual(vs.update_staged("town_e07", nosub_path=f["n.mp4"], has_banner=False), 2)
            self.assertEqual(vs.update_staged("town_e99", has_banner=False), 0)
        for n in ("msg_11.json", "msg_12.json"):
            m = json.loads(store[n])
            self.assertEqual((m["nosub_asset"], m["has_banner"], m["caption"]), ("town_e07.nosub.mp4", False, "x"))
        self.assertIn("town_e07.nosub.mp4", store)

        def get(url, **k):
            return R(store[url]) if url in store else R({"id": 1, "assets": [{"name": n, "url": n} for n in store]})
        with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "o/r", "GITHUB_TOKEN": "t"}), mock.patch.object(vs.requests, "get", get):
            a, b = vs.fetch_staged(7, tempfile.mkdtemp()), vs.fetch_staged(7, tempfile.mkdtemp(), subs=False)
            self.assertEqual((open(a["video"], "rb").read(), open(b["video"], "rb").read()), (b"v.mp4", b"n.mp4"))
            self.assertIs(a["has_banner"], False)
            with self.assertRaisesRegex(RuntimeError, "без субтитров"):
                vs.fetch_staged(9, tempfile.mkdtemp(), subs=False)


class Zernio(unittest.TestCase):
    def kind(self, text="Текст", **k):
        sent = self.sent = []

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
            vp.describe.zernio_publish(__file__, __file__, text, item_id="town_e06", **k)
        self.content, self.settings = sent[-1]["content"], sent[-1]["tiktokSettings"]
        return sent[-1]["tiktokSettings"]["commercialContentType"]

    def test_cancel_stops_before_the_post(self):
        """Отмена срабатывает после загрузки файлов, но до самого поста."""
        def stop():
            raise vp.Cancelled
        with self.assertRaises(vp.Cancelled):
            self.kind(before_post=stop)
        self.assertEqual([sorted(x) for x in self.sent], [["contentType", "filename"]] * 2)      # видео и обложка загружены, поста нет

    def test_foreign_tag_never_leaves(self):
        self.kind("Раз #SHM_PROJECT два #shm_project #тест")
        self.assertEqual(self.content, "Раз #mogglox два #тест")

    def test_ai_mark(self):
        self.kind()
        self.assertIs(self.settings["video_made_with_ai"], True)
        self.kind(ai=False)
        self.assertIs(self.settings["video_made_with_ai"], False)

    def test_ban_refusal_is_rechecked(self):
        """TikTok отказал со словом banned: переспрашиваем и пишем по-русски, что делать. Другие отказы — как есть."""
        class R:
            ok, status_code, text = True, 200, ""

            def __init__(self, j):
                self.j = j

            def json(self):
                return self.j
        asked = []

        def run(msg, can):
            def post(url, **kw):
                return R({"uploadUrl": "u", "publicUrl": "p"} if "presign" in url else
                         {"post": {"_id": "1", "platforms": [{"platform": "tiktok", "status": "failed", "errorMessage": msg}]}})

            def get(url, **kw):
                asked.append(url)
                if can is None:
                    raise OSError("нет сети")
                return R({"creator": {"canPostMore": can}})
            with mock.patch.dict(os.environ, {"ZERNIO_API_KEY": "k"}), mock.patch.object(vp.describe.requests, "post", post), \
                    mock.patch.object(vp.describe.requests, "put", lambda *a, **kw: R({})), mock.patch.object(vp.describe.requests, "get", get), \
                    self.assertRaises(RuntimeError) as cm:
                vp.describe.zernio_publish(__file__, __file__, "т", item_id="svid_08")
            return str(cm.exception)
        ban = "This account has been banned from making posts on TikTok. Check the account in the TikTok app, then try again later or use another account."
        t = run(ban, True)
        self.assertRegex(t, r"@shm_project.*отвечает, что можно")
        self.assertTrue(asked[-1].endswith(vp.describe.accounts()["main"]["id"] + "/tiktok/creator-info"))
        self.assertLessEqual(len(t), 300)                 # voice_post показывает 300 знаков
        self.assertRegex(run(ban, False), "на повторную проверку тоже")
        self.assertRegex(run(ban, None), "Перепроверить не вышло")
        asked.clear()
        self.assertEqual(run("Video too long", True), "Zernio TikTok FAILED: Video too long")
        self.assertEqual(asked, [])

    def test_new_account_is_found_by_name(self):
        """id нового аккаунта в config пуст: ищем по нику во всех ключах Zernio; не подключён — понятная ошибка."""
        ta = vp.describe.zernio_target.__globals__
        with mock.patch.dict(os.environ, {"ZERNIO_API_KEY": "k1", "ZERNIO_API_KEY_2": "k2"}):
            self.assertEqual(vp.describe.zernio_target(acc="bit8"), ("k2", vp.describe.accounts()["bit8"]["id"]))
        with mock.patch.dict(os.environ, {"ZERNIO_API_KEY": "k1", "ZERNIO_API_KEY_2": ""}), self.assertRaisesRegex(RuntimeError, "ZERNIO_API_KEY_2"):
            vp.describe.zernio_target(acc="bit8")
        cfg = vp.describe.accounts()
        cfg["bit8"].update(id="", key="")
        p = mock.patch.dict(ta, {"accounts": lambda: cfg})
        p.start()
        self.addCleanup(p.stop)
        have = {"k1": [{"platform": "tiktok", "_id": "1", "username": "shm_project"}], "k2": [{"platform": "instagram", "_id": "2", "username": "8bitanim"}]}

        class R:
            ok = True

            def __init__(self, k):
                self.k = k

            def json(self):
                return {"accounts": have[self.k]}
        env = {"ZERNIO_API_KEY": "k1", "ZERNIO_API_KEY_2": "k2", "ZERNIO_API_KEY_3": "", "ZERNIO_ACCOUNT_ID": ""}
        with mock.patch.dict(os.environ, env), mock.patch.object(ta["requests"], "get", lambda u, headers, timeout: R(headers["Authorization"][7:])):
            self.assertEqual(vp.describe.zernio_target("town_e06"), ("k1", vp.describe.accounts()["town"]["id"]))
            with self.assertRaisesRegex(RuntimeError, "@8bitanim ещё не подключён"):
                vp.describe.zernio_target(acc="bit8")
            have["k2"].append({"platform": "tiktok", "_id": "3", "username": "8BitAnim"})
            self.assertEqual(vp.describe.zernio_target("tg_5", acc="bit8"), ("k2", "3"))

    def test_account_key(self):
        k = vp.describe.account_key
        self.assertEqual([k("town_e06"), k("bit8_01"), k("gd_1"), k("", "8 бит рыцарь.mp4"), k("", "8-битные истории"), k("", "8bit_story"), k("", "18 бит"), k("", "8 битв")],
                         ["town", "bit8", "main", "bit8", "bit8", "bit8", "main", "main"])

    def test_survival_account(self):
        """«Дожить до утра»: пока в config нет ника — серии идут в основной; появился — в свой, с хештегами рубрики."""
        d, ta = vp.describe, sys.modules["tt_accounts"]
        cfg = json.load(open(os.path.join(d.ROOT, "config", "tiktok-accounts.json"), encoding="utf-8"))
        self.assertEqual((cfg["surv"]["key"], cfg["surv"]["folder"], cfg["surv"]["clean"]), ("ZERNIO_API_KEY_2", "Дожить до утра", True))
        card = "Снаружи метель.\nСохрани.\n\n#дожитьдоутра #выживание #лайфхаки #shm_project"

        def with_name(name):
            cfg["surv"]["username"] = name
            return mock.patch.object(ta.json, "load", lambda f: json.loads(json.dumps(cfg)))
        with with_name(""):
            self.assertNotIn("surv", d.accounts())
            self.assertEqual([d.account_key("surv_08"), d.account_key("", "Дожить до утра clip.mp4")], ["main", "main"])
        with with_name("do_utra"):
            self.assertEqual([d.account_key("surv_08"), d.account_key("surv_t77"), d.account_key("", "Дожить до утра clip.mp4"), d.account_key("", "лайфхак с фольгой"), d.account_key("", "как выжить в отеле"), d.account_key("town_e06")],
                             ["surv", "surv", "surv", "surv", "main", "town"])
            self.assertEqual(ta.retag(card, "surv_08"), "Снаружи метель.\nСохрани.\n\n#дожитьдоутра #выживание #лайфхаки")
            self.assertEqual(vp.ensure_required_tags(ta.retag(card, "surv_08"), brand=False, item_id="surv_08"), "Снаружи метель.\nСохрани.\n\n#дожитьдоутра #выживание #лайфхаки")
            self.assertIn("#shm_project", ta.retag(card, acc="main"))
            self.assertNotIn("дожитьдоутра", ta.retag(card, acc="main"))
            # карточка, присланная до подключения: строка с аккаунтом меняется вместе с хештегом
            old = '🎬 <b>Машина в метель</b>\n👤 Аккаунт: <b>SHM_PROJECT</b> (<a href="https://www.tiktok.com/@shm_project">shm_project</a>)\n<code>Сохрани.\n\n#дожитьдоутра #shm_project</code>'
            self.assertEqual(ta.recard(old, "surv_08"), '🎬 <b>Машина в метель</b>\n👤 Аккаунт: <b>Дожить до утра</b> (<a href="https://www.tiktok.com/@do_utra">do_utra</a>)\n<code>Сохрани.\n\n#дожитьдоутра</code>')

    def test_new_video_tags(self):
        """Описание нового видео: 8BitAnim — свои хештеги, не больше пяти и без #WinDrop; основной — как раньше."""
        d = vp.describe
        ai = ({"description": "Текст", "hashtags": ["#истории", "#страшилки", "#рыцарь"], "cover_frame": 0}, "m")
        with mock.patch.object(d, "duration", lambda v: 9.), mock.patch.object(d, "transcribe", lambda v: ("", [])), mock.patch.dict(os.environ, {"HASHTAGS": "#SHM_PROJECT #WinDrop #Сериал"}), \
                mock.patch.object(d, "sample_frames", lambda *a: ([1.], [None])), mock.patch.object(d, "ask_llm", lambda *a: ai):
            self.assertEqual(d.analyze("v", "", "bit8")[0]["tiktok_text"], "Текст\n\n#8BitStories #8bit #pixelart #истории #страшилки")
            self.assertEqual(d.analyze("v")[0]["tiktok_text"], "Текст\n\n#shm_project #WinDrop #Сериал #истории #страшилки #рыцарь")

    def test_mark(self):
        self.assertEqual(self.kind(ad=False), "none")
        self.assertEqual(self.kind(), "brand_organic")


class Recaption(unittest.TestCase):
    def test_cards_in_chat(self):
        """Подписи готовых карточек меняются и в чате, и в черновике; вышедшие и чужие не трогаются."""
        vs = vp.voice_stage
        T = "🎬 Ворота\n🎙 старая подсказка\n<code>Текст\n\n#роблокс #shm_project #WinDrop</code>"
        rows = {"msg_1.json": dict(id="town_e06", caption="Текст\n\n#роблокс #shm_project #WinDrop", sent_caption=T, caption_msg_id=1, nosub_asset="n"),
                "msg_2.json": dict(id="town_e06", caption="Текст\n\n#роблокс #shm_project #WinDrop", sent_caption=T, caption_msg_id=1, nosub_asset="n"),
                "msg_3.json": dict(id="town_e05", caption="#shm_project", sent_caption="#shm_project", caption_msg_id=3, posted=True),
                "msg_4.json": dict(id="gd_1", caption="#shm_project", sent_caption="#shm_project", caption_msg_id=4)}
        calls, saved = [], {}
        with mock.patch.dict(os.environ, {"GITHUB_REPOSITORY": "o/r", "GITHUB_TOKEN": "t", "TG_CHAT_ID": "-1"}), \
                mock.patch.object(vs, "assets", lambda: {n: n for n in rows}), mock.patch.object(vs, "read_json", lambda n: dict(rows[n])), \
                mock.patch.object(vs, "_ensure_release", lambda *a: {}), \
                mock.patch.object(vs, "_upload_asset", lambda r, t, rel, n, b, c: saved.__setitem__(n, json.loads(b))), \
                mock.patch.object(vp.tg, "call", lambda m, **k: calls.append((m, k))):
            fix = lambda t, i: vp.describe.retag(t, i).replace(" #WinDrop", "")
            self.assertEqual(vs.recaption("town_", fix, dry=True), ["town_e06"])
            self.assertEqual((calls, saved), ([], {}))
            vs.recaption("town_", fix)
        self.assertEqual(sorted(saved), ["msg_1.json", "msg_2.json"])
        self.assertEqual(saved["msg_2.json"]["caption"], "Текст\n\n#роблокс #mogglox")
        self.assertEqual(saved["msg_1.json"]["nosub_asset"], "n")
        self.assertEqual([(m, k["message_id"]) for m, k in calls], [("editMessageCaption", 1)])
        self.assertIn("#роблокс #mogglox</code>", calls[0][1]["caption"])


if __name__ == "__main__":
    unittest.main()
