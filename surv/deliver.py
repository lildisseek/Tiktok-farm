"""«Дожить до утра» → Диск (ветка drop/…) и карточки в «Описание» (ветка card/…). Ничего не публикует.
python3 deliver.py show | drop 1 2 … | card 1 2 …"""
import datetime as dt, json, os, shutil, subprocess, sys
R, O, D = "/home/claude/tiktok-farm", "/home/claude/surv/out", dt.date.today().isoformat()
TAG = "#дожитьдоутра #выживание #лайфхаки #shm_project"
S = {
    1: ("Дом на дереве", "На земле холодно, и ночью по ней ходят. Поэтому строим наверху.", "На какой высоте ты бы уснул?"),
    2: ("Землянка", "Снаружи трещит мороз, а в двух метрах под снегом зимы нет.", "Сколько бы ты прожил в такой?"),
    3: ("Снежный дом", "Минус сорок, палатку унесло ветром. Греться будем снегом.", "Уснул бы внутри?"),
    4: ("Плот с домиком", "Заблудился? Река почти всегда ведёт к людям. Можно идти, а можно плыть лёжа.", "Кого взял бы с собой?"),
    5: ("Хижина на острове", "Ляжешь на пляже, проснёшься в море. Поэтому живём на втором этаже, а крабы на первом.", "Что взял бы на остров?"),
    6: ("Укрытие в пустыне", "Песок шестьдесят градусов. В пустыне выживает тот, кто днём спит.", "Кто из друзей выжил бы?"),
    7: ("Шалаш за час", "До темноты час. Ни палатки, ни спальника, ни спичек. Согреешься листьями.", "Залез бы в такой?"),
    8: ("Машина в метель", "Машина застряла в метель, связи нет. Запомни одно: не выходи.", "Сохрани, пока зима. Что лежит у тебя в багажнике?"),
    9: ("Пещера в грозу", "Гроза в горах, рядом пещера. Сначала спроси, кто дома. И ложись глубже: у входа и под мелким навесом молния достаёт.", "Зашёл бы первым?"),
    10: ("Дом на Луне", "На Луне есть ямы, где всегда плюс семнадцать. Строим дом там.", "Переехал бы?"),
}


def cap(n):
    return f"{S[n][1]}\n{S[n][2]}\n\n{TAG}"


def sh(*a, c=R):
    return subprocess.run(a, cwd=c, capture_output=True, text=True)


def branch(b, fill, msg):
    w = "/tmp/dl_" + b.replace("/", "_")
    sh("git", "worktree", "remove", "--force", w), sh("git", "branch", "-D", b), sh("git", "fetch", "-q", "origin", "main")
    r = sh("git", "worktree", "add", "-q", "-b", b, w, "origin/main")
    assert r.returncode == 0, r.stderr
    fill(w)
    sh("git", "add", "-f", b.split("/")[0], c=w)
    r = sh("git", "commit", "-qm", msg, c=w)
    assert r.returncode == 0, r.stdout + r.stderr
    r = sh("git", "push", "-q", "origin", b, c=w)
    print(b, "отправлено" if r.returncode == 0 else r.stderr[-300:])
    sh("git", "worktree", "remove", "--force", w), sh("git", "branch", "-D", b)


if __name__ == "__main__":
    mode, N = sys.argv[1], [int(x) for x in sys.argv[2:]] or list(S)
    name = f"surv-{N[0]:02d}-{N[-1]:02d}"
    if mode == "drop":
        def f(w):
            os.makedirs(w + "/drop", exist_ok=True)
            for n in N:
                shutil.copy(f"{O}/SURV-{n:02d}.mp4", f"{w}/drop/{D} surv_{n:02d} {S[n][0]}.mp4")
                shutil.copy(f"{O}/SURV-{n:02d}-oblozhka.jpg", f"{w}/drop/{D} surv_{n:02d} {S[n][0]} обложка.jpg")
        branch("drop/" + name, f, "На Диск: «Дожить до утра» " + name)
    if mode == "card":
        def f(w):
            for n in N:
                d = f"{w}/card/{n:02d}"
                os.makedirs(d, exist_ok=True)
                shutil.copy(f"{O}/SURV-{n:02d}.mp4", d + "/video.mp4")
                shutil.copy(f"{O}/SURV-{n:02d}-oblozhka.jpg", d + "/cover.jpg")
                m = dict(id=f"surv_{n:02d}", title=f"Дожить до утра — серия {n}, «{S[n][0]}»", caption=cap(n), lines=[f"🦉 Дожить до утра · серия {n}"], has_banner=False)
                json.dump(m, open(d + "/meta.json", "w"), ensure_ascii=False, indent=1)
        branch("card/" + name, f, "card: «Дожить до утра» " + name + " → «Описание»")
    if mode == "show":
        for n in N:
            print(n, S[n][0], len(cap(n)), "\n" + cap(n) + "\n")
