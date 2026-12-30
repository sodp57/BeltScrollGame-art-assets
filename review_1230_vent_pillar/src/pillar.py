"""분출구 불기둥 다시 그림(생성 0). A = 굵은 용암 분수, B = 터지는 분출. 연기는 review_1230_vent_bridge/src/vent.py 것 그대로.
112x124, 30fps, 20장, 기준점 (56,112) - 폭만 넓어짐(튀는 조각), 시간·판정은 그대로. 색 = 흐르는 용암 pal.png"""
import sys, os, json, math
import numpy as np
from PIL import Image
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); AA = os.path.join(HERE, '..', '..')
sys.path.insert(0, AA + '/review_1230_vent_bridge/src'); import vent as V
PAL = np.array(Image.open(AA + '/review_1230_lava_flow/game/lava_flow/pal.png').convert('RGB'))[0]
PAL = np.vstack([PAL, [(255, 226, 140), (255, 246, 210)]])      # 18·19 = 터지는 순간만
W, H, N, OX, OY = 112, 124, 20, 56, 112
YY, XX = np.mgrid[0:H, 0:W]; X, Y = XX - OX, OY - YY          # Y = 바닥에서 위로
rs = np.random.default_rng(12)
def n2(cx, cy, w=W, h=512):
    im = Image.fromarray((rs.random((h // cy + 3, w // cx + 3)) * 255).astype('uint8')); return np.asarray(im.resize((w + 2 * cx, h + 2 * cy), Image.BICUBIC))[:h, :w] / 255
TEX = n2(4, 13) * .6 + n2(3, 6) * .4                            # 세로로 늘어난 결(위로 흐름)
CR = n2(5, 8)                                                  # 식은 껍질
_l = rs.random(4096)
def n1(v): i = math.floor(v); f = v - i; f = f * f * (3 - 2 * f); return _l[i % 4096] * (1 - f) + _l[(i + 1) % 4096] * f

class Field:
    def __init__(s): s.D = np.full((H, W), -9.); s.heat = np.zeros((H, W)); s.flow = np.zeros((H, W)); s.nx = np.zeros((H, W))
    def disc(s, x, y, r, heat=0., flow=0.):
        d = r - np.hypot(X - x, Y - y); m = d > s.D; s.D[m] = d[m]; s.heat[m] = heat; s.flow[m] = flow; s.nx[m] = ((X - x) / max(r, .5))[m]
    def paint(s, g):
        s.D[Y < -6.2 * np.sqrt(np.clip(1 - (X / 21) ** 2, 0, 1))] = -9      # 앞쪽은 웅덩이 타원 안에서 끝남
        b = s.D > 0; D = s.D; yi = (YY + s.flow.astype(int)) % 512; t = TEX[yi, XX]; c = CR[yi, XX]
        v = 12.6 + np.clip(D, 0, 5) * .55 + (t - .5) * 5.5 + s.heat - np.clip(s.nx, 0, 1) * 1.3      # 오른쪽은 살짝 그늘
        v = np.where((c < .27) & (D > .8) & (D < 5) & (s.heat < 1.2), 9 + (t > .5), v)                   # 떠오르는 껍질 조각
        edge = b & (D < 1.0); v = np.where(edge, np.minimum(v - 2.2, 11.4), v)                      # 진한 테두리 대신 검붉은 가장자리 한 칸
        g[b] = np.minimum(np.clip(np.round(v), 4, 19), np.where(s.heat > 2, 19, 17))[b]

def ground(g, t, R, seed):
    """부푼 바닥 → 퍼진 웅덩이 → 식으며 줄어듦. 둘레는 붉은 빛 조각"""
    k = [.55, .9, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, .98, .94, .86, .74, .58, .4, .22, 0][t]
    if not k: return
    a = np.arctan2(Y * 3.2, X); wob = 1 + .12 * np.sin(a * 5 + seed) + .08 * np.sin(a * 9 + seed * 2)
    q = np.hypot(X, Y * 3.2) / (R * k * wob); cool = max(0, t - 11) * .75
    halo = (q < 1.32) & (q >= 1) & ((XX + 2 * YY + t // 2) % 4 == 0); g[halo & (g == 0)] = 6 if 1 <= t <= 13 else 4
    m = q < 1; tx = TEX[(YY * 3 + 200) % 512, (XX + t // 2) % W]
    v = 14.6 - q * 3.2 + (tx - .5) * 5 - cool; v = np.where(q > .88, 9 - cool * .4, v); g[m] = np.clip(np.round(v), 3, 16)[m]

def dome(F, t):
    if t == 0: 
        for x, r in ((-7, 4.5), (0, 7.5), (7, 5)): F.disc(x, 0, r, .3)

def chunks(g, t, C):
    """포물선으로 나는 덩어리: 날수록 식어 검붉어지고, 바닥에 닿으면 납작한 자국"""
    for (b, x0, y0, vx, vy, r, gr, crust) in C:
        e = t - b
        if e < 0: continue
        px = lambda q: x0 + vx * q; py = lambda q: y0 + vy * q - gr * q * q / 2
        land = (vy + math.sqrt(max(0, vy * vy + 2 * gr * y0))) / gr
        if e >= land:
            s = e - land
            if s < 5: 
                w = r * (1.5 - s * .12); m = (np.abs(X - px(land)) <= w) & (np.abs(X - px(land)) <= w * np.where(Y == 0, 1, .6)) & (Y <= 0) & (Y > -2) & (g == 0); g[m] = max(4, round(11 - s * 1.6))
            continue
        tail = 2 if crust else 8
        for j in range(tail, -1, -1):
            q = e - j * .13
            if q < 0: continue
            rr = r * (1 - j * (.12 if crust else .09)); d = rr - np.hypot(X - px(q), Y - py(q)); m = d > 0
            base = 15.5 - e * .75 - j * .45
            v = np.where(d < 1, base - 2.5, base)
            if crust: v = np.where(TEX[(YY + int(e * 7)) % 512, XX] > .5, 13.5 - e * .4, 6 - (d < 1) * 2)          # 돌 조각: 검은 껍질 + 달아오른 틈
            g[m] = np.clip(np.round(v), 2, 17)[m]

def strand(F, t, x0, lean, hmax, delay, w, seed, fall=8.5, dur=9., heat=0.):
    e = t - delay
    if e < 0: return
    up = min(1, (e + .9) / 3.1); top = hmax * (1 - (1 - up) ** 2)
    if t > fall: top = hmax * max(0, 1 - ((t - fall) / dur) ** 1.25)
    top += (n1(t * .9 + seed) - .5) * 5
    if top < 2: return
    slim = 1 - max(0, t - fall) * .062; y = 0.
    while y < top:
        f = y / hmax; tip = (top - y); lump = n1((y - t * 7.5) / 8 + seed * 9) 
        r = w * slim * (1.42 * (1 - f) ** 2 + .72 - .16 * f) * (.68 + .62 * lump)
        if tip < 7: r *= .62 + .38 * math.sin(tip / 7 * math.pi / 2)
        x = x0 * (1 - .55 * min(1, f * 1.6)) + lean * f ** 2.6 + math.sin(y * .085 - t * .75 + seed) * 1.8 * f
        if not (t > 11 and y > 9 and lump < .16 + (t - 11) * .07): F.disc(x, y, max(r, .9), heat + .5 * (1 - f), t * 7.5 + seed * 40)      # 무너질 때 덩어리로 끊어짐
        y += 1.4

def jet(F, t, b, dur, x0, y0, vx, vy, gr, w, seed, heat=0.):
    """뿜는 동안 이어지고, 멎으면 떨어져 나와 휘어 떨어지는 줄기"""
    tau = b
    while tau < b + dur:
        q = t - tau; tau += .07
        if q < 0: continue
        y = y0 + vy * q - gr * q * q / 2; x = x0 + vx * q * (1 + q * .02)
        if y < 0: continue
        k = (tau - b) / dur; lump = n1(tau * 2.6 + seed * 7); rr = w * (.55 + .75 * lump) * (.55 + .45 * math.sin(min(1, k * 1.6 + .12) * math.pi / 2)) * max(.35, 1 - q * .055)
        if q > 5 and lump < .18 + (q - 5) * .05: continue                  # 멀리 가면 방울로 끊어짐
        F.disc(x, y, max(rr, .9), heat - q * .28, seed * 40 + tau * 14)

def flash(F, t, R):
    """터지는 순간 한두 장만 희게"""
    k = {1: 1., 2: .5}.get(t, 0)
    if k: q = np.hypot(X, (Y - 5) / 1.7) / (R * k) + (TEX[(YY * 2 + 90) % 512, XX] - .5) * 1.3; F.heat += np.clip(1.25 - q, 0, 1) * 7.5

def jet(F, t, b, dur, x0, y0, vx, vy, gr, w, seed, heat=0.):
    """뿜는 동안 이어지고, 멎으면 떨어져 나와 휘어 떨어지는 줄기"""
    tau = b
    while tau < b + dur:
        q = t - tau; tau += .07
        if q < 0: continue
        y = y0 + vy * q - gr * q * q / 2; x = x0 + vx * q * (1 + q * .02)
        if y < 0: continue
        k = (tau - b) / dur; lump = n1(tau * 2.6 + seed * 7); rr = w * (.55 + .75 * lump) * (.55 + .45 * math.sin(min(1, k * 1.6 + .12) * math.pi / 2)) * max(.35, 1 - q * .055)
        if q > 5 and lump < .18 + (q - 5) * .05: continue                  # 멀리 가면 방울로 끊어짐
        F.disc(x, y, max(rr, .9), heat - q * .28, seed * 40 + tau * 14)

def flash(F, t, R):
    """터지는 순간 한두 장만 희게"""
    k = {1: 1., 2: .55}.get(t, 0)
    if k: m = np.hypot(X / 1.0, (Y - 7) / 1.5) < R * k * (1 + .35 * np.sin(np.arctan2(Y - 7, X) * 7)); F.heat[m] += 5.5

def jet(F, t, b, dur, x0, y0, vx, vy, gr, w, seed, heat=0.):
    """뿜는 동안 이어지고, 멎으면 떨어져 나와 휘어 떨어지는 줄기"""
    tau = b
    while tau < b + dur:
        q = t - tau; tau += .07
        if q < 0: continue
        y = y0 + vy * q - gr * q * q / 2; x = x0 + vx * q * (1 + q * .02)
        if y < 0: continue
        k = (tau - b) / dur; lump = n1(tau * 2.6 + seed * 7); rr = w * (.55 + .75 * lump) * (.55 + .45 * math.sin(min(1, k * 1.6 + .12) * math.pi / 2)) * max(.35, 1 - q * .055)
        if q > 5 and lump < .18 + (q - 5) * .05: continue                  # 멀리 가면 방울로 끊어짐
        F.disc(x, y, max(rr, .9), heat - q * .28, seed * 40 + tau * 14)

def crown(F, t, n, R, hh, seed):
    """바닥에서 옆으로 튀는 낮은 왕관"""
    e = t - .6
    if not 0 < e < 6.5: return
    for k in range(n):
        a = (k - (n - 1) / 2) / ((n - 1) / 2); sp = .8 + .4 * n1(k * 3.3 + seed)
        for q in np.linspace(0, 1.7, 9):
            z = e - q
            if z < 0: continue
            x = a * (5 + R * sp * z / 5); y = hh * sp * (1 - .35 * abs(a)) * (z / 2.6) * (2 - z / 2.6)
            if y > 0: F.disc(x, y, 2.3 - q * .5 - e * .12, 0, 30 * k)

def A(t):
    g = np.zeros((H, W), int); F = Field()
    if t < 19: ground(g, t, 19, 1.)
    dome(F, t); crown(F, t, 8, 15, 10, 1)
    for q in JA: jet(F, t, *q)
    for s in ((-7, -5, 62, 1.0, 5.4, 1), (7, 6, 68, .9, 5.4, 2), (-3, -3, 84, .7, 6.0, 3), (3, 2, 92, .6, 6.2, 4)): strand(F, t, *s)
    flash(F, t, 8); F.paint(g); chunks(g, t, CA); return g
def B(t):
    g = np.zeros((H, W), int); F = Field()
    if t < 19: ground(g, t, 20, 2.4)
    dome(F, t); crown(F, t, 10, 24, 14, 4)
    for q in JB: jet(F, t, *q)
    for s in ((-7, -8, 34, .8, 5.6, 11), (7, 9, 38, .8, 5.6, 12), (-3, -4, 60, .5, 6.2, 13), (3, 3, 74, .5, 5.4, 14)): strand(F, t, *s, fall=7.5, dur=9.5)
    flash(F, t, 11); F.paint(g); chunks(g, t, CB); return g

r = np.random.default_rng(8)
def sg(k): return -1 if k % 2 else 1
# 줄기: (시작 장, 뿜는 길이, x, y, 옆/장, 위/장, 중력, 굵기, 씨)
JA = [(2.2 + k * .62, 2.6, sg(k) * r.uniform(1, 4), 58 + r.uniform(0, 14), sg(k) * r.uniform(1.0, 3.0), r.uniform(10.5, 12.8), 2.5, r.uniform(2.6, 3.5), 20 + k) for k in range(9)]
JB = [(.5 + (k % 3) * .25, 2.0, sg(k) * 3, 2, sg(k) * (.7 + k * .52), 28.5 - k * 1.9, 4.2, 4.4 - k * .16, 40 + k) for k in range(10)] \
   + [(4.2 + (k % 3) * .4, 2.2, sg(k) * 3, 6, sg(k) * (1.0 + k * .6), 25.5 - k * 2.0, 4.0, 3.8 - k * .1, 60 + k) for k in range(8)]
# 덩어리: (태어나는 장, x, y, 옆/장, 위/장, 반지름, 중력, 돌 조각?)
CA = [(3 + k * .55, sg(k) * r.uniform(1, 6), r.uniform(70, 86), sg(k) * r.uniform(1.2, 3.2), r.uniform(5, 9), r.uniform(1.2, 2.2), 2.4, False) for k in range(10)] \
   + [(1.2, sg(k) * 5, 5, sg(k) * r.uniform(2.2, 4.2), r.uniform(12, 17), r.uniform(1.5, 2.2), 3.4, True) for k in range(4)]
CB = [(1 + (k % 3) * .4, sg(k) * r.uniform(1, 7), r.uniform(6, 16), sg(k) * r.uniform(1.6, 4.4), r.uniform(15, 25), r.uniform(1.9, 3.4), 3.7, True) for k in range(9)] \
   + [(3 + k * .6, sg(k) * r.uniform(2, 9), r.uniform(60, 82), sg(k) * r.uniform(1.6, 3.2), r.uniform(3, 8), r.uniform(1.1, 2.0), 2.6, False) for k in range(8)]

def frames(fn):
    out = []
    for t in range(N):
        im = Image.new('RGBA', (W, H))
        if t < N - 1:
            im.alpha_composite(Image.fromarray(V.smoke(t)), (OX - V.OX, OY - V.OY)); g = fn(t); a = np.zeros((H, W, 4), 'uint8'); m = g > 0; a[m, :3] = PAL[g[m]]; a[m, 3] = 255
            im.alpha_composite(Image.fromarray(a)) 
        out.append(im)
    return out

if __name__ == '__main__':
    old = [Image.open(AA + f'/review_1230_vent_bridge/game/vfx/vent_burst/f{i:02d}.png') for i in range(N)]; S = [('now', old)]
    for nm, fn in (('a', A), ('b', B)):
        F = frames(fn); d = f'{HERE}/../game/{nm}/vent_burst'; P = [np.asarray(f) for f in F]
        for i, f in enumerate(F): f.save(f'{d}/f{i:02d}.png')
        json.dump({"animation": "vent_burst", "fps": 30, "speed_fps": 30.0, "loop": False, "durations": [1.0] * N, "duration_ms": 666.7, "frame_size": [W, H], "origin_in_frame": [OX, OY],
                   "opaque_px": [int((p[..., 3] > 0).sum()) for p in P], "scale": 3, "recipe": "art-assets review_1230_vent_pillar/src/pillar.py", "note": "FloorVent eruption; origin = vent centre on the floor; hit ~f02-f12"}, open(d + '/timing.json', 'w'), indent=1)
        cut = [i for i, p in enumerate(P) if p[0, :, 3].any() or p[:, 0, 3].any() or p[:, -1, 3].any()]
        lo = [int((lambda c: c.max() - c.min() + 1)(np.nonzero(p[92:108, :, 3].any(0))[0])) if p[92:108, :, 3].any() else 0 for p in P]
        hi = [int(OY - np.nonzero(((p[..., 0].astype(int) - p[..., 2]) > 90).sum(1) > 2)[0].min()) if (((p[..., 0].astype(int) - p[..., 2]) > 90).sum(1) > 2).any() else 0 for p in P]
        print(nm, '잘림', cut, '\n  밑 폭(칸, 판정 32)', lo, '\n  불 높이', hi); S.append((nm, F))
    o = Image.new('RGB', (2000, 6 * 262), (58, 44, 42))
    for j, (n, F) in enumerate(S[1:]):
        for i, f in enumerate(F): 
            if i == 19: continue
            k = i; q = f.resize((224, 248), 0).crop((12, 0, 212, 248)); o.paste(q, (k % 10 * 200, (j * 2 + k // 10) * 262), q)
    o.crop((0, 0, 2000, 4 * 262)).save('C:/temp/lavafx/pil.png')
