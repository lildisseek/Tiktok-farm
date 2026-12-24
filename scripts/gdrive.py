"""Загрузка готовых видео в папку «TikTok» на Google Диске с раскладкой по подпапкам.

Куда что идёт (подпапки внутри «TikTok»):
  «Что если…» (id wi_*, ферма)         → Что если/<ГГГГ-ММ>/
  «Свидетель» (svid_ в id, «свидетель») → Вася/Свидетель/
  «Вася» (в имени vasya / вася)        → Вася/
  «Туман» (tuman / туман / fog)         → Туман/
  «911» (911 / n911 в имени или id)      → 911/
  «В этом городе» (town_ в id, «овации») → В этом городе/
  8-бит истории (bit8_, «8 бит», «8bit») → 8BitStories/
  «Дожить до утра» (surv_ в id)          → Дожить до утра/
  всё остальное (баннеры, промо и т.п.) → Креативы/

Загрузка идёт через веб-приложение Apps Script (scripts/gdrive_appscript.gs) в аккаунте владельца Диска:
оно создаёт папку и сессию возобновляемой загрузки, сам файл кладётся PUT-запросом напрямую в Google Drive.
Адрес веб-приложения — секрет GDRIVE_WEBAPP_URL.

Использование:
  python3 gdrive.py --farm out                       # серии фермы из out/*.tg.json (ссылка пишется в meta["drive"])
  python3 gdrive.py ВИДЕО [--category Вася] [--name ...] [--description-file текст.txt]
  python3 gdrive.py --ping                           # проверить, что веб-приложение отвечает (ничего не грузит)

Готовые видео называются «ГГГГ-ММ-ДД <id> <название>.mp4». По этому началу имени gdrive_sync.py
понимает, что файл — наш результат, и не берёт его повторно в разбор (иначе была бы петля Диск → Телеграм).
"""
import argparse
import datetime as dt
import glob
import json
import mimetypes
import os
import re
import sys

import requests

CATEGORIES = ("Что если", "Вася", "Туман", "911", "В этом городе", "8BitStories", "Дожить до утра", "Креативы")
# Наш готовый файл: «ГГГГ-ММ-ДД <id> …», где id — латиница с подчёркиванием (wi_009, gd_1Cf…, n911_01, tg_…).
# Одной даты в начале мало: человек тоже может назвать исходник «2026-12-19 Свидетель — 3 серия.mp4».
OUTPUT_RE = re.compile(r"^\d{4}-\d{2}-\d{2} [a-z]+\d*_[\w-]+ ")
OUTPUT_FOLDERS = ("Креативы", "911", "В этом городе", "Дожить до утра")  # сюда кладём только готовое — не разбираем
SEEN_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "gdrive_seen.json")


def log(*a):
    print("[gdrive]", *a, file=sys.stderr, flush=True)


def enabled() -> bool:
    return bool((os.environ.get("GDRIVE_WEBAPP_URL") or "").strip())


def route(name: str, item_id: str = "", when: dt.date | None = None) -> str:
    """Подпапка по имени файла / id серии."""
    s = f"{item_id} {name}".lower()
    month = (when or dt.date.today()).strftime("%Y-%m")
    if re.search(r"(^|[^\d])911([^\d]|$)", s) or re.search(r"\bn911_\d+", s):
        return "911"
    if re.search(r"\bwi_\d+", s) or "что если" in s or "whatif" in s:
        return f"Что если/{month}"
    if re.search(r"\bsvid_\d+", s) or "свидетел" in s:
        return "Вася/Свидетель"
    if "vasya" in s or "вася" in s:
        return "Вася"
    if "tuman" in s or "туман" in s or re.search(r"(^|[^a-z])fog([^a-z]|$)", s):
        return "Туман"
    if re.search(r"\btown_", s) or "в этом городе" in s or "овации" in s or "ovations" in s:
        return "В этом городе"
    if re.search(r"\bbit8_", s) or re.search(r"(?<!\d)8[\s_-]*(бит(?!в)|bit)", s):
        return "8BitStories"
    if re.search(r"\bsurv_\d+", s) or "дожить до утра" in s:
        return "Дожить до утра"
    return "Креативы"


def is_output(name: str) -> bool:
    """Наш готовый файл (ферма / озвучка), а не исходник, который положили на Диск руками."""
    base = os.path.basename(name or "")
    return bool(OUTPUT_RE.match(base)) or "(озвучено)" in base


def is_output_folder(folder: str) -> bool:
    return (folder or "").split("/")[0] in OUTPUT_FOLDERS


def output_name(item_id: str, title: str, suffix: str = "") -> str:
    return clean_name(f"{dt.date.today():%Y-%m-%d} {item_id or 'x_out'} {title or ''}{suffix}") + ".mp4"


def folder_for(name: str, item_id: str = "") -> str:
    """Куда класть результат. Серия, взятая с Диска (gd_*), возвращается в ту же подпапку, откуда пришла."""
    if (item_id or "").startswith("gd_") and os.path.exists(SEEN_FILE):
        try:
            seen = json.load(open(SEEN_FILE, encoding="utf-8"))
            for fid, v in seen.items():
                if fid.startswith(item_id[3:]):
                    return v.get("folder") or route(f"{v.get('series', '')} {v.get('name', '')} {name}", item_id)
        except Exception as e:  # noqa: BLE001
            log(f"gdrive_seen.json: {e}")
    return route(name, item_id)


def ping() -> dict:
    r = requests.get(os.environ["GDRIVE_WEBAPP_URL"].strip(), timeout=60)
    try:
        return r.json()
    except ValueError:
        return {"ok": False, "error": f"не JSON ({r.status_code}), похоже доступ к веб-приложению не «Все»"}


def clean_name(s: str, limit: int = 90) -> str:
    s = re.sub(r'[\\/:*?"<>|#%&{}$!@`=+]', " ", s)
    s = re.sub(r"\s+", " ", s).strip(" .")
    return s[:limit].rstrip(" .")


def upload(path: str, folder: str, name: str | None = None, description: str = "") -> dict:
    """Кладёт файл в TikTok/<folder>/<name>. Повторная загрузка того же имени не дублирует файл."""
    url = os.environ["GDRIVE_WEBAPP_URL"].strip()
    name = name or os.path.basename(path)
    mime = mimetypes.guess_type(name)[0] or "video/mp4"
    size = os.path.getsize(path)
    r = requests.post(url, json={"path": folder, "name": name, "mime": mime, "size": size,
                                 "description": description}, timeout=90)
    try:
        j = r.json()
    except ValueError:
        raise RuntimeError(f"веб-приложение ответило не JSON ({r.status_code}): {r.text[:200]}")
    if not j.get("ok"):
        raise RuntimeError(f"Диск отказал: {j.get('error')}")
    if j.get("exists"):
        log(f"уже есть: {folder}/{name}")
        return {"url": j["url"], "folder": j.get("folder"), "exists": True}
    with open(path, "rb") as fh:
        u = requests.put(j["uploadUrl"], data=fh, headers={"Content-Type": mime, "Content-Length": str(size)},
                         timeout=1800)
    if u.status_code not in (200, 201):
        raise RuntimeError(f"загрузка не прошла ({u.status_code}): {u.text[:200]}")
    res = u.json()
    link = res.get("webViewLink") or f"https://drive.google.com/file/d/{res.get('id')}/view"
    log(f"загружено {size / 1e6:.1f} МБ → {folder}/{name}")
    return {"url": link, "folder": j.get("folder"), "id": res.get("id")}


def list_videos() -> list[dict]:
    """Все видео папки «TikTok» с подпапками: id, name, folder."""
    r = requests.get(os.environ["GDRIVE_WEBAPP_URL"].strip(), params={"action": "list"}, timeout=120)
    try:
        j = r.json()
    except ValueError:
        raise RuntimeError(f"веб-приложение ответило не JSON ({r.status_code})") from None
    if not j.get("ok") or not isinstance(j.get("files"), list):
        raise RuntimeError(f"Диск не отдал список файлов: {j.get('error') or 'старая версия скрипта'}")
    return j["files"]


def words(s: str) -> str:
    """Имя для сравнения: строчные слова и числа через один пробел."""
    return " " + " ".join(re.findall(r"[a-zа-я0-9]+", (s or "").lower().replace("ё", "е"))) + " "


def by_title(item_id: str, title: str, files: list[dict]) -> list[dict]:
    """Видео серии, которое положили на Диск не мы и без нашего id в имени («В этом городе — 02. Слабо повторить.mp4»).
    Должны совпасть подпапка, название целиком и номер серии. Файлы с чужим id в имени не берём."""
    m = re.fullmatch(r"(.+?)\s*[—–-]\s*серия\s+(\d+)", (title or "").strip(), re.I)
    key, num = words(m[1] if m else title), int(m[2]) if m else None
    if len(key) < 6:
        return []
    folder, hit = route("", item_id), []
    for f in files:
        name = words(f.get("name"))
        if f.get("folder") != folder or is_output(f.get("name")) or key not in name:
            continue
        if num is not None and num not in {int(x) for x in name.split() if x.isdigit()}:
            continue
        hit.append(f)
    return hit


class OldScript(RuntimeError):
    """На Диске развёрнута старая версия Apps Script — удаления в ней ещё нет."""


def trash(item_id: str, file_id: str = "", dry: bool = False) -> list[dict]:
    """Файлы серии на Диске → в корзину (30 дней можно вернуть). Возвращает найденные файлы."""
    r = requests.post(os.environ["GDRIVE_WEBAPP_URL"].strip(),
                      json={"action": "trash", "id": item_id, "fileId": file_id, "dry": dry}, timeout=180)
    try:
        j = r.json()
    except ValueError:
        raise RuntimeError(f"веб-приложение ответило не JSON ({r.status_code})") from None
    if j.get("ok") and isinstance(j.get("files"), list):
        return j["files"]
    if "name и mime" in str(j.get("error")):  # старый скрипт принял запрос за загрузку без имени файла
        raise OldScript("скрипт Диска ещё старый — обнови код Apps Script (scripts/gdrive_appscript.gs)")
    raise RuntimeError(f"Диск отказал: {j.get('error')}")


def run_farm(outdir: str):
    if not enabled():
        log("GDRIVE_WEBAPP_URL не задан — пропускаю Google Диск")
        return
    for meta_path in sorted(glob.glob(os.path.join(outdir, "*.tg.json"))):
        meta = json.load(open(meta_path, encoding="utf-8"))
        video = os.path.join(outdir, f"{meta['id']}.mp4")
        if not os.path.exists(video):
            continue
        name = output_name(meta["id"], meta.get("title") or "")
        try:
            res = upload(video, route(name, meta["id"]), name, meta.get("caption") or "")
            meta["drive"] = res["url"]
            json.dump(meta, open(meta_path, "w", encoding="utf-8"), ensure_ascii=False)
        except Exception as e:  # noqa: BLE001 — Диск не должен ронять ферму
            log(f"{meta['id']}: не загрузилось на Диск: {e}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", nargs="?")
    ap.add_argument("--farm")
    ap.add_argument("--category", choices=CATEGORIES)
    ap.add_argument("--folder", help="точный путь внутри TikTok/, вместо --category")
    ap.add_argument("--name")
    ap.add_argument("--description-file")
    ap.add_argument("--ping", action="store_true")
    a = ap.parse_args()
    if a.ping:
        if not enabled():
            sys.exit("GDRIVE_WEBAPP_URL не задан")
        res = ping()
        print(json.dumps(res, ensure_ascii=False))
        sys.exit(0 if res.get("ok") else 1)
    if a.farm:
        return run_farm(a.farm)
    if not a.video:
        ap.error("укажи видео или --farm")
    name = a.name or os.path.basename(a.video)
    folder = a.folder or (route(name) if not a.category else
                          (route("wi_0 " + name) if a.category == "Что если" else a.category))
    desc = open(a.description_file, encoding="utf-8").read() if a.description_file else ""
    print(json.dumps(upload(a.video, folder, name, desc), ensure_ascii=False))


if __name__ == "__main__":
    main()
