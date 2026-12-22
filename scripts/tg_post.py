"""Оформленное сообщение (таблицы, заголовки) в группу «SHM Ферма».

Отправляет Rich Message (Bot API 10.1+, sendRichMessage) с HTML-разметкой: <h2>, <table bordered striped>,
<blockquote> и т.д. Если Телеграм не примет Rich Message — запасной вариант: обычное HTML-сообщение,
таблицы превращаются в выровненный моноширинный текст.

Вход (переменные окружения):
  HTML_B64   — содержимое в base64 (UTF-8)
  TOPIC      — general | stats | desc (тема группы), по умолчанию general
  TG_BOT_TOKEN, TG_CHAT_ID, TG_TOPIC_STATS, TG_TOPIC_DESC
"""
import base64
import html as htmllib
import os
import re
from html.parser import HTMLParser

import tg


class _Flat(HTMLParser):
    """Rich-HTML → классический HTML Телеграма: таблицы в <pre>, заголовки в <b>."""

    def __init__(self):
        super().__init__()
        self.out, self.table, self.row, self.cell, self.in_cell = [], None, None, [], False

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.in_cell, self.cell = True, []
        elif tag in ("h1", "h2", "h3", "h4"):
            self.out.append("\n<b>")
        elif tag == "blockquote":
            self.out.append("\n<blockquote>")
        elif tag == "br":
            self.out.append("\n")
        elif tag in ("b", "strong") and not self.in_cell:
            self.out.append("<b>")

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.row is not None:
            self.row.append("".join(self.cell).strip())
            self.in_cell = False
        elif tag == "tr" and self.table is not None and self.row is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            widths = [max(len(r[i]) for r in self.table if i < len(r)) for i in range(max(map(len, self.table)))]
            lines = ["  ".join(c.ljust(widths[i]) if i == 0 else c.rjust(widths[i]) for i, c in enumerate(r))
                     for r in self.table]
            self.out.append("\n<pre>" + htmllib.escape("\n".join(lines)) + "</pre>\n")
            self.table = None
        elif tag in ("h1", "h2", "h3", "h4"):
            self.out.append("</b>\n")
        elif tag == "blockquote":
            self.out.append("</blockquote>\n")
        elif tag in ("p", "caption", "summary", "footer"):
            self.out.append("\n")
        elif tag in ("b", "strong") and not self.in_cell:
            self.out.append("</b>")

    def handle_data(self, data):
        if self.in_cell:
            self.cell.append(data)
        elif self.table is None:
            self.out.append(htmllib.escape(data))

    def text(self):
        return re.sub(r"\n{3,}", "\n\n", "".join(self.out)).strip()


def send_rich(chat, thread, content: str, reply_to=None) -> dict:
    """Rich Message с таблицами; если Телеграм его не примет — обычный HTML, таблицы моноширинным текстом."""
    try:
        m = tg.call("sendRichMessage", chat_id=chat, message_thread_id=thread,
                    rich_message={"html": content, "skip_entity_detection": True},
                    reply_parameters={"message_id": int(reply_to), "allow_sending_without_reply": True} if reply_to else None)
        print(f"Rich Message отправлено, message_id={m.get('message_id')}")
    except RuntimeError as e:
        print(f"Rich Message не принято ({e}) — отправляю обычным HTML")
        p = _Flat()
        p.feed(content)
        m = tg.send_text(chat, thread, p.text()[:4000], reply_to=reply_to)
        print(f"HTML-сообщение отправлено, message_id={m.get('message_id')}")
    return m


def main():
    content = base64.b64decode(os.environ["HTML_B64"]).decode("utf-8")
    chat = int(os.environ["TG_CHAT_ID"])
    topic = (os.environ.get("TOPIC") or "general").strip()
    thread = {"general": None, "stats": os.environ.get("TG_TOPIC_STATS"),
              "desc": os.environ.get("TG_TOPIC_DESC")}.get(topic)
    thread = int(thread) if thread else None
    send_rich(chat, thread, content)


if __name__ == "__main__":
    main()
