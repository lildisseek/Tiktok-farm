"""Лента серии: реплики → планы, переходы, титры, рендер частями, контрольные листы."""
import glob
import json
import sys
import time
from maket import *
from hero import *
import eng
from eng import _fx, _q


class Shot:
    def __init__(s, fn, name, **k):
        s.fn, s.name, s.k = fn, name, k
        s.words, s.ev, s.draw = [], [], None

    def w(s, key, n=0, end=False, d=None):
        """Время слова (секунды внутри плана). key — начало слова без регистра."""
        key = key.lower().replace("ё", "е")
        hit = [w for w in s.words if w["text"].lower().replace("ё", "е").replace("́", "").strip("«»—….,!?: ").startswith(key)]
        if len(hit) <= n:
            if d is not None:
                return d
            raise KeyError(f"{s.name}: нет слова «{key}» #{n} в {[w['text'] for w in s.words]}")
        return hit[n]["e" if end else "s"]

    def sfx(s, name, t, gain=0., pan=0., rate=1., dur=None, fade=None):
        """Звук в момент t плана; dur — для длинных (петля), fade — (вход, выход)."""
        s.ev.append(dict(name=name, t=t, gain=gain, pan=pan, rate=rate, dur=dur, fade=fade))


class Film:
    def __init__(s, num, slug, title, chipt=None):
        s.num, s.slug, s.title = num, slug, title
        s.id = f"{num:02d}"
        s.shots = []
        s.grade = dict()
        s.music = {}

    def shot(s, pre=.35, post=.55, tr=.5, how="mix", y=1500, mn=0., hot=(), grade=None, cap=True, wipe=None, gaps=()):
        def deco(fn):
            s.shots.append(Shot(fn, fn.__name__, pre=pre, post=post, tr=tr, how=how, y=y, mn=mn, hot=[h.lower().replace("ё", "е") for h in hot], grade=grade or {}, cap=cap, wipe=wipe, gaps=list(gaps)))
            return fn
        return deco

    def load(s, vdir=None):
        vdir = vdir or f"{HERE}/voice"
        T = 0.
        s.lines = []
        for i, q in enumerate(s.shots):
            f = f"{vdir}/{s.id}-{i + 1:02d}"
            if os.path.exists(f + ".json"):
                m = json.load(open(f + ".json"))
                W_ = [dict(text=w["text"], s=w["startMs"] / 1000, e=w["endMs"] / 1000) for w in m["words"]]
                a, b = W_[0]["s"], W_[-1]["e"]
            else:                                        # озвучки ещё нет — прикидка по тексту
                txt = s.text[i].split()
                W_, x = [], 0.
                for w in txt:
                    d = .10 + len(w) * .062
                    W_.append(dict(text=w, s=x, e=x + d))
                    x += d + .05 + (.42 if w[-1] in ".!?" else .16 if w[-1] in ",:" else 0)
                a, b = 0., W_[-1]["e"]
                m = None
            q.v0, q.v1, q.file = a, b, f + ".mp3" if m else None
            q.words = [dict(w, s=w["s"] - a + q.k["pre"], e=w["e"] - a + q.k["pre"]) for w in W_]
            q.cuts = [(a - .12, b + .25, q.k["pre"] - .12)]          # куски голоса: откуда, докуда, куда
            for n_, dt in sorted(q.k["gaps"]):               # пауза dt секунд после n_-го слова
                m_ = (W_[n_ - 1]["e"] + W_[n_]["s"]) / 2
                x0_, x1_, y0_ = q.cuts.pop()
                q.cuts += [(x0_, m_, y0_), (m_, x1_, y0_ + m_ - x0_ + dt)]
                for w in q.words[n_:]:
                    w["s"] += dt
                    w["e"] += dt
            for w in q.words:
                k = w["text"].lower().replace("ё", "е").replace("́", "").strip("«»—….,!?: ")
                w["hot"] = k in q.k["hot"]
                w["text"] = w["text"].replace("́", "")
            q.d = max(q.k["mn"], q.k["pre"] + b - a + sum(g[1] for g in q.k["gaps"]) + q.k["post"])
            q.T = T
            T += q.d
            q.i = i
        s.dur = T
        for a, b in zip(s.shots, s.shots[1:]):
            a.nx = b.k["tr"] / 2
        s.shots[-1].nx = 0
        s.shots[0].k["tr"] = 0
        s.caps = []
        for q in s.shots:
            if not q.k["cap"]:
                continue
            C_ = chunks([dict(w) for w in q.words])
            for j, ch in enumerate(C_):
                for w in ch:
                    w["s"] += q.T
                    w["e"] += q.T
                nxt = C_[j + 1][0]["s"] + q.T if j + 1 < len(C_) else q.T + q.d - q.nx * .4
                s.caps.append((ch, min(nxt - .10, ch[-1]["e"] + 1.15), q.k["y"]))
        return s

    def build(s, i):
        q = s.shots[i]
        if q.draw is None:
            q.ev = []
            q.draw = q.fn(q)
        return q

    def paint(s, S, q, t):
        """Сцена плана q в локальное время t, до обработки."""
        S.c.save()
        q.draw(S, t)
        S.c.restore()

    def frame(s, n, buf):
        """Кадр n → RGBA с титрами. buf — рабочие буферы."""
        t = n / FPS
        act = [q for q in s.shots if q.T - q.k["tr"] / 2 <= t < q.T + q.d + q.nx] or [s.shots[-1]]
        act = [q for q in act if q.draw is not None] or act
        A, B, O, OC = buf["A"], buf["B"], buf["O"], buf["OC"]
        a = act[0]
        A.pp = {}
        s.paint(A, a, t - a.T)
        g = {**s.grade, **a.k["grade"], **A.pp}
        if len(act) > 1:
            b = act[1]
            B.pp = {}
            s.paint(B, b, t - b.T)
            u = clamp((t - (b.T - b.k["tr"] / 2)) / b.k["tr"])
            gb = {**s.grade, **b.k["grade"], **B.pp}
            how = b.k["how"]
            if how in ("mix", "dip"):
                _fx.mixf(_q(A.D), _q(B.D), W * H * 4, ss(u))
            elif how == "cut":
                if u >= .5:
                    A.D[:] = B.D
            else:
                TR[how](A, B, u, t, b)
            uu = ss(u)
            for k in set(g) | set(gb):
                x, y = g.get(k, GD[k]), gb.get(k, GD[k])
                g[k] = tuple(np.array(x) * (1 - uu) + np.array(y) * uu) if np.ndim(x) else x * (1 - uu) + y * uu
            if "vig" in g:
                g["vig"] = round(g["vig"], 2)
        grade(A, O, **g)
        for ch, end, y in s.caps:
            if ch[0]["s"] - .1 <= t < end:
                caption_draw(OC, t, ch, end, y)
        for i, q in enumerate(act[:2]):
            f = getattr(q, "over", None)
            if f:
                al = 1. if len(act) < 2 else (1 - seg(u, 0, .35) if i == 0 else seg(u, .5, .95))
                if al <= .01:
                    continue
                OC.save()
                if al < 1:
                    OC.saveLayerAlpha(None, int(255 * al))
                f(OC, t - q.T)
                if al < 1:
                    OC.restore()
                OC.restore()
        return O

    def bufs(s):
        O = np.zeros((H, W, 4), np.uint8)
        su = skia.Surface(O, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
        return dict(A=Stage(), B=Stage(), O=O, OC=su.getCanvas(), su=su)

    # ---------- команды ----------
    def sheet(s, step, only=None, out=None, w=270, cols=8, rng=None):
        """Контрольный лист: кадр каждые step секунд."""
        buf = s.bufs()
        ims = []
        h = w * H // W
        for q in s.shots:
            if only and q.i + 1 not in only:
                continue
            if q.i and q.k["tr"]:
                s.build(q.i - 1)
            s.build(q.i)
            a, b = (rng if rng else (0, q.d))
            tt = np.arange(a, b, step)
            t0 = time.time()
            for t in tt:
                n = int(math.ceil((q.T + t) * FPS - 1e-6))
                im = cv2.resize(s.frame(n, buf)[..., :3], (w, h), interpolation=cv2.INTER_AREA)
                cv2.putText(im, f"{q.i + 1}:{t:.1f}", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 3, cv2.LINE_AA)
                cv2.putText(im, f"{q.i + 1}:{t:.1f}", (6, 18), cv2.FONT_HERSHEY_SIMPLEX, .5, (255, 255, 255), 1, cv2.LINE_AA)
                ims.append(im)
            print(f"{q.name}: {q.d:.1f} c, {(time.time() - t0) / max(1, len(tt)) * 1000:.0f} мс/кадр", flush=True)
            if q.i:
                s.shots[q.i - 1].draw = None
        r = (len(ims) + cols - 1) // cols
        o = np.zeros((r * h, cols * w, 3), np.uint8)
        for k, im in enumerate(ims):
            o[k // cols * h:k // cols * h + h, k % cols * w:k % cols * w + w] = im
        p = out or f"{HERE}/out/sheet-{s.id}.jpg"
        cv2.imwrite(p, o[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
        print(p, o.shape)

    def still(s, i, t, out=None):
        if i > 1 and s.shots[i - 1].k["tr"] and t < s.shots[i - 1].k["tr"]:
            s.build(i - 2)
        s.build(i - 1)
        im = s.frame(int(math.ceil((s.shots[i - 1].T + t) * FPS - 1e-6)), s.bufs())
        p = out or f"{HERE}/out/still-{s.id}-{i}-{t:.1f}.png"
        cv2.imwrite(p, im[..., 2::-1])
        print(p)
        return p

    def segs(s, d, idx=None, workers=None, crf=17, preset="medium"):
        """Рендер планов частями: d/<план>-<часть>.mp4."""
        os.makedirs(d, exist_ok=True)
        K = workers or os.cpu_count()
        for q in s.shots:
            if idx is not None and q.i not in idx:
                continue
            n0 = int(round((q.T - q.k["tr"] / 2) * FPS)) if q.i else 0
            nx = s.shots[q.i + 1] if q.i + 1 < len(s.shots) else None
            n1 = int(round((nx.T - nx.k["tr"] / 2) * FPS)) if nx else int(round(s.dur * FPS))
            t0 = time.time()
            if q.i and q.k["tr"]:
                s.build(q.i - 1)
            s.build(q.i)
            t1 = time.time()
            sys.stdout.flush()
            pids = []
            for w in range(K):
                a, b = n0 + (n1 - n0) * w // K, n0 + (n1 - n0) * (w + 1) // K
                if b <= a:
                    continue
                pid = os.fork()
                if pid == 0:
                    try:
                        s._part(f"{d}/{q.i + 1:02d}-{w:02d}.mp4", a, b, crf, preset)
                        os._exit(0)
                    except BaseException as e:
                        import traceback
                        traceback.print_exc()
                        os._exit(1)
                pids.append(pid)
            bad = [p for p in pids if os.waitpid(p, 0)[1]]
            print(f"{s.id} план {q.i + 1} {q.name}: {n1 - n0} кадров, подготовка {t1 - t0:.1f} c, рендер {time.time() - t1:.1f} c{' ОШИБКА' if bad else ''}", flush=True)
            if bad:
                sys.exit(1)
            if q.i:
                s.shots[q.i - 1].draw = None

    def _part(s, path, a, b, crf, preset):
        buf = s.bufs()
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-g", "120", "-bf", "2",
                              "-threads", "1", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-video_track_timescale", "60000", path + ".part.mp4"], stdin=subprocess.PIPE)
        Y = np.empty(W * H * 3 // 2, np.uint8)
        for n in range(a, b):
            _fx.yuv(_q(s.frame(n, buf)), W, H, _q(Y))
            p.stdin.write(Y.tobytes())
        p.stdin.close()
        if p.wait():
            raise RuntimeError("ffmpeg")
        os.replace(path + ".part.mp4", path)


GD = dict(vig=.42, sat=1.05, con=1.0, warm=(1, 1, 1), lift=(0, 0, 0), bloom=.5, bth=.62, fade=1., cy=.47)


# ---------- переходы ----------
_band = {}


def _leaf_band(kind):
    if kind in _band:
        return _band[kind]

    def d(c):
        r = random.Random(5)
        if kind == "leaf":
            cols = ["#0a1a14", "#12301e", "#1d4427", "#2c5c30"]
            for x in np.arange(-80, 1000, 170):
                crown(c, [(x + r.uniform(-60, 60), y + r.uniform(-60, 60), r.uniform(190, 260), r.uniform(170, 230), r.uniform(.3, 1)) for y in np.arange(-150, 2100, 210)], int(x) + 7, 74, cols, dens=.9)
        elif kind == "autumn":
            cols = ["#2a140a", "#5b2a12", "#8d4a1c", "#c1762d"]
            for x in np.arange(-80, 1000, 170):
                crown(c, [(x + r.uniform(-60, 60), y + r.uniform(-60, 60), r.uniform(190, 260), r.uniform(170, 230), r.uniform(.3, 1)) for y in np.arange(-150, 2100, 210)], int(x) + 7, 74, cols, dens=.9)
        elif kind == "palm":
            for i in range(26):
                x, y = r.uniform(-60, 900), r.uniform(-150, 2050)
                fern(c, x, y, r.uniform(420, 640), r.choice([-1, 1]), r.choice(["#123a24", "#1c5230", "#2b6b38"]), "#0b2416", i)
    s = bake(d, None, blur=9, box=(-420, -260, 1300, H + 260), q=.7)
    _band[kind] = s
    return s


def tr_leaf(A, B, u, t, b, kind="leaf"):
    """Камера проходит сквозь листву."""
    s = _leaf_band(kind)
    w = 1700
    x = lerp(W + 420, -w + 420 - 420, eio(u, 2))
    e = np.full(H, x + 430, np.float32)
    _fx.wipe(_q(A.D), _q(B.D), W, H, _q(e), 60, 1)
    A.begin(t)
    A.put(s, 1, dx=x)


def tr_up(A, B, u, t, b, kind="leaf"):
    """Камера поднимается сквозь крону: листва уходит вниз."""
    s = _leaf_band(kind)
    y = lerp(-1500, H + 260, eio(u, 1.7))
    yb = int(clamp(y + 620, 0, H))
    if yb > 0:
        A.D[:yb] = B.D[:yb]
    A.begin(t)
    A.put(s, 1, dx=0, dy=0, rot=90, piv=(0, 0)) if False else None
    k = (s.w / s.q)
    cx, cy = s.x0 + s.w / s.q / 2, s.y0 + s.h / s.q / 2
    A.put(s, 1, dx=W / 2 - cx, dy=y + 620 - cy, rot=90, sc=1.0)


def tr_soft(col, dark=.0, n=5):
    """Порыв снега, песка, тумана: мягкая стена проходит по кадру."""
    def f(A, B, u, t, b):
        x = lerp(W + 700, -700, u)
        yy = np.arange(H, dtype=np.float32)
        e = x + 60 * np.sin(yy * .006 + t * 3) + 26 * np.sin(yy * .021 + 1)
        _fx.wipe(_q(A.D), _q(B.D), W, H, _q(e.astype(np.float32)), 360, 1)
        A.begin(t)
        for i in range(n):
            y = H * (i + .5) / n
            A.glow(x + 90 * math.sin(i * 2.1 + t * 2), y, 720, col, .85, 1.1)
            A.glow(x + 160 * math.cos(i * 1.3 + t * 3), y + 120, 480, col, .6, 1.2)
        r = np.random.default_rng(4)
        m = 260
        P = np.stack([x + r.normal(0, 330, m) + 120 * np.sin(t * 9 + r.uniform(0, 6, m)), (r.uniform(0, H, m) + 300 * t) % H, r.uniform(1.5, 6, m), *(np.full(m, v / 255) for v in rgb(col)), r.uniform(.3, .95, m)], 1)
        A.dots(P)
    return f


def tr_zoom(A, B, u, t, b):
    """Наезд сквозь кадр."""
    im = cv2.warpAffine(A.D, np.float32([[1 + .5 * ei(u, 2), 0, -W / 2 * .5 * ei(u, 2)], [0, 1 + .5 * ei(u, 2), -H * .47 * .5 * ei(u, 2)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    A.D[:] = im
    z = 1 / (1.35 - .35 * eo(u, 2))
    im = cv2.warpAffine(B.D, np.float32([[1 / z * .74 + .26, 0, W / 2 * (1 - (1 / z * .74 + .26))], [0, 1 / z * .74 + .26, H * .47 * (1 - (1 / z * .74 + .26))]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    im = np.ascontiguousarray(im)
    _fx.mixf(_q(A.D), _q(im), W * H * 4, ss(seg(u, .25, .85, lambda x: x)))


TR = {"leaf": tr_leaf, "leafup": tr_up, "autumn": lambda *a: tr_leaf(*a, kind="autumn"), "palm": lambda *a: tr_leaf(*a, kind="palm"), "snow": tr_soft("#eaf4ff"), "sand": tr_soft("#f0cf94"), "mist": tr_soft("#c9dbe4"), "dark": tr_soft("#0a1420"),
      "dust": tr_soft("#b9bcc4"), "zoom": tr_zoom}


def main(film):
    """python3 e01.py sheet .5 [планы] | still план t | segs папка [планы] | time"""
    a = sys.argv[1:] or ["time"]
    film.load()
    if a[0] == "time":
        for q in film.shots:
            print(f"{q.i + 1} {q.name:14s} {q.T:6.2f} +{q.d:5.2f}  " + " ".join(f"{w['text']}@{w['s']:.2f}" for w in q.words))
        print("всего", round(film.dur, 2))
    elif a[0] == "sheet":
        film.sheet(float(a[1]) if len(a) > 1 else .8, [int(x) for x in a[2:]] or None)
    elif a[0] == "still":
        for t in a[2:]:
            film.still(int(a[1]), float(t))
    elif a[0] == "segs":
        film.segs(a[1], [int(x) - 1 for x in a[2:]] or None)
