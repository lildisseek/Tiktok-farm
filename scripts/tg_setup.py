#!/usr/bin/env python3
"""Привязка группы: /setup создаёт темы «Статистика» и «Описание»,
/here статистика | /here описание делает текущую тему нужной.
Номера группы и тем сохраняются в переменные репозитория (TG_CHAT_ID, TG_TOPIC_STATS, TG_TOPIC_DESC)
через GH_PAT (нужно право Variables: Read and write)."""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tg  # noqa: E402

p = json.loads(os.environ["PAYLOAD"])
chat, thread, msg = p["chat_id"], p.get("thread_id"), p.get("message_id")
text = (p.get("text") or "").lower()
bound = (os.environ.get("TG_CHAT_ID") or "").strip()
repo = os.environ["GITHUB_REPOSITORY"]


def say(t):
    tg.send_text(chat, thread, t, reply_to=msg)


def set_var(name, value):
    env = {**os.environ, "GH_TOKEN": (os.environ.get("GH_PAT") or "").strip()}
    r = subprocess.run(["gh", "variable", "set", name, "--body", str(value), "--repo", repo],
                       env=env, capture_output=True, text=True)
    if r.returncode != 0:
        say("❌ Не смог сохранить настройки в GitHub. У токена <b>GH_PAT</b> нужно право "
            "<b>Variables: Read and write</b> (Settings → Developer settings → Fine-grained tokens → farm → Edit).")
        raise SystemExit(f"gh variable set {name}: {r.stderr.strip()[:200]}")


if bound and bound != str(chat):
    say("Я уже привязан к другой группе.")
    sys.exit(0)
if not p.get("is_forum"):
    say("Включи в группе <b>Темы</b>: настройки группы → Темы. Потом снова /setup.")
    sys.exit(0)

me = tg.call("getMe")
member = tg.call("getChatMember", chat_id=chat, user_id=me["id"])
if member.get("status") != "administrator" or not member.get("can_manage_topics", False):
    say("Сделай меня <b>администратором</b> группы с правом <b>«Управление темами»</b>, потом снова /setup.")
    sys.exit(0)

topics = {"TG_TOPIC_STATS": os.environ.get("TG_TOPIC_STATS") or "",
          "TG_TOPIC_DESC": os.environ.get("TG_TOPIC_DESC") or ""}
if bound != str(chat):  # новая группа — старые номера тем не годятся
    topics = {k: "" for k in topics}

if text.startswith("/here"):
    if not thread:
        say("Напиши /here внутри нужной темы.")
        sys.exit(0)
    key = "TG_TOPIC_STATS" if "стат" in text else "TG_TOPIC_DESC" if "опис" in text else None
    if not key:
        say("Укажи какая: <code>/here статистика</code> или <code>/here описание</code>")
        sys.exit(0)
    topics[key] = str(thread)
else:
    names = {"TG_TOPIC_STATS": ("📊 Статистика", 7322096), "TG_TOPIC_DESC": ("📝 Описание", 16766590)}
    for key, (name, color) in names.items():
        if not topics[key]:
            t = tg.call("createForumTopic", chat_id=chat, name=name, icon_color=color)
            topics[key] = str(t["message_thread_id"])

set_var("TG_CHAT_ID", chat)
for k, v in topics.items():
    if v:
        set_var(k, v)

lines = ["✅ Группа привязана."]
if topics["TG_TOPIC_STATS"]:
    lines.append(f'📊 Статистика: <a href="{tg.msg_link(chat, topics["TG_TOPIC_STATS"], topics["TG_TOPIC_STATS"])}">тема</a> — каждый день в 21:07 МСК и по /stats')
if topics["TG_TOPIC_DESC"]:
    lines.append(f'📝 Описание: <a href="{tg.msg_link(chat, topics["TG_TOPIC_DESC"], topics["TG_TOPIC_DESC"])}">тема</a> — кидай видео в любую тему, ответ придёт туда')
say("\n".join(lines))
if topics["TG_TOPIC_STATS"]:
    tg.send_text(chat, topics["TG_TOPIC_STATS"], "Здесь будет статистика аккаунтов TikTok.")
if topics["TG_TOPIC_DESC"]:
    tg.send_text(chat, topics["TG_TOPIC_DESC"], "Сюда приходят описания, хештеги и обложки. Кидай видео — разберу.")
