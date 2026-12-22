"""WinDrop «Drops 3D» — staging. Everything is a pure function of the frame number (408 frames, 60 fps), cut to the jingle."""
from core import *
import world, portal, frog, cap3d, gifts3d, logo3d, splash, sdf
from portal import C0, R0
MK = dict(vin=2, drop1=26, krut=61, lovi=89, svoy=112, stop=127, hoch=166, kepku=180, land0=195, durova=207, win=232, leap=241, bstop=253, zah=257, ty=294, na=307, VIN=325, DROP=350, hit=370, last=407)
CUTS = [0, 79, 105, 156]                                  # shots A, B, C, D (hard cuts on the beat)
def shot(f): return 'ABCD'[sum(1 for c in CUTS if f >= c) - 1]
# ---------- world time: runs 1:1, almost stops on the beat stop, runs again on «на…» ----------
_dt = .125; _n = int(420 / _dt); _sp = np.ones(_n)
for _i in range(_n):
    _f = _i * _dt
    if _f >= 250: _sp[_i] = lerp(1, .030, io_sine(pr(_f, 250, 12))) if _f < 307 else lerp(.030, 1.0, io_sine(pr(_f, 307, 10)))
_ct = np.concatenate([[0], np.cumsum(_sp) * _dt])
def tau(f): return float(np.interp(f, np.arange(_n + 1) * _dt, _ct)) if f >= 0 else f
TVIN = tau(MK['VIN'])
# ---------- wheel ----------
_ws = np.zeros(4200)
for _i in range(4200):
    f = _i / 10
    if f < 54: v = .30 * smooth(pr(f, 26, 12))
    elif f < 61: v = lerp(.30, -.75, math.sin(math.pi * pr(f, 54, 7)))                 # a little wind-up
    elif f < 77: v = lerp(.30, 15.8205, smooth(pr(f, 61, 16)))
    elif f < 100: v = 15.8205
    elif f < 127: v = 15.8205 * (1 - pr(f, 100, 27)) ** 1.75
    else: v = 0
    _ws[_i] = v
_wc = np.concatenate([[0], np.cumsum(_ws) / 10])
def wheel(f):
    """remaining angle in degrees; 0 = the frog is in front"""
    q = float(np.interp(clamp0(f) * 10, np.arange(4201), _wc)); det = -1.3 * math.exp(-max(0, f - 127) / 3.2) * math.sin(max(0, f - 127) / 2.1) if f > 127 else 0
    return _wc[-1] - q + det
def clamp0(f): return max(0.0, min(419.9, f))
def bump(f, f0, up, down): return smooth(pr(f, f0, up)) * (1 - smooth(pr(f, f0 + up, down)))
def squash(f, f0, amt, rec=10):
    q = f - f0
    if q < 0: return 0
    if q < 3: return amt * math.sin(((q + 1) / 4) * math.pi / 2) if q < 2.99 else amt
    if q < 3 + rec: return amt * (1 - smooth((q - 3) / rec)) - amt * .22 * math.sin(math.pi * (q - 3) / rec)
    return 0
def eul(x, y, z): return Euler((math.radians(x), math.radians(y), math.radians(z)), 'XYZ').to_quaternion()
def shake(f):
    x = z = r = 0
    for f0, a in ((26, .16), (127, .05), (233, .07), (325, .22), (350, .10)):
        q = f - f0
        if q >= 0: e = a * math.exp(-q / 5.0); x += e * math.sin(q * 2.1 + 1); z += e * math.sin(q * 2.7); r += e * .35 * math.sin(q * 1.9)
    return x, z, r
D0 = 23.5; PIV = Vector((-.10, -.8, .20))
def azd(f):
    """camera azimuth in shot D, degrees: slow drift, the frozen orbit, slow drift"""
    return -37 * io_sine(pr(f, 251, 42)) * (1 - io_cub(pr(f, 300, 24))) + 8.0 * (1 - io_sine(pr(f, 176, 68))) + 5.0 * io_sine(pr(f, 332, 90))
def cam(f, s):
    """-> location, target, roll(deg), focus distance, fstop"""
    dx, dz, rl = shake(f)
    if s == 'A':
        k = io_sine(pr(f, 40, 38)); d = lerp(D0 + 1.6, D0, o_cub(pr(f, 0, 50))); loc = Vector((0, -d, lerp(.5, 3.1, k))); tgt = Vector((-.05, 0, lerp(.30, .20, k))); fo, fs = (loc - Vector((0, lerp(-1.5, .2, k), 0))).length, .20
    elif s == 'B':
        k = pr(f, 79, 26); az = math.radians(lerp(-46, -33, k)); d = 20.9; loc = Vector((-.1 + d * math.sin(az), -d * math.cos(az), lerp(-1.4, -.4, k))); tgt = Vector((.30, -.1, .30)); pan = Vector((-.62, .50, 0)); loc = loc + pan; tgt = tgt + pan; fo, fs = d - .4, .17; rl += lerp(7, 4, k)
    elif s == 'C':
        k = io_sine(pr(f, 105, 40)); loc = Vector((lerp(.9, 0, k), -D0, lerp(3.4, 2.3, k))); tgt = Vector((-.05, 0, .20)); fo, fs = D0 + .2, .17
    else:
        a = io_sine(pr(f, 251, 42)); b = 1 - io_cub(pr(f, 300, 24)); az = math.radians(azd(f)); d = lerp(D0, D0 - .5, a * b); push = lerp(0, .55, io_sine(pr(f, 330, 77))); PV = PIV + Vector((0, .62 * a * b, 0))
        loc = PV + Vector(((d - .8 - push) * math.sin(az), -(d - .8 - push) * math.cos(az), lerp(.35, -1.9, a * b))); tgt = PV + Vector((.05, 0, .02)); fo, fs = d - .9 - push, .19
        if f < 200: yc = cap_state(f)[0].translation.y; fo = (loc - Vector((0, yc - 1.0 * KC * (1 - .6 * pr(f, 186, 13)), .3))).length; fs = lerp(.40, .19, pr(f, 186, 14))
    loc = loc + Vector((dx, 0, dz)); tgt = tgt + Vector((dx * .4, 0, dz * .4))
    return loc, tgt, rl, fo, fs
# ---------- portal ----------
PUL = ((26, .42, 5), (53, .10, 7), (127, .20, 6), (195, .13, 5), (233, .20, 6), (241, .16, 4), (TVIN, .32, 5), (tau(350), .22, 7))
def ring_dict(f):
    t = tau(f); q = (f - 26) / 60
    if f < 26: return None
    g = spring(q + 1 / 60, 2.0, 10.5); R = max(.60, R0 * g); th = lerp(.62, .265, o_cub(pr(f, 26, 16))); grow = lerp(.25, 1, o_cub(pr(f, 30, 20)))
    return dict(R=R, r=th, t=t / 60, agit=lerp(2.2, 1.0, pr(f, 28, 30)) * min(1, R / 2.2), grow=grow, k=lerp(.34, .30, pr(f, 26, 20)), pulses=[((t - p0) / 60, a, k) for p0, a, k in PUL])
# ---------- letters ----------
LS = 1.15; LROOT = Vector((-.02, -1.65, 4.52)); _lr = np.random.default_rng(17)
LRND = [dict(off=Vector((_lr.uniform(-.25, .25), _lr.uniform(-.7, .4), _lr.uniform(-.28, .42))), rot=(_lr.uniform(-30, 30), _lr.uniform(-22, 22), _lr.uniform(-38, 38)), w=_lr.uniform(.6, 1.3)) for _ in range(8)]
def letter(i, rest, f, s):
    """-> loc, quat, scale in the logo's local space"""
    x = rest.x; sc = 1.0; loc = rest.copy(); rot = eul(0, 0, 0)
    if s == 'A':
        f0 = 29 + 1.55 * i; t = pr(f, f0, 17)
        if t <= 0: return Vector((0, 0, -200)), rot, .001
        src = (Vector((C0[0], .2, C0[2])) - LROOT) / LS; k = o_cub(t); c1 = src.lerp(rest, .45) + Vector((x * .25, -7.0, 1.0)); loc = src * (1 - k) ** 2 + c1 * 2 * k * (1 - k) + rest * k * k
        sc = lerp(.12, 1, min(1, k * 1.25)) * (1 + .10 * math.sin(math.pi * pr(f, f0 + 12, 12))); r = LRND[i]['rot']; q = (1 - k) ** 1.4; rot = eul(r[0] * 5 * q, r[1] * 3 * q, r[2] * 4 * q)
    if s == 'D':
        win = i < 3; t1 = MK['VIN'] if win else MK['DROP']; t0 = 306 + 1.2 * i if win else 334 + 1.2 * (i - 3); a = smooth(pr(f, 251 + 1.5 * i, 34)); back = i_cub(pr(f, t0, t1 - t0)); g = a * (1 - back)
        if g > 0:
            R = LRND[i]; dr = 1 + .10 * math.sin((f - 253) / 26 * R['w'] + i); loc = rest + Vector((R['off'].x + x * .12, R['off'].y, R['off'].z + .55)) * g * dr; rot = eul(*(v * g * (1 + (f - 253) / 260) for v in R['rot']))
        q = f - t1
        if q >= 0: p = 1.0 * math.exp(-q / 5.5) * math.cos(q / 3.4); loc = loc + Vector((x * .035 * p, -.9 * p * (1 if q < 40 else 0), 0)); sc *= 1 + .07 * p
        if i == 5 and f >= MK['hit']: q = f - MK['hit']; sc *= 1 + .20 * math.exp(-q / 6) * math.cos(q / 3.2)
    return loc, rot, sc
HF = 336
def hletter(i, rest, f):
    t = pr(f, HF + .85 * i, 13)
    if t <= 0: return rest, eul(-90, 0, 0), .001
    k = o_back(t, 1.5); return rest + Vector((0, 0, -.35 * (1 - o_cub(t)))), eul(-95 * (1 - k), 0, 0), min(1, .3 + t * 2)
# ---------- frog (hero) ----------
KF = 1.20; SEAT = Vector((-.10, -1.18, -3.30)); TF = TVIN - MK['leap']; RISE = 1.98
def frog_state(f):
    """-> dict(loc, quat, scl, pose mix, smile, look, lid, low)"""
    t = tau(f); br = 1 + .010 * math.sin(f / 11); L = dict(loc=SEAT.copy(), rot=(-10, 0, 3), s=KF, sy=br, sx=1.0, mix=0.0, smile=.35, look=(0, 0), lid=.10, low=.05)
    if f < 182: L['loc'] = Vector((0, 0, -200)); return L
    if f < MK['land0']:                                    # hops out of the portal onto the rim
        q = pr(f, 182, MK['land0'] - 182); a = Vector((C0[0], 3.4, -2.9)); L['loc'] = a.lerp(SEAT, q) + Vector((0, 0, 1.9 * 4 * q * (1 - q))); L['s'] = lerp(.95, KF, q); m = math.sin(math.pi * q); L['mix'] = .42 * m; L['sy'] = 1 + .10 * m; L['sx'] = 1 - .05 * m; L['rot'] = (-10 + 16 * (q - .5) * -1, 0, 3); L['look'] = (0, 12); return L
    sq = squash(f, MK['land0'], .16); up = smooth(pr(f, 199, 10))
    L['sy'] = br - sq; L['sx'] = 1 + sq * .55; L['rot'] = (lerp(-10, -17, up), 0, 3 * (1 - up)); L['look'] = (0, lerp(12, 24, up)); L['lid'] = .05; L['smile'] = lerp(.35, .7, up)
    if MK['durova'] <= f < 236:                            # follows the running light around the rim, then back to the cap
        a = math.radians(bead(f + 3)); k = bump(f, 207, 6, 1) if f < 214 else 1 - smooth(pr(f, 227, 8)); L['look'] = (lerp(0, 26 * math.cos(a), k), lerp(24, 6 + 20 * math.sin(a), k))
    if 214 <= f < 221: L['lid'] = .05 + .95 * math.sin(math.pi * pr(f, 214, 7))
    if f < MK['leap']:
        c = smooth(pr(f, 233, 7)); g0 = smooth(pr(f, 237, 9)); L['look'] = (lerp(L['look'][0], -20, g0), lerp(L['look'][1], 27, g0)); L['sy'] -= .17 * c; L['sx'] += .09 * c; L['mix'] = 0; return L
    x = (t - MK['leap']) / TF
    if f < MK['VIN']:
        L['loc'] = SEAT + Vector((.62 * math.sin(math.pi * x), -.10 * math.sin(math.pi * x), RISE * 4 * x * (1 - x))); m = smooth(pr(t, MK['leap'], 6)) * (1 - smooth(pr(t, TVIN - 11, 10))); L['mix'] = m; L['sy'] = 1 + .10 * m * (1 - .5 * pr(t, MK['leap'] + 5, 8)) - .17 * (1 - smooth(pr(t, MK['leap'], 2.5))) * (t < MK['leap'] + 3); L['sx'] = 1 - .04 * m; L['rot'] = (lerp(-17, -8, m), -12 * m, -5 * m); L['smile'] = lerp(.7, .25, m)
        az = math.degrees(-37 * 0); g0 = smooth(pr(f, 237, 9)); L['look'] = (lerp(0, -20, g0), lerp(24, 27, g0)); L['lid'] = 0.0
        g = smooth(pr(f, 283, 9)) * (1 - smooth(pr(f, 309, 5))); L['look'] = (lerp(L['look'][0], -31, g), lerp(L['look'][1], -4, g)); b = math.sin(math.pi * pr(f, 297, 7)); L['lid'] = max(L['lid'], b * .98); cz = smooth(pr(f, 318, 6)); L['lid'] = max(L['lid'], cz); L['low'] = lerp(.05, .6, cz); return L
    q = f - MK['VIN']; sq = squash(f, MK['VIN'], .20, 12); L['sy'] = br - sq; L['sx'] = 1 + sq * .6; up = smooth(pr(f, 349, 9)); L['rot'] = (lerp(-9, -13, up) - 5 * bump(f, 346, 5, 12), 0, lerp(0, 4, up)); L['smile'] = smooth(pr(f, 350, 10)); L['look'] = (lerp(0, -3, up), lerp(-2, 3, up)); L['lid'] = lerp(.10, .48, smooth(pr(f, 354, 9))); L['low'] = lerp(.05, .32, up)
    b = math.sin(math.pi * pr(f, 391, 8)); L['lid'] = max(L['lid'], b); return L
def frog_mat(L):
    return L['loc'], eul(*L['rot']), Vector((L['s'] * L['sx'], L['s'] * L['sx'], L['s'] * L['sy']))
# ---------- cap (hero) ----------
HOV = Vector((-.10, -.95, 1.55)); KC = 1.42
CAPDN = (Vector((0, .06, 2.00)), (-3, 0, -6), 1.30); CAPUP = (Vector((0, .10, 2.54)), (-4, 0, -7), 1.32)
def compose(loc, quat, scl): 
    s = scl if hasattr(scl, '__len__') else (scl,) * 3; return Matrix.LocRotScale(loc, quat, Vector(s))
def cap_state(f):
    """-> world matrix, visor kick (deg)"""
    t = tau(f); bob = math.sin((t - 180) / 15) * .07
    if f < 156: return Matrix.Translation((0, 0, -200)), 0
    if f < MK['bstop'] - 2 or t < TVIN - .001 and f < MK['na']:
        y = lerp(24, 13.5, pr(f, 156, 13)); y = lerp(y, -11.2, io_cub(pr(f, 164, 15))); y = lerp(y, -11.9, pr(f, 178, 9)); bk = io_cub(pr(f, 184, 15)); y = lerp(y, HOV.y, bk)
        yaw = lerp(118, -30, io_sine(pr(f, 156, 23))) + lerp(0, 13, pr(f, 178, 9)); yaw = lerp(yaw, 15 * math.sin((t - 204) / 17) * smooth(pr(f, 200, 12)) - 6, bk); z = lerp(lerp(-.35, -.62, pr(f, 164, 14)), HOV.z + bob, bk); x = lerp(lerp(-.1, .10, pr(f, 164, 14)), HOV.x, bk)
        if f < 230: near = 2.2 * math.log1p(math.exp(min(30, (PIV.y - 1.6 - y) / 2.2))) * (1 - smooth(pr(f, 184, 15))) + max(0, PIV.y - y) * 0; x += math.tan(math.radians(azd(f))) * near; x += .30 * min(1, near / 9); yaw += azd(f) * min(1, near / 6)        # keeps to the lens axis while the camera drifts
        loc = Vector((x, y, z)); sc = KC; pit = lerp(lerp(4, 15, pr(f, 164, 14)), 11, bk); rl0 = lerp(lerp(14, -5, io_sine(pr(f, 156, 23))), 0, bk)
        n = smooth(pr(t, MK['leap'] + 5, 8)); loc = loc + Vector((-1.12, 0, 1.02)) * n; roll = rl0 - 15 * n; pit = pit - 9 * n; yaw = yaw + 14 * n                    # nudged upwards by the frog's fingertips
        return compose(loc, eul(pit, roll, yaw), sc), 0
    fr = frog_state(max(f, MK['VIN'])); base = compose(*frog_mat(fr)); up = o_back(pr(f, 349, 13), 1.5) if f >= 349 else 0; fl = bump(f, 349, 6, 15); pk = math.sin(math.pi * pr(f, 333, 14))
    l = CAPDN[0].lerp(CAPUP[0], up) + Vector((-.62, 0, .26)) * pk; r = [lerp(CAPDN[1][i], CAPUP[1][i], up) for i in range(3)]; r[1] += 21 * pk; r[0] -= 5 * fl; l = l + Vector((0, .02, .04)) * fl; land = base @ compose(l, eul(*r), lerp(CAPDN[2], CAPUP[2], cl(up)))
    kick = 9 * math.exp(-max(0, f - 326) / 6) * math.sin(max(0, f - 326) / 2.3) + 7 * math.exp(-max(0, f - 356) / 6) * math.sin(max(0, f - 356) / 2.3)
    if f >= MK['VIN']: return land, kick
    q = i_quad(pr(t, tau(MK['na']), TVIN - tau(MK['na']))); a, _ = cap_state(MK['na'] - .01); la, ra, sa = a.decompose(); lb, rb, sb = land.decompose(); return compose(la.lerp(lb, q), ra.slerp(rb, min(1, q * 1.15)), sa.lerp(sb, q)), 0
# ---------- running light ----------
SEC = (-26, 62)                                            # winning sector, degrees CCW from +x
def bead(f):
    """angle of the running light (deg, CCW): 2 1/4 turns clockwise, lands in the sector on the win beat"""
    k = 1 - (1 - pr(f, MK['durova'] - 3, MK['win'] - MK['durova'] + 3)) ** 2.6; return 90 + 360 * 2 + (18 - 90) + 0 - k * 0 - (360 * 2) * k - (0) if False else lerp(90 + 720, 18, k)
def leds(f, s):
    n = 72; a = np.arange(n) * 5.0; base = np.tile(np.array([.015, .05, .22]), (n, 1)); W = np.array([1.0, 1.0, 1.0]); CY = np.array(hexlin('#45D9FF')[:3]); GO = np.array(hexlin('#FFB405')[:3]); EL = np.array(hexlin('#3263EA')[:3]); on = smooth(pr(f, 42, 14))
    def comet(c0, wid, col, amp, dirn=-1): d = ((a - c0) * -dirn) % 360; return (np.exp(-d / wid)[:, None]) * col * amp
    if s in 'ABC':
        w = wheel(f); fl0 = (1 - smooth(pr(f, 43, 13))) * (f >= 36); base = base * on + (CY * 5 + W * 3) * fl0 + comet(90 + w * 2, 26, CY, 5 * on) + comet(270 + w * 2, 26, CY, 5 * on)
        if f >= 127: e = math.exp(-(f - 127) / 9); base = base * (1 - .7 * min(1, (f - 127) / 6)) + W * 9 * e + CY * (1.3 + .5 * math.sin(f / 5)) * (((np.arange(n) + (f // 5)) % 3) == 0)[:, None]
        return base
    if f < 186: return base * .6
    inS = ((a - SEC[0]) % 360) < (SEC[1] - SEC[0]); draw = np.clip((pr(f, 186, 18) * (SEC[1] - SEC[0]) - ((SEC[1] - a) % 360)) / 6 + 1, 0, 1); lit = inS * draw; t = tau(f)
    if f < 233: 
        base = base + lit[:, None] * CY * (3.2 + .8 * math.sin(f / 3))
        if f >= 200: c = bead(f); sp = abs(bead(f + .5) - bead(f - .5)); base = base + comet(c, 4 + sp * 1.7, W, 16 * smooth(pr(f, 200, 5)), -1)
        return base
    if f < 325: e = math.exp(-(t - 233) / 7); return GO * 14 * e + GO * 3.0 * ((((np.arange(n) + int(t // 3)) % 4) < 2)[:, None]) + lit[:, None] * CY * 1.5
    e = math.exp(-(f - 325) / 8); out = W * 12 * e + EL * 1.0 + CY * 2.2 * ((((np.arange(n) + int(f // 5)) % 6) < 2)[:, None]); u = pr(f, 352, 15)
    if 0 < u < 1:                                          # two lights climb both sides of the rim and meet under the diamond
        for sg in (-1, 1): out = out + comet(270 + sg * 180 * io_sine(u), 16, W, 16, sg)
    return out
# ---------- free drops that condense into the first big drop ----------
_dr = np.random.default_rng(9); CND = []
for _i in range(72):
    v = _dr.normal(size=3); v[1] *= .55; v /= np.linalg.norm(v); CND.append(dict(d=v, r0=_dr.uniform(2.4, 4.4), rad=_dr.uniform(.055, .20), t1=_dr.uniform(5, 22), dur=_dr.uniform(8, 14), sw=_dr.uniform(.7, 1.5) * (1 if _i % 5 else -1)))
CP = np.array((C0[0], -1.6, C0[2]))
def condense(f):
    """-> list of (pos, radius, stretch dir, stretch) and the main drop (centre, radii)"""
    out, vol = [], .05 ** 3
    for c in CND:
        t0 = c['t1'] - c['dur']; q = pr(f, t0, c['dur'])
        if q >= 1: vol += c['rad'] ** 3; continue
        if f <= t0: continue
        k = i_quad(q); ang = c['sw'] * (1 - q) ** 1.5; r = c['r0'] * (1 - k); v = c['d']; p = CP + np.array((v[0] * math.cos(ang) - v[2] * math.sin(ang), v[1], v[0] * math.sin(ang) + v[2] * math.cos(ang))) * r; out.append((p, c['rad'] * smooth(min(1, q * 3.2)), v, k))
    R = (vol ** (1 / 3)) * 1.95 * smooth(pr(f, 0, 5)); w = .16 * math.sin(f * .85) * math.exp(-((f - 12) / 16) ** 2) + .05 * math.sin(f * 1.7 + 1); an = smooth(pr(f, 19, 6)); rx = R * (1 - w * .5) * (1 + .10 * an); rz = R * (1 + w) * (1 + .10 * an); ry = R * (1 - w * .5) * (1 - .30 * an); return out, (CP + np.array((0, .9 * an, 0)), (rx, ry, rz))
FEET = Vector((-.10, -1.18, -3.42))
B1 = splash.Burst(C0 + np.array((0, -.4, 0)), (0, -1, 0), 84, 4, speed=(.10, .46), spread=(.45, 1.38), r=(.03, .15), g=(0, 0, -.0030), life=(18, 40), rb=1.0)
B2 = splash.Burst(FEET, (0, -.12, 1), 58, 11, speed=(.13, .40), spread=(.08, .85), r=(.030, .13), g=(0, 0, -.0125), drag=.020, life=(34, 60), rb=.75, delay=2.5)
B3 = splash.Burst(FEET, (0, -.25, 1), 74, 23, speed=(.12, .42), spread=(.25, 1.20), r=(.03, .14), g=(0, 0, -.0115), drag=.022, life=(22, 42), rb=1.25, delay=2.0)
BG = splash.Burst((C0[0] + 1.0, -1.3, 1.3), (-.15, -.5, .7), 54, 31, speed=(.08, .30), spread=(.1, 1.5), r=(.018, .055), g=(0, 0, -.0050), drag=.035, life=(40, 70), rb=1.6, delay=3.0)
class Film:
    def __init__(s, hi=True):
        s.hi = hi; reset(); world_studio(world.BOX, strength=.8); s.L = world.lights(); s.W = world.World(); s.P = portal.Portal('deep'); s.logo = logo3d.Logo(); s.logo.root.location = LROOT; s.logo.root.scale = (LS,) * 3; s.hand = logo3d.Handle(s.logo.m); s.hand.root.location = (-.02, -2.3, -4.42); s.hand.root.scale = (.80,) * 3
        h = .020 if hi else .034; s.fw = frog.Frog('FrogW', h=.026 if hi else .034); s.fw.set_body(dict(frog.SIT)); s.fw.root.parent = s.W.pads[0][0]; s.fw.root.location = (0, .05, 0); s.fh = frog.Frog('FrogH', h=h); s.key_ = None
        s.capw = cap3d.build('CapW', hi=False); s.items = []; order = ['cap', 'heart', 'bear', 'shard', 'peach', 'potion', 'ringbox', 'ball', 'knife']
        for i, k in enumerate(order):
            e = s.capw['root'] if k == 'cap' else gifts3d.ALL[k](); e.parent = s.W.pads[i + 1][0]; e.scale = (.98,) * 3 if k == 'cap' else (1.0,) * 3; e.location = (0, .1, .36 if k == 'cap' else .03); e.rotation_quaternion = eul(0, 0, dict(cap=-24, knife=8, heart=0, bear=6).get(k, -10)); s.items.append(e)
        s.caph = cap3d.build('CapH', hi=hi); s.cam = camera((0, -D0, 0), (0, 0, 0), lens=45, fstop=.1, focus=D0); s.gold = simple('g_drop', '#FFC02E', rough=.12, metal=1.0, emit=hexlin('#FF9A00'), emit_s=.15); s.tl = [area(f'tun{i}', (C0[0] + x, y, C0[2] + z), (C0[0], y - 1.5, C0[2]), 2.2, 0, c, spread=120) for i, (x, y, z, c) in enumerate(((-2.6, 20, 3.0, (.55, .75, 1)), (3.0, 14.5, 2.4, (.35, .85, 1)), (-3.0, 9, 2.6, (1, 1, 1)), (2.6, 4.5, 3.0, (.6, .8, 1))))]; s.face = area('face', (1.2, -9, -4.6), (-.1, -1.5, -.6), 2.4, 0, (1, .93, .88), spread=60); s.sweep = area('sweep', (0, -8, 3), (0, 0, 1), .5, 0, (1, 1, 1), size_y=7); s.tmp = []
        s.lc = bpy.data.collections.new('sweep_recv'); [s.lc.objects.link(o) for o in [s.caph['root']] + list(s.caph['root'].children_recursive) if o.type != 'EMPTY']; s.sweep.light_linking.receiver_collection = s.lc; s.lg = bpy.data.collections.new('sweep_logo'); [s.lg.objects.link(o) for o in s.logo.root.children_recursive if o.type != 'EMPTY']
        s.fc = bpy.data.collections.new('face_recv'); [s.fc.objects.link(o) for o in list(s.fh.root.children_recursive) + list(s.caph['root'].children_recursive) if o.type != 'EMPTY' and o is not s.fh.body]; s.face.light_linking.receiver_collection = s.fc
        s.groups = {k: [o] + list(o.children_recursive) for k, o in (('car', s.W.car), ('ptr', s.W.ptr), ('fh', s.fh.root), ('caph', s.caph['root']), ('logo', s.logo.root), ('hand', s.hand.root))}
    def show(s, k, on):
        for o in s.groups[k]:
            if o.type != 'EMPTY': o.hide_render = not on
        if k == 'fh' and s.fh.body: s.fh.body.hide_render = not on
        if k == 'car' and s.fw.body: s.fw.body.hide_render = not on
    def key(s, ob, fn, f, dt=.25):
        ob.animation_data_clear(); ob.rotation_mode = 'QUATERNION'; pq = None
        for q in (f - dt, f, f + dt):
            l, r, c = fn(q); r = r.copy()
            if pq is not None and r.dot(pq) < 0: r.negate()
            pq = r; ob.location = l; ob.rotation_quaternion = r; ob.scale = c if hasattr(c, '__len__') else (c,) * 3
            for p in ('location', 'rotation_quaternion', 'scale'): ob.keyframe_insert(p, frame=q)
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    def set(s, f):
        sh = shot(f); W = s.W; sc = bpy.context.scene; t = tau(f)
        for a in [a for a in bpy.data.actions if a.users == 0]: bpy.data.actions.remove(a)
        for o in s.tmp:
            if o: me = o.data; bpy.data.objects.remove(o, do_unlink=True); bpy.data.meshes.remove(me)
        s.tmp = []
        # camera
        def cf(q): l, tg, r, fo, fs = cam(q, sh); return l, (tg - l).to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), math.radians(r)), 1
        s.key(s.cam, cf, f); _, _, _, fo, fs = cam(f, sh); s.cam.data.dof.focus_distance = fo; s.cam.data.dof.aperture_fstop = fs
        # visibility
        wheel_on = sh in 'ABC' and f >= 26; s.show('car', wheel_on); s.show('ptr', wheel_on and f >= 44); s.show('fh', sh == 'D' and f >= 182); s.show('caph', sh == 'D'); s.show('logo', f >= 29); s.show('hand', f >= HF); W.root.hide_render = False
        for o in [W.tunnel, W.end] + [r[0] for r in W.rings]: o.hide_render = f < 26
        tk = bpy.data.objects['track']; tk.hide_render = W.led.hide_render = f < 36
        for o in (tk, W.led):
            if o: k_ = o_back(pr(f, 36, 13), 1.2); piv = Vector(C0); o.matrix_world = Matrix.Translation(piv) @ Matrix.Diagonal((k_, 1, k_, 1)) @ (Matrix.Translation(-piv) if o is W.led else Matrix.Translation((0, .045, 0)) @ Matrix.Rotation(math.pi / 2, 4, 'X'))
        # wheel, pointer
        if wheel_on:
            s.key(W.car, lambda q: (Vector((C0[0], 4.0 + 3.2 * (1 - smooth(pr(q, 30, 18))), -2.35)), eul(0, 0, wheel(q)), 1), f)
            def pf(q): w = wheel(q); ph = ((w + 6) / 36) % 1.0; sp = abs(wheel(q - .5) - wheel(q + .5)); d = min(1, sp / 2.5) * 20 * ph ** 2 if q < 127 else 0; pop = o_back(pr(q, 44, 14), 1.6); b = .07 * math.sin(q / 9); pk = .22 * math.exp(-max(0, q - 127) / 5) * math.cos(max(0, q - 127) / 2.6) if q >= 127 else 0; return Vector((C0[0], -.75, .82 + b * .6 - pk)), eul(0, d, 0), max(.001, 1.35 * pop)
            s.key(W.ptr, pf, f); st = smooth(pr(f, 127, 5)); s.fw.root.scale = [.80 * (1 + .13 * st + .10 * math.exp(-max(0, f - 127) / 5) * math.sin(max(0, f - 127) / 2.4) * (f >= 127))] * 3
            bl = math.sin(math.pi * pr(f, 136, 8)); lk = smooth(pr(f, 143, 7)); s.fw.set_face(look=(lerp(0, 0, lk), lerp(0, 8, lk)), lid=(.12 + .88 * bl,) * 2); s.fw.root.rotation_quaternion = eul(-6 * lk, 5 * math.sin(math.pi * pr(f, 143, 12)), 0)
            for i, (e, m) in enumerate(W.pads): n = m.node_tree.nodes['Emission']; hot = st if i == 0 else 0; n.inputs[0].default_value = [lerp(a, b, hot) for a, b in zip(hexlin('#3263EA'), hexlin('#FFC405'))]; n.inputs[1].default_value = lerp(2.0, 9.0, hot) * (1 if i == 0 else 1 - .7 * st)
        # LEDs, tunnel light, spots
        W.set_leds(leds(f, sh)); p = 0
        for f0, a, d in ((26, 1.6, 9), (53, .5, 7), (79, .5, 6), (105, .4, 6), (127, 1.4, 9), (156, .5, 7), (181, .7, 7), (207, .5, 7), (233, 1.8, 9), (325, 2.0, 10), (350, 1.3, 9), (370, .8, 7)): p += a * math.exp(-(f - f0) / d) if f >= f0 else 0
        dim = 1 - .5 * smooth(pr(f, 127, 8)) if sh == 'C' else (.55 if f < 181 else 1.0); dim *= 1 - .45 * smooth(pr(f, 253, 12)) * (1 - smooth(pr(f, 322, 3)))
        for i, (o, m, st) in enumerate(W.rings): m.node_tree.nodes['Emission'].inputs[1].default_value = st * (dim + p * (.6 + .4 * math.sin(i * 2.1 + f * .4)))
        W.dust.location = (C0[0], 1.5 - t * .006, C0[2]); W.dust.rotation_quaternion = eul(0, t * .10, 0); W.dust_o.hide_render = f < 26
        W.endm.node_tree.nodes['Emission'].inputs[1].default_value = 1.6 * (dim + 1.2 * p); ck = smooth(pr(f, 125, 6)) * (sh == 'C'); W.cone.hide_render = ck < .01; W.cone_k.default_value = .38 * ck * (1 + .8 * math.exp(-max(0, f - 127) / 7)); s.L['top'].data.energy = 420 * (1 + 2.2 * smooth(pr(f, 127, 6)) * (sh == 'C')) * (1 if sh != 'D' else .6)
        for l_ in s.tl: l_.data.energy = 650 * smooth(pr(f, 156, 4)) * (1 - pr(f, 178, 6)) * (sh == 'D')
        s.face.data.energy = 210 * smooth(pr(f, 346, 12)) + (60 * smooth(pr(f, 196, 10)) * (1 - smooth(pr(f, 318, 6))) if sh == 'D' else 0)
        s.L['key'].data.energy = 1950 * (.50 if sh == 'B' else 1); s.L['fill'].data.energy = 420 * (.45 if sh == 'B' else 1)
        # portal liquid
        S = ring_dict(f); bl = []
        if f < 26:
            dr, (c, r) = condense(f); near = [x for x in dr if np.linalg.norm(x[0] - c) < max(r) + 1.0]; far = [x for x in dr if np.linalg.norm(x[0] - c) >= max(r) + 1.0]
            if max(r) > .03: bl = [sdf.ell(c, np.maximum(r, .03))] + [sdf.cap(x[0], x[0] + (x[0] - c) * .10 * x[3], x[1], x[1] * .6) for x in near if x[1] > .02]
            if bl: s.P.set(None, h=.035 if s.hi else .05, blobs=bl); s.P.ring.hide_render = False
            elif s.P.ring: s.P.ring.hide_render = True
            if far: d2, _ = condense(f + .5); P_ = np.array([x[0] for x in far]); V_ = np.array([(c - x[0]) * .10 * x[3] for x in far]); s.tmp.append(splash.drops_mesh('dr', P_, V_, np.array([x[1] for x in far]), s.P.mat))
        else:
            a = f - 26
            if a < 24:                                     # opening crown rides on the growing rim
                H = 1.75 * math.sin(math.pi * min(1, ((a + 1.2) / 24)) ** .62) * (1 - pr(a, 14, 10)); cp, _ = splash.crown(C0 + np.array((0, .05, 0)), (0, -1, 0), S['R'] + .05, S['R'] + .22 + 1.15 * smooth(pr(a, 0, 8)) * (1 - .93 * smooth(cl((S['R'] - 1.6) / 2.3))), max(.05, H), thick=lerp(.075, .035, pr(a, 0, 8)), rim=lerp(.13, .085, pr(a, 0, 12)), nf=19, flen=1.05 * smooth(pr(a, 0, 7)) * (1 - .72 * smooth(cl((S['R'] - 1.9) / 2.0))) * (1 - pr(a, 13, 10)), seed=6); bl += cp
            if sh == 'D':
                a2 = t - MK['leap']
                if 0 <= a2 < 32 and f < MK['VIN']:         # take-off: crown and strands, hang in the air when time stops
                    H = 1.35 * math.sin(math.pi * min(1, (a2 + 1.5) / 33) ** .72); cp, _ = splash.crown(FEET, (0, -.10, 1), .62 + .034 * a2, .62 + .034 * a2 + .75 * smooth(pr(a2, 0, 13)), max(.05, H), thick=.042 * (1 - .8 * smooth(pr(a2, 22, 9))), rim=.082 * (1 - .9 * smooth(pr(a2, 21, 9))), nf=15, flen=.95 * smooth(pr(a2, 0, 10)) * (1 - smooth(pr(a2, 20, 9))), seed=14); bl += cp
                    L = frog_state(f); M_ = compose(*frog_mat(L)); po = frog.mixpose(frog.SIT, frog.LEAP, L['mix']); br = smooth(pr(a2, 7, 9))
                    if a2 < 26:
                        for i, (nm, x0) in enumerate((('toL', -1.05), ('toR', .95), ('toL', -.55), ('toR', .45))):
                            top = M_ @ (Vector(po[nm]) + Vector((.10 * (i > 1) * (-1 if i % 2 else 1), -.05, -.12))); bot = FEET + Vector((x0, -.05, .12)); bl += splash.strand(bot, top, .20, .085, sag=.10, neck=.30, beads=4, broken=br * (.75 if i in (0, 3) else .45 * (a2 > 10)), seed=i + 3)
                a3 = f - MK['VIN']
                if 0 <= a3 < 19: H = 1.30 * math.sin(math.pi * min(1, (a3 + 2) / 24) ** .60); w_ = 1 - smooth(pr(a3, 9, 10)); rb = (1.10 + .055 * min(a3, 10)) * (.80 + .20 * w_); cp, _ = splash.crown(FEET, (0, -.22, 1), rb, rb + .95 * smooth(pr(a3, 0, 9)) * (.35 + .65 * w_), max(.03, H * (.3 + .7 * w_)), thick=.045 * w_ + .004, rim=.090 * w_ + .004, nf=18, flen=1.0 * smooth(pr(a3, 0, 6)) * (1 - pr(a3, 9, 9)), seed=27); bl += cp
            s.P.set(S, h=.045 if s.hi else .065, blobs=bl)
            for B, a, m in ((B1, f - 26, s.P.mat), (B2, t - MK['leap'], s.P.mat), (B3, f - MK['VIN'], s.P.mat), (BG, t - 233, s.gold)):
                if 0 <= a < 75 and (B is not B2 and B is not BG or sh == 'D'): P_, V_, R_ = B.at(a); vs = (tau(f + .5) - tau(f - .5)) if B in (B2, BG) else 1.0; s.tmp.append(splash.drops_mesh('dr', P_, V_ * vs, R_, m, stretch=1.6 / max(vs, .3) if vs < .3 else 1.6))
        # logo
        if f >= 29:
            for i, (e, rest, ch) in enumerate(s.logo.items): s.key(e, lambda q, i=i, rest=rest: letter(i, rest, q, sh), f)
        if f >= HF:
            for i, (e, rest, ch) in enumerate(s.hand.items): s.key(e, lambda q, i=i, rest=rest: hletter(i, rest, q), f)
        # hero frog and cap
        if sh == 'D':
            L = frog_state(f)
            if f >= 182:
                kk = (round(L['mix'], 3), round(L['smile'], 2), f >= MK['VIN']); 
                if kk != s.key_: p_ = frog.mixpose(frog.SIT, frog.LEAP, L['mix']); p_['smile'] = L['smile']; p_['crown'] = 1.0 * (f >= MK['VIN']); s.fh.set_body(p_); s.key_ = kk
                s.fh.set_face(look=L['look'], lid=(L['lid'],) * 2, low=(L['low'],) * 2); s.key(s.fh.root, lambda q: frog_mat(frog_state(q)), f); s.fh.body.hide_render = False
            if s.fh.body and s.fh.body.name not in s.fc.objects: s.fc.objects.link(s.fh.body)
            wd = (cam(f, sh)[0] - cap_state(f)[0].translation).length; [setattr(w_, 'default_value', lerp(.20, 1, smooth(cl((19.5 - wd) / 6)))) for w_ in s.caph['weave']]
            g_ = smooth(pr(f, 298, 9)) * (1 - smooth(pr(f, 326, 12)))                      # no mirror-white faces while the letters fly home
            for k_, r0 in (('win', .20), ('drp', .22), ('plate', .28)): b_ = s.logo.m[k_].node_tree.nodes['Principled BSDF'].inputs; b_['Roughness'].default_value = lerp(r0, .60, g_); b_['Coat Weight'].default_value = 1 - .92 * g_; b_['Specular IOR Level'].default_value = .5 * (1 - .8 * g_)
            _, kick = cap_state(f); s.key(s.caph['root'], lambda q: cap_state(q)[0].decompose(), f); v = s.caph['visor']; v.rotation_mode = 'XYZ'; v.rotation_euler = (math.radians(-kick), 0, 0)
            sw = bump(f, 158, 10, 14) + bump(f, 203, 7, 12) * .8 + bump(f, 364, 6, 14) * .7; s.sweep.data.energy = (900 if f < 340 else 520) * sw; s.sweep.light_linking.receiver_collection = s.lg if f > 340 else s.lc; k = pr(f, 156, 26) if f < 190 else pr(f, 203, 19) if f < 240 else pr(f, 364, 20); loc = Vector((lerp(-5, 5, k), -7, 2.6)); s.sweep.location = loc; s.sweep.rotation_quaternion = (Vector((-.1, 0, 1.2)) - loc).to_track_quat('-Z', 'Y')
        else: s.sweep.data.energy = 0
        sc.frame_set(int(f))
def setup_render(w, h, spp, thr=.03, blur=True):
    s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.film_transparent = True; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = thr; c.adaptive_min_samples = max(8, spp // 4)
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE' if spp >= 32 else 'FAST'; c.max_bounces = 7; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.transmission_bounces = 6; c.transparent_max_bounces = 8; c.caustics_reflective = False; c.caustics_refractive = False; c.blur_glossy = .6; c.sample_clamp_indirect = 5; c.sample_clamp_direct = 30
    r.use_motion_blur = blur; r.motion_blur_shutter = .5; r.motion_blur_position = 'CENTER'; r.use_persistent_data = False; s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '8'; r.image_settings.compression = 15; r.dither_intensity = 1.0; c.pixel_filter_type = 'BLACKMAN_HARRIS'
