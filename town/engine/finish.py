"""Финиш серий «В этом городе»: пословные титры с «прыжком», лёгкое свечение, цвет, виньетка. Запуск из папки серии:
python3 /home/claude/town/finish.py <видео без звука.mp4> <микс.wav> <выход.mp4> [--top "План1,План2"] [--sheet лист.jpg] [--patch папка] [--clean выход_без_титров.mp4]
--clean — в том же проходе второй файл без субтитров (для переключателя «Субтитры» в боте); выход «-» — собрать только его.
Жёлтые слова — hot.txt в папке серии (по слову в строке или через пробел)."""
import argparse, json, subprocess, unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--top", default="", help="планы, где титр наверху (лицо или стопы внизу)")
ap.add_argument("--patch", help="папка с перерендеренными кадрами f_0001.png")
ap.add_argument("--clean", help="второй файл — без титров")
ap.add_argument("--sheet", help="только лист проверки: кадр каждого плана с титром")
a = ap.parse_args()

W, H, FPS = 1080, 1920, 30
K = W / 720
EP = json.load(open("ep.json"))
FONT = "/home/claude/yoshi/demo/RubikBlack.ttf"
HOT = set(open("hot.txt").read().upper().split()) if Path("hot.txt").exists() else set()
SHORT = {"В", "И", "А", "У", "ЗА", "НО", "ОТ", "С", "К", "НА", "НЕ", "НИ", "ИЗ", "ПО", "ДО", "Я", "ТЫ", "ЕГО", "ОН"}
words = []
for v in EP["voice"]:
    pend = None
    for w in v["words"]:
        txt = unicodedata.normalize("NFC", w["t"]).replace("\u0301", "").upper().strip(",.!?…:;«»")
        if not txt or txt in ("—", "-"):
            continue
        if pend:                                  # короткие слова — вместе со следующим
            words.append([pend[0], w["b"], pend[1] + " " + txt]); pend = None
        elif txt in SHORT and w is not v["words"][-1]:
            pend = (w["a"], txt)
        else:
            words.append([w["a"], w["b"], txt])
    if pend:
        words.append([pend[0], v["words"][-1]["b"], pend[1]])
cuts = [x["t"] for x in EP["shots"]]
drops = [(x["t"] + x["drop"][1], x["t"] + x["dur"]) for x in EP["shots"] if x.get("drop")]
spans = []
for j, (s, e, txt) in enumerate(words):
    s2 = max(0, s - .03)
    e2 = min(words[j + 1][0] - .03 if j + 1 < len(words) else EP["end"], e + .16)
    for a_, b_ in drops:
        if s2 < a_ < e2: e2 = a_
    spans.append((s2, e2, txt))
shots = [(x["t"], x["name"]) for x in EP["shots"]]
EP["end_s"] = EP["end"]
top = {x.strip() for x in a.top.split(",") if x.strip()}


def shot_at(t):
    name = shots[0][1]
    for s, n in shots:
        if s <= t + 1e-6:
            name = n
    return name


def stamp(label, scale):
    sz = round(57 * K * scale)
    font = ImageFont.truetype(FONT, sz)
    while font.getlength(label) > 585 * K:
        sz -= 1
        font = ImageFont.truetype(FONT, sz)
    im = Image.new("RGBA", (round(680 * K), round(110 * K)))
    d = ImageDraw.Draw(im)
    cx = im.width / 2
    for y, fill, outline in [(62 * K, "#16121c", "#16121c"), (56 * K, ("#ffd84a" if any(h in label.split() for h in HOT) else "#fffefa"), "#100d17")]:
        d.text((cx, y), label, anchor="mm", font=font, stroke_width=round(6 * K), stroke_fill=outline, fill=fill)
    return im


tiles = {}
for j, (_, _, txt) in enumerate(spans):
    for m, k in enumerate([.88, 1.065, 1.]):
        tiles[j, m] = stamp(txt, k)
X0 = round(20 * K)
Y_BOTTOM, Y_TOP = round(951 * K), round(253 * K)


def caption_for(i):
    t = i / FPS
    for j, (s, e, _) in enumerate(spans):
        if s <= t < e:
            return tiles[j, min(2, int((t - s) * FPS))], (Y_TOP if shot_at((s + e) / 2) in top else Y_BOTTOM)
    return None, None


if a.sheet:                                   # лист: середина титров каждого плана, оба места титра обведены
    picks = []
    for k_, (s, n) in enumerate(shots):
        e = shots[k_ + 1][0] if k_ + 1 < len(shots) else EP["end_s"]
        ts = [(sp[0] + sp[1]) / 2 for sp in spans if s <= (sp[0] + sp[1]) / 2 < e]
        if ts:
            picks.append((n, ts[len(ts) // 2]))
    cols, tw, th = 7, 216, 384
    sheet = Image.new("RGB", (cols * tw, -(-len(picks) // cols) * (th + 28)), "#111")
    dr = ImageDraw.Draw(sheet)
    for k_, (n, tt) in enumerate(picks):
        fr = round(tt * FPS)
        img = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{fr / FPS:.3f}", "-i", a.video, "-frames:v", "1",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        im = Image.frombuffer("RGB", (W, H), img)
        tile, y = caption_for(fr)
        if tile:
            im.paste(tile, (X0, y), tile)
        d2 = ImageDraw.Draw(im)
        for yy, col in [(Y_BOTTOM, "#ff3b30"), (Y_TOP, "#34c759")]:
            d2.rectangle((X0, yy, X0 + tiles[0, 2].width, yy + tiles[0, 2].height), outline=col, width=6)
        x, y0 = (k_ % cols) * tw, (k_ // cols) * (th + 28)
        sheet.paste(im.resize((tw, th)), (x, y0 + 28))
        dr.text((x + 4, y0 + 2), f"{n} {tt:.1f}", fill="white", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15))
    sheet.save(a.sheet, quality=88)
    print("sheet", a.sheet, len(picks))
    raise SystemExit

# свечение, насыщенность/контраст и виньетка — целочисленно в OpenCV (раньше — фильтры ffmpeg, в разы медленнее)
import cv2, numpy as np
c_, s_ = 1.05, 1.09
wr, wg, wb = .299, .587, .114
MX = np.array([[s_ * (k == j) + (c_ - s_) * w for j, w in enumerate((wr, wg, wb))] + [-6.5] for k in range(3)], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
dn = np.hypot(xx - W / 2, yy - H / 2) / np.hypot(W / 2, H / 2)
VG = np.repeat((np.cos(np.pi / 9 * np.minimum(dn, 1)) ** 4 * 255).round().astype(np.uint8)[..., None], 3, 2)
LUTB = (np.arange(256) * .089).round().astype(np.uint8)
def grade(f):
    g = cv2.GaussianBlur(cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 5)
    g = cv2.LUT(cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR), LUTB)
    f = cv2.add(cv2.multiply(f, cv2.bitwise_not(g), scale=1 / 255.), g)
    return cv2.multiply(cv2.transform(f, MX), VG, scale=1 / 255.)
TL = {k: (np.asarray(v)[..., :3], np.repeat(np.asarray(v)[..., 3:], 3, 2)) for k, v in tiles.items()}
def paste(f, key, y):
    c, al = TL[key]; h, w = c.shape[:2]; r = f[y:y + h, X0:X0 + w]
    r[:] = cv2.add(cv2.multiply(r, cv2.bitwise_not(al), scale=1 / 255.), cv2.multiply(c[:, :r.shape[1]], al[:, :r.shape[1]], scale=1 / 255.))
def key_for(i):
    t = i / FPS
    for j, (s, e, _) in enumerate(spans):
        if s <= t < e:
            return (j, min(2, int((t - s) * FPS))), (Y_TOP if shot_at((s + e) / 2) in top else Y_BOTTOM)
    return None, None
dec = cv2.VideoCapture(a.video)
def encoder(out):
    part = Path(out).with_suffix(".part.mp4")
    return part, subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                   "-i", "pipe:0", "-i", a.audio, "-map", "0:v", "-map", "1:a",
                                   "-c:v", "libx264", "-preset", "fast", "-tune", "animation", "-crf", "19", "-maxrate", "6M", "-bufsize", "12M",
                                   "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-r", str(FPS),
                                   "-c:a", "aac", "-b:a", "224k", "-aac_pns", "0", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(part)],
                                  stdin=subprocess.PIPE)
main_ = encoder(a.out) if a.out != "-" else None
clean = encoder(a.clean) if a.clean else None
n = 0
while True:
    ok, f = dec.read()
    if not ok:
        break
    if a.patch and Path(f"{a.patch}/f_{n + 1:04d}.png").exists():
        f = cv2.imread(f"{a.patch}/f_{n + 1:04d}.png")
    f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
    k_, y = key_for(n) if main_ else (None, None)
    if clean:
        plain = grade(f).tobytes()
        clean[1].stdin.write(plain)
    if main_:
        if k_:
            paste(f, k_, y)
        main_[1].stdin.write(grade(f).tobytes() if k_ or not clean else plain)
    n += 1
for q, out in ((main_, a.out), (clean, a.clean)):
    if q:
        q[1].stdin.close()
        assert q[1].wait() == 0
        q[0].rename(out)
        print("frames", n, "->", out, Path(out).stat().st_size)
