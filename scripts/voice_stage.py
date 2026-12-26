"""Временное хранилище черновиков серий (видео + обложка + подпись) в GitHub Release `voice-staging`.

Зачем: Bot API Телеграма не даёт боту повторно скачать видео >20 МБ из истории чата, а в альбоме
(видео + обложка) пользователь может ответить (Reply) как на само видео, так и на картинку обложки.
При отправке карточки в «Описание» мы сохраняем видео, обложку и JSON-индекс по всем message_id
сообщения в релиз `voice-staging` (файлы старше 14 дней чистятся автоматически).
"""
from datetime import datetime, timedelta, timezone
import json
import os
import re
import time
import requests

TAG = "voice-staging"
API = "https://api.github.com"


def _headers(token: str) -> dict:
    h = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    return h


def _get(url: str, **kw):
    """GET с повторами: GitHub иногда отвечает 5xx или рвёт связь."""
    for i in range(4):
        try:
            r = requests.get(url, **kw)
            if r.status_code < 500 and r.status_code != 429 or i == 3:
                return r
        except requests.RequestException:
            if i == 3:
                raise
        time.sleep(2 ** (i + 1))


def _ensure_release(repo: str, token: str) -> dict:
    hdr = _headers(token)
    r = _get(f"{API}/repos/{repo}/releases/tags/{TAG}", headers=hdr, timeout=30)
    if r.status_code == 200:
        return r.json()
    if r.status_code != 404:                  # GitHub не ответил — это не повод заводить релиз заново
        r.raise_for_status()
    cr = requests.post(
        f"{API}/repos/{repo}/releases",
        headers=hdr,
        timeout=30,
        json={
            "tag_name": TAG,
            "name": "Черновики ожидания озвучки обложки (авто)",
            "body": "Временные файлы серий, ожидающих голосовую озвучку обложки в Telegram.",
            "draft": False,
            "prerelease": True,
        },
    )
    cr.raise_for_status()
    return cr.json()


def _cleanup_old_assets(repo: str, token: str, assets: list, days: int = 60):  # серий в запасе бывает на месяц вперёд
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    hdr = _headers(token)
    for a in assets:
        created = a.get("created_at")
        if not created:
            continue
        try:
            dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            if dt < cutoff:
                requests.delete(f"{API}/repos/{repo}/releases/assets/{a['id']}", headers=hdr, timeout=20)
        except Exception:  # noqa: BLE001
            pass


def _upload_asset(repo: str, token: str, release: dict, name: str, data: bytes, content_type: str):
    hdr = _headers(token)
    for a in list(release.get("assets") or []):
        if a.get("name") == name:
            requests.delete(f"{API}/repos/{repo}/releases/assets/{a['id']}", headers=hdr, timeout=20)
    upload_base = release["upload_url"].split("{")[0]
    up_hdr = {**hdr, "Content-Type": content_type}
    for i in range(4):                        # старая запись уже удалена: не догрузить новую нельзя
        try:
            r = requests.post(f"{upload_base}?name={name}", headers=up_hdr, data=data, timeout=300)
            if r.ok or r.status_code == 422 and i:      # 422 на повторе: прошлая попытка всё-таки загрузилась
                return
        except requests.RequestException:
            if i == 3:
                raise
        time.sleep(2 ** (i + 1))
    r.raise_for_status()


def save_staged(msg_ids: list[int], item_id: str, video_path: str, cover_path: str, caption: str,
                title: str = "", caption_msg_id: int | None = None, sent_caption: str = "", drive_ids: list | None = None,
                nosub_path: str = "", has_banner: bool | None = None, account: str = ""):
    """nosub_path — тот же ролик без субтитров (переключатель в панели публикации); has_banner — вшит ли баннер WinDrop,
    None — посмотреть в самом ролике; account — ключ аккаунта из config/tiktok-accounts.json, если по id его не понять."""
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    if not repo or not token or not msg_ids:
        return
    if not os.path.exists(video_path) or not os.path.exists(cover_path):
        return
    safe = re.sub(r"[^a-zA-Z0-9_.-]+", "_", item_id or f"tg_{msg_ids[0]}")
    rel = _ensure_release(repo, token)
    _cleanup_old_assets(repo, token, rel.get("assets") or [])

    v_name = f"{safe}.mp4"
    c_name = f"{safe}.cover.jpg"
    with open(video_path, "rb") as fv:
        _upload_asset(repo, token, rel, v_name, fv.read(), "video/mp4")
    with open(cover_path, "rb") as fc:
        _upload_asset(repo, token, rel, c_name, fc.read(), "image/jpeg")
    n_name = f"{safe}.nosub.mp4" if nosub_path and os.path.exists(nosub_path) else ""
    if n_name:
        with open(nosub_path, "rb") as fn:
            _upload_asset(repo, token, rel, n_name, fn.read(), "video/mp4")
    if has_banner is None:
        try:
            import banner
            has_banner = bool(banner.check(video_path)["banner"])
        except Exception as e:  # noqa: BLE001 — без этого карточка всё равно нужна: проверка повторится при публикации
            print(f"баннер в ролике не проверил: {e}")

    meta_bytes = json.dumps(
        {
            "id": item_id,
            "video_asset": v_name,
            "cover_asset": c_name,
            "caption": caption,
            "title": title,
            "msg_ids": [int(x) for x in msg_ids if x],
            "caption_msg_id": int(caption_msg_id or msg_ids[0]),
            "sent_caption": sent_caption,
            **({"nosub_asset": n_name} if n_name else {}),
            **({"has_banner": has_banner} if has_banner is not None else {}),
            **({"account": account} if account else {}),
            **({"drive_ids": drive_ids} if drive_ids else {}),  # видео лежит на Диске не под нашим именем — для 👎
            "saved_at": datetime.now(timezone.utc).isoformat(),
        },
        ensure_ascii=False,
    ).encode("utf-8")

    # Перечитываем список ассетов на случай повторной перезаписи тех же msg_id
    rel = _ensure_release(repo, token)
    for mid in {int(x) for x in msg_ids if x}:
        _upload_asset(repo, token, rel, f"msg_{mid}.json", meta_bytes, "application/json")


def recaption(prefix: str, fix, dry: bool = False) -> list[str]:
    """Переписывает подписи ещё не вышедших карточек с id на prefix: и в чате, и в черновике. fix(текст, id) → новый текст.
    Возвращает id изменённых. Сами видео и обложки не трогает."""
    import tg
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    cards: dict[str, list] = {}
    for name, a in assets().items():
        if re.fullmatch(r"msg_\d+\.json", name):
            m = read_json(a)
            if str(m.get("id") or "").startswith(prefix) and not m.get("posted"):
                cards.setdefault(m["id"], []).append((name, m))
    done = []
    for item_id, rows in sorted(cards.items()):
        m = rows[0][1]
        cap, sent = fix(m.get("caption") or "", item_id), fix(m.get("sent_caption") or "", item_id)
        if cap == m.get("caption") and sent == m.get("sent_caption"):
            continue
        done.append(item_id)
        if dry:
            continue
        if sent and m.get("caption_msg_id"):
            tg.call("editMessageCaption", chat_id=os.environ["TG_CHAT_ID"].strip(), message_id=m["caption_msg_id"], caption=sent, parse_mode="HTML")
        rel = _ensure_release(repo, token)
        for name, row in rows:
            _upload_asset(repo, token, rel, name, json.dumps({**row, "caption": cap, "sent_caption": sent}, ensure_ascii=False).encode("utf-8"), "application/json")
    return done


def update_staged(item_id: str, nosub_path: str = "", has_banner: bool | None = None) -> int:
    """Дописывает готовую карточку: версия без субтитров, вшит ли баннер. В чат ничего не шлёт. Возвращает число записей."""
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    for attempt in range(5):
        found = {}
        try:
            for name, a in assets().items():
                if re.fullmatch(r"msg_\d+\.json", name):
                    m = read_json(a)
                    if m.get("id") == item_id and not m.get("posted"):
                        found[name] = m
            break
        except requests.HTTPError as e:      # соседний запуск как раз заменяет чью-то запись: её старый номер уже удалён
            if attempt == 4 or getattr(e.response, "status_code", 0) != 404:
                raise
            time.sleep(2 + 2 * attempt)
    if not found:
        return 0
    add = {} if has_banner is None else {"has_banner": has_banner}
    if nosub_path:
        add["nosub_asset"] = f"{re.sub(r'[^a-zA-Z0-9_.-]+', '_', item_id)}.nosub.mp4"
        with open(nosub_path, "rb") as fh:
            _upload_asset(repo, token, _ensure_release(repo, token), add["nosub_asset"], fh.read(), "video/mp4")
    rel = _ensure_release(repo, token)
    for name, m in found.items():
        _upload_asset(repo, token, rel, name, json.dumps({**m, **add}, ensure_ascii=False).encode("utf-8"), "application/json")
    return len(found)


def fetch_staged(reply_to_id: int, work_dir: str, subs: bool = True) -> dict | None:
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    if not repo or not reply_to_id:
        return None
    hdr = _headers(token)
    files = assets()

    # Пробуем точный message_id, а также соседние (-1 / +1) на случай ответа на второй элемент альбома
    meta_asset = None
    for cand in (int(reply_to_id), int(reply_to_id) - 1, int(reply_to_id) + 1):
        if f"msg_{cand}.json" in files:
            meta_asset = files[f"msg_{cand}.json"]
            break
    if not meta_asset:
        return None

    def _dl(asset: dict, dest: str) -> str:
        dl_hdr = {**hdr, "Accept": "application/octet-stream"}
        for i in range(4):
            try:
                with requests.get(asset["url"], headers=dl_hdr, stream=True, timeout=300, allow_redirects=True) as resp:
                    resp.raise_for_status()
                    with open(dest, "wb") as out:
                        for chunk in resp.iter_content(1 << 20):
                            out.write(chunk)
                if not asset.get("size") or os.path.getsize(dest) == asset["size"]:
                    return dest
                err = RuntimeError(f"{asset.get('name')} скачался не целиком")
            except requests.RequestException as e:
                err = e
            time.sleep(2 ** (i + 1))
        raise err

    meta_file = _dl(meta_asset, os.path.join(work_dir, "meta.json"))
    meta = json.load(open(meta_file, encoding="utf-8"))
    if meta.get("posted"):
        return {
            "id": meta.get("id") or "",
            "posted": True,
            "post_url": meta.get("post_url") or "",
            "title": meta.get("title") or "",
            "caption_msg_id": meta.get("caption_msg_id"),
            "raw_meta": meta,
        }
    if not subs and meta.get("nosub_asset") not in files:
        raise RuntimeError("у этой серии нет версии без субтитров")
    v_asset = files.get(meta.get("video_asset" if subs else "nosub_asset") or "")
    c_asset = files.get(meta.get("cover_asset") or "")
    if not v_asset:
        return None

    video_local = _dl(v_asset, os.path.join(work_dir, "staged.mp4"))
    cover_local = _dl(c_asset, os.path.join(work_dir, "staged.cover.jpg")) if c_asset else None
    return {
        "id": meta.get("id") or "",
        "posted": False,
        "video": video_local,
        "cover": cover_local,
        "caption": meta.get("caption") or "",
        "title": meta.get("title") or "",
        "caption_msg_id": meta.get("caption_msg_id"),
        "sent_caption": meta.get("sent_caption") or "",
        "has_banner": meta.get("has_banner"),
        "account": meta.get("account") or "",
        "raw_meta": meta,
    }


def mark_staged_posted(raw_meta: dict | None, post_url: str | None = None):
    if not raw_meta:
        return
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    msg_ids = raw_meta.get("msg_ids") or []
    if not repo or not token or not msg_ids:
        return
    updated = {**raw_meta, "posted": True, "post_url": post_url or "", "posted_at": datetime.now(timezone.utc).isoformat()}
    data = json.dumps(updated, ensure_ascii=False).encode("utf-8")
    rel = _ensure_release(repo, token)
    for mid in {int(x) for x in msg_ids if x}:
        _upload_asset(repo, token, rel, f"msg_{mid}.json", data, "application/json")


def save_json(name: str, data: dict):
    """Небольшой JSON рядом с черновиками (например, ожидание ответа «с баннером / без»)."""
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    rel = _ensure_release(repo, token)
    _upload_asset(repo, token, rel, name, json.dumps(data, ensure_ascii=False).encode(), "application/json")


def load_json(name: str) -> dict | None:
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    hdr = _headers(token)
    r = _get(f"{API}/repos/{repo}/releases/tags/{TAG}", headers=hdr, timeout=30)
    if r.status_code != 200:
        return None
    a = next((x for x in r.json().get("assets") or [] if x.get("name") == name), None)
    if not a:
        return None
    d = requests.get(a["url"], headers={**hdr, "Accept": "application/octet-stream"}, timeout=60, allow_redirects=True)
    d.raise_for_status()
    return d.json()


def assets() -> dict:
    """Все файлы черновиков: имя → запись GitHub."""
    repo = (os.environ.get("GITHUB_REPOSITORY") or "").strip()
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    hdr = _headers(token)
    r = _get(f"{API}/repos/{repo}/releases/tags/{TAG}", headers=hdr, timeout=30)
    if r.status_code == 404:
        return {}
    r.raise_for_status()
    rel = r.json()
    lst = rel.get("assets") or []
    if len(lst) >= 100:                       # длинный список дочитываем постранично
        lst = []
        for page in range(1, 11):
            q = _get(f"{API}/repos/{repo}/releases/{rel['id']}/assets", headers=hdr, timeout=30,
                     params={"per_page": 100, "page": page})
            q.raise_for_status()
            lst += q.json()
            if len(q.json()) < 100:
                break
    return {a["name"]: a for a in lst if a.get("name")}


def read_json(asset: dict) -> dict:
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    r = _get(asset["url"], headers={**_headers(token), "Accept": "application/octet-stream"}, timeout=60)
    r.raise_for_status()
    return r.json()


def delete_asset(asset: dict):
    token = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_PAT") or "").strip()
    r = requests.delete(asset["url"], headers=_headers(token), timeout=30)
    if r.status_code not in (204, 404):
        r.raise_for_status()
