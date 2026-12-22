import sys, glob, os
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 6; tw = int(sys.argv[4]) if len(sys.argv) > 4 else 270; sel = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else None; bg = (188, 194, 206, 255)
fs = sorted(glob.glob(d + '/f_*.png')); fs = [f for f in fs if '.part' not in f and (sel is None or int(os.path.basename(f)[2:6]) in sel)]; th = tw * 16 // 9
S = Image.new('RGB', (cols * (tw + 4), -(-len(fs) // cols) * (th + 4)), (40, 40, 40)); D = ImageDraw.Draw(S)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGBA'); b = Image.new('RGBA', im.size, bg); b.alpha_composite(im); x, y = (i % cols) * (tw + 4), (i // cols) * (th + 4); S.paste(b.convert('RGB').resize((tw, th), Image.LANCZOS), (x, y)); D.text((x + 5, y + 4), os.path.basename(f)[2:6].lstrip('0') or '0', fill=(255, 0, 90))
S.save(out); print(len(fs), S.size)
