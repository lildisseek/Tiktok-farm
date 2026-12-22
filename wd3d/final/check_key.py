"""Chroma-key check: key the green MP4 like an editor would (ffmpeg chromakey 0x00FF00) and compare with the true alpha.
Reports, per frame: greenish fringe pixels left after keying, and content pixels that the key wrongly removes."""
import subprocess, sys, numpy as np
from scipy import ndimage
KEY, ALPHA = 'output/WinDrop-Drops-3D-Key.mp4', 'output/WinDrop-Drops-3D-Alpha.mov'
SIM, BLEND = float(sys.argv[1]) if len(sys.argv) > 1 else 0.30, 0.08
frames = list(range(0, 408, 4))
def grab(path, vf, fmt, ch):
    sel = '+'.join(f'eq(n\\,{f})' for f in frames)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f"select='{sel}',{vf}", '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', fmt, '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, ch)
keyed = grab(KEY, f'chromakey=0x00FF00:{SIM}:{BLEND},format=rgba', 'rgba', 4)
true = grab(ALPHA, 'format=rgba', 'rgba', 4)
worst = []
for i, f in enumerate(frames):
    k, t = keyed[i].astype(int), true[i].astype(int)
    ka, ta = k[..., 3], t[..., 3]
    # composite both over white
    kw = (k[..., :3] * ka[..., None] + 255 * (255 - ka[..., None])) // 255
    r, g, b = kw[..., 0], kw[..., 1], kw[..., 2]
    fringe = int(((g > r + 45) & (g > b + 45) & (ka > 20)).sum())
    solid = ndimage.binary_erosion(ta > 250, iterations=3)  # ignore the 1-2 px antialiased/4:2:0 edge
    holes = int((solid & (ka < 128)).sum())  # solid content that the key removes
    worst.append((holes, fringe, f))
worst.sort(reverse=True)
print('frames checked', len(frames), '| sim', SIM)
print('max holes (content keyed out):', worst[0])
print('max fringe (greenish px over white):', max(worst, key=lambda x: x[1]))
print('top holes:', worst[:6])
