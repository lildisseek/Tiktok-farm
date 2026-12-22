"""«Овации» · серия 01 — финиш как в finish.py набора: пословные титры с «прыжком», лёгкое свечение, цвет, виньетка.
Запуск: python3 finish_ep01.py <видео без звука.mp4> <микс.wav> <выход.mp4> [--top "План1,План2"] [--sheet лист.jpg]"""
import argparse, json, subprocess, unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--top", default="", help="планы, где титр наверху (лицо или стопы внизу)")
ap.add_argument("--patch", help="папка с перерендеренными кадрами f_0001.png")
ap.add_argument("--sheet", help="только лист проверки: кадр каждого плана с титром")
a = ap.parse_args()

W, H, FPS = 1080, 1920, 30
K = W / 720
EP = json.load(open("/home/claude/ep06/ep.json"))
FONT = "/home/claude/yoshi/demo/RubikBlack.ttf"
HOT = {"ВЫЙТИ", "ПЕРЕТАНЦУЕШЬ", "МОНСТРА", "МОНСТР", "КИРПИЧОМ", "КИРПИЧ", "КИРПИЧА", "МОРОЗ", "ДВОЙНИКА", "ТИМКА", "ОДИН", "ПУСТАЯ", "КОШМАРНЫЙ", "РЖАТЬ", "ТОПАЛ", "НОГИ", "ВЫИГРАЛ", "МЕНЯ", "СИДЕЛ", "ТАНЦЕВАЛ", "ШКИРКУ", "РАЗВЕРНУЛ", "ТИМКИН", "ЗАМЕР", "ВОРОТА", "ПРАЗДНОВАЛ", "ГОРА", "СПИТ", "ПОБЕДИЛ", "РАБОТА", "ОСТАНОВИЛСЯ", "ТАНЦУЙТЕ"}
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

vf = (f"[0:v]format=gbrp,split=2[base][gl];[gl]scale={W // 4}:{H // 4},gblur=sigma=5,scale={W}:{H},format=gbrp[bloom];"
      "[base][bloom]blend=all_mode=screen:all_opacity=0.089,format=yuv420p,eq=saturation=1.09:contrast=1.05:gamma=1.0,"
      "vignette=angle=PI/9:eval=init:dither=0[vid]")
part = Path(a.out).with_suffix(".part.mp4")
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "pipe:0", "-i", a.audio, "-filter_complex", vf, "-map", "[vid]", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-crf", "19", "-maxrate", "6M", "-bufsize", "12M",
                        "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "224k", "-aac_pns", "0", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(part)],
                       stdin=subprocess.PIPE)
n = 0
size = W * H * 3
while True:
    buf = dec.stdout.read(size)
    if len(buf) < size:
        break
    if a.patch and Path(f"{a.patch}/f_{n + 1:04d}.png").exists():
        buf = Image.open(f"{a.patch}/f_{n + 1:04d}.png").convert("RGB").tobytes()
    tile, y = caption_for(n)
    if tile:
        im = Image.frombuffer("RGB", (W, H), buf).copy()
        im.paste(tile, (X0, y), tile)
        buf = im.tobytes()
    enc.stdin.write(buf)
    n += 1
enc.stdin.close()
assert enc.wait() == 0 and dec.wait() == 0
part.rename(a.out)
print("frames", n, "->", a.out, Path(a.out).stat().st_size)
