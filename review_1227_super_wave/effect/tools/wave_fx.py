"""검기 파도(슈퍼 피니셔) + 커맨드 기공파: 모양 3 x 화려함 3 x 색표. BSG에는 쓰지 않음.
usage: python wave_fx.py <출력 폴더>"""
import sys; sys.dont_write_bytecode = True
import os, json, math
import numpy as np
from PIL import Image
sys.path.insert(0, 'C:/GameDev/BeltScrollGame/art_preview/vfx/tools')
import weapon_trail as WT
hx = WT.hx
RAMPS = dict(WT.RAMPS)
RAMPS['none0'] = [hx(c) for c in ("#5d6168", "#8a8f96", "#a9adb3", "#c8ccd2", "#ffffff")]
RAMPS['none1'] = [hx(c) for c in ("#1f4a8c", "#3f7fd0", "#6eb0ff", "#bcdcff", "#ffffff")]
RAMPS['none2'] = [hx(c) for c in ("#8a5a10", "#d89a20", "#ffd65a", "#ffeea8", "#ffffff")]
RAMPS['lightning'] = WT.RAMPS['lightning']
W, H, OX, OY = 336, 184, 88, 172            # 큰 파도 캔버스, 발 기준점

def crv(P, n):
    """Catmull-Rom"""
    P = np.array(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); m = len(P) - 3
    u = np.linspace(0, m - 1e-6, n); i = u.astype(int); t = (u - i)[:, None]; a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]
    return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
# 높이 1인 파도. 앞면은 바닥(0,0)에서 파였다가 마루가 앞으로 말림
FR0 = [(0, 0), (-.03, .2), (-.06, .42), (-.11, .64), (-.19, .84), (-.3, 1.0)]                                     # 막 일어선 초승달
BK0 = [(-.34, 0), (-.29, .2), (-.27, .42), (-.27, .64), (-.28, .84), (-.3, 1.0)]
FR1 = [(0, 0), (-.17, .07), (-.3, .25), (-.34, .5), (-.27, .73), (-.13, .86), (-.01, .83), (.03, .7)]              # 말린 파도
BK1 = [(-1.0, 0), (-.8, .13), (-.62, .38), (-.48, .7), (-.3, .95), (-.1, 1.02), (.05, .92), (.03, .7)]
N = 420
def shape(c): return tuple(crv(a, N) * (1 - c) + crv(b, N) * c for a, b in ((FR0, FR1), (BK0, BK1)))

rng = np.random.RandomState(7); NOISE = rng.rand(64, 64)
def noise(u, v):
    u, v = np.asarray(u) % 64, np.asarray(v) % 64; i, j = u.astype(int), v.astype(int); a, b = u - i, v - j
    n = NOISE; return (n[i, j] * (1 - a) + n[(i + 1) % 64, j] * a) * (1 - b) + (n[i, (j + 1) % 64] * (1 - a) + n[(i + 1) % 64, (j + 1) % 64] * a) * b

def body(a, F, floor, h, curl, R, cls, tier, phase, ero=0., vmax=1., xmin=-999, ghost=False, seed=0, small=False):
    """파도 한 겹. v=0 앞면 → 1 뒷면. 앞날 = 꽉 찬 색, 뒤로 갈수록 흐름 줄 사이가 비어 뒤가 보임"""
    f, b = shape(curl); nv = 26 if small else 90
    band = dict(long=(.07, .19, .33), short=(.10, .24, .36), axe=(.13, .32, .5))[cls]
    lines = dict(long=9, short=7, axe=6)[cls]
    if small: band = tuple(x * 1.7 for x in band)
    s = np.linspace(0, 1, N)
    for v in np.linspace(vmax, 0, nv):
        p = f * (1 - v) + b * v; x = np.round(F + p[:, 0] * h).astype(int); y = np.round(floor - p[:, 1] * h).astype(int)
        flow = noise(v * lines + 1.2 * noise(s * 3 + seed, v * 2), s * 5 - phase + seed * 9)
        fine = noise(v * lines * 2.1 + 20, s * 3.2 - phase + seed * 9)
        ok = (x >= max(0, xmin)) & (x < a.shape[1]) & (y >= 0) & (y < a.shape[0])
        if v <= band[0]: col = np.full(N, 4)
        elif v <= band[1]: col = np.where(fine > .72, 4, 3)
        elif v <= band[2]: col = np.where(flow > .62, 3, 2)
        else:
            keep = .36 + .42 * (v - band[2]) / (1 - band[2]) - (.05 * tier)
            col = np.where(flow > keep + .2, 2, 1); ok &= (flow > keep)
        if ghost: col = np.where(v < band[1], 2, 1); ok &= (v < band[1]) | (flow > .6)
        if ero > 0: ok &= noise(p[:, 0] * h / 7 + 5, p[:, 1] * h / 7 - phase * .3) > ero * (1.05 + .25 * v) - .25 * (1 - s) * (1 - ero)
        for c in range(5):
            m = ok & (col == c)
            if m.any(): a[y[m], x[m]] = R[c] + (255,)

def rim(a, col):
    """바깥 1px 어두운 테두리(밝은 배경에서도 모양이 읽히게)"""
    o = a[..., 3] > 0; g = np.zeros_like(o)
    g[1:] |= o[:-1]; g[:-1] |= o[1:]; g[:, 1:] |= o[:, :-1]; g[:, :-1] |= o[:, 1:]
    cnt = np.zeros(o.shape, int)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1): cnt += np.roll(np.roll(o, dx, 1), dy, 0)
    a[g & ~o & (cnt >= 3)] = col + (255,)

def blob(a, x, y, r, R, k=3):
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; d = np.hypot(xx - x, yy - y)
    a[d <= r + .3] = R[max(0, k - 1)] + (255,)
    if r > 1: a[np.hypot(xx - x + r * .3, yy - y + r * .3) <= r * .6] = R[k] + (255,)

def rock(a, x, y, r):
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if abs(dx) + abs(dy) <= r + (r > 1) * .5: WT.put(a, x + dx, y + dy, hx("#a08c78") if dx + dy < 0 else hx("#5a4a44"))

# ---------------------------------------------------------------- 큰 파도
T = [25] * 12 + [40] * 6 + [40]                 # ms. 마지막 장은 빈 장
def front(t):                                   # 베는 순간 0ms. 타격 100·150·200ms = 63·113·163px
    return float(np.interp(t, [0, 50, 100, 150, 200, 260, 340, 540], [-13, 25, 63, 113, 163, 190, 204, 212]))

def wave(cls, tier, el, name, out):
    R = RAMPS[el if el != 'none' else 'none%d' % tier]; kind = WT.EL_KIND[el][0]
    hh = dict(long=112, short=106, axe=112)[cls]; frames = []; st = np.cumsum([0] + T[:-1])
    rnd = np.random.RandomState(hash_(name)); P = []
    n = {0: 0, 1: 18, 2: 64}[tier]
    for i in range(n):                          # 속성 알갱이: 마루와 앞면에서 태어남
        t0 = rnd.uniform(50, 380); q = rnd.uniform(.1, 1.05)
        P.append((t0, front(t0) - rnd.uniform(-.1, .45) * hh * (.4 + .6 * q), q * hh, rnd.uniform(.05, .22), rnd.uniform(-.02, .1), rnd.uniform(0, 6.28)))
    S = [(rnd.uniform(200, 330), rnd.uniform(-34, 26), rnd.uniform(.55, 1.0) * hh, rnd.uniform(-.02, .2), rnd.uniform(-.06, .1), rnd.choice([1, 1, 2, 2, 3])) for _ in range({0: 16, 1: 26, 2: 36}[tier])]
    for k, t in enumerate(st):
        a = np.zeros((H, W, 4), np.uint8)
        if k == len(T) - 1: frames.append(a); break
        tm = t + T[k] / 2; F = OX + front(t)
        h = hh * float(np.interp(tm, [0, 50, 100, 220, 330, 480], [.34, .74, 1, 1, .84, .52])); curl = float(np.interp(tm, [40, 130, 220], [0, .8, 1]))
        ero = float(np.interp(tm, [235, 300, 500], [0, .3, .98])); ph = tm / 34; xmin = 0
        if tier == 2:                           # 뒤따르는 파도
            if t >= 75: b2 = np.zeros_like(a); body(b2, F - 58, OY, h * .72, curl * .9, R, cls, 0, ph + 3, ero, .45, xmin, False, 3); rim(b2, R[0]); a = b2
        if tier >= 1 and 50 <= t < 330:         # 잔상 날
            g = np.zeros_like(a); body(g, F - (16 if tier == 1 else 22), OY, h * .96, curl, [R[0], R[1], R[1], R[2], R[2]], cls, 0, ph, max(ero, .25), .14, xmin, True, 5)
            m = g[..., 3] > 0; a[m] = g[m]
        L = np.zeros_like(a)
        if cls == 'short':                      # 얇은 날 세 겹
            for j in (2, 1, 0):
                l = np.zeros_like(a); body(l, F - 17 * j, OY, h * (1 - .13 * j), curl * .75, R if j == 0 else [R[0], R[1], R[2], R[2], R[3]], cls, tier, ph + j, min(1, ero + .05 * j), .34, xmin, seed=j)
                rim(l, R[0]); m = l[..., 3] > 0; L[m] = l[m]
        else: body(L, F, OY, h, curl, R, cls, tier, ph, ero, 1. if cls == 'axe' else .9, xmin); rim(L, R[0])
        m = L[..., 3] > 0; a[m] = L[m]
        # 마루 거품(손가락처럼 갈라짐)
        if tm > 70 and ero < .8:
            f, b = shape(curl); r2 = np.random.RandomState(k // 2 + 11)
            for j in range({0: 4, 1: 9, 2: 13}[tier]):
                q = r2.uniform(.72, 1); p = b[int(q * (N - 1))]; r = (1.2 if cls == 'short' else 1.9 if cls == 'long' else 2.6) * r2.uniform(.5, 1.1) * (1 - ero)
                blob(a, F + p[0] * h + r2.uniform(-1, 5), OY - p[1] * h + r2.uniform(-4, 2), r, R, 4)
        # 바닥 물보라: 앞면이 바닥을 쓰는 자리
        if t >= 25 and ero < .75:
            r2 = np.random.RandomState(k + 31)
            for j in range({0: 6, 1: 11, 2: 15}[tier] + (4 if cls == 'axe' else 0)):
                d = r2.uniform(0, 1) ** 1.6; blob(a, F + 3 - d * 46, OY - 1 - r2.uniform(0, 9) * (1 - d) - (r2.rand() < .2) * 5, r2.uniform(.4, 2.4) * (1 - .6 * d) * (1 - ero), R, 4 if r2.rand() < .5 else 3)
            x0, x1 = int(max(xmin, F - 74)), int(F + 5)
            for x in range(x0, x1):
                if noise(x / 5, k * .9) > .32: a[OY, x] = R[3] + (255,); a[OY - 1, x] = (R[4] if x > F - 30 else R[2]) + (255,)
        if cls == 'axe':                        # 바닥 균열 + 돌
            xe = min(F, OX + 172); x = OX - 8; y = OY + 3; r3 = np.random.RandomState(5)
            while x < xe:
                nx = x + r3.randint(6, 13); ny = OY + r3.randint(1, 7)
                if tm < 460 or r3.rand() < .5:
                    WT.line(a, (x, y), (min(nx, xe), ny), hx("#2a2024")); 
                    if tier and tm < 380: WT.line(a, (x, y + 1), (min(nx, xe), ny + 1), R[2] if tm < 260 else R[1])
                    if r3.rand() < .4: WT.line(a, (nx, ny), (min(nx + 5, xe), min(ny + 4, OY + 10)), hx("#2a2024"))
                x, y = nx, ny
            for j in range(7 + 4 * tier):
                t0 = r3.uniform(40, 220); dt = tm - t0; v0 = r3.uniform(.2, .42); vx = r3.uniform(-.03, .13); rr = r3.randint(1, 4)
                z = v0 * dt - .00125 * dt * dt
                if dt > 0 and z > -1: rock(a, OX + front(t0) - 6 + vx * dt, OY - z, rr)
        # 부서진 방울
        for t0, dx, z0, vx, vz, r in S:
            dt = tm - t0
            if 0 < dt < 230:
                z = z0 * .92 + vz * dt - .0011 * dt * dt
                if z > 0: blob(a, OX + front(t0) + dx + vx * dt, OY - z, r * (1 - dt / 260), R, 4 if dt < 80 else 3 if dt < 150 else 2)
        up = {'fire': .11, 'holy': .07, 'lightning': 0}.get(el, -.05)
        for t0, px, z0, vx, vz, an in P:
            dt = tm - t0; life = 90 if kind == 'bolt' else 190
            if 0 <= dt < life:
                z = z0 + (up + vz) * dt; ag = int(dt / life * (3 if kind == 'bolt' else 4))
                if z > 2:
                    WT.particle(a, kind, OX + px + vx * dt, OY - z, ag, R, an)
                    if tier == 2 and kind in ('ember', 'shard', 'drop', 'blood') and ag < 3 and an > 2:      # 레전드: 절반 넘게 큰 알갱이
                        X, Y = OX + px + vx * dt, OY - z; blob(a, X, Y, 1.6 - .4 * ag, R, 4 - min(ag, 2))
                        if kind == 'ember': [WT.put(a, X + (q > 2), Y - 2 - q, R[max(1, 3 - q // 2)]) for q in range(4 - ag)]      # 불꼬리
        if tier == 2 and el == 'lightning' and 50 <= t <= 340:      # 앞면을 타고 흐르는 번개
            r4 = np.random.RandomState(k + 77); f, b = shape(curl * .75)
            for j in range(3):
                q = r4.randint(20, N - 160); pts = [f[q + z * 26] + r4.uniform(-.06, .1, 2) * (1, .5) for z in range(6)]
                for p0, p1 in zip(pts, pts[1:]):
                    A, B = ((F + p[0] * h + 3 + j * 3, OY - max(0, p[1]) * h) for p in (p0, p1)); WT.line(a, A, B, R[4]); WT.line(a, (A[0] + 1, A[1]), (B[0] + 1, B[1]), R[2])
        if tier == 2 and t in (0, 25): WT.star(a, OX + 34, OY - 40, 16 if t == 0 else 9, R[4], R[3], 7 if t == 0 else 4)   # 베는 순간 섬광
        frames.append(a)
    fr, bk = [], []                              # 몸 뒤 층 / 앞 층: 발 앞 20px에서 나눔(바닥 균열은 발아래라 앞 층)
    for a in frames:
        b = a.copy(); b[:, OX + 20:] = 0; b[OY + 1:] = 0; f = a.copy(); f[:OY + 1, :OX + 20] = 0; bk.append(b); fr.append(f)
    export(name, fr, T, out, (W, H), (OX, OY), False); export(name + '_back', bk, T, out, (W, H), (OX, OY), False)

def hash_(s): return sum(ord(c) * (i + 3) for i, c in enumerate(s)) % 99991

# ---------------------------------------------------------------- 커맨드 기공파(날아가는 루프 4장 + 끝 3장)
KW, KH, KX, KY = 112, 72, 70, 66
def ki(cls, tier, el, name, out):
    R = RAMPS[el if el != 'none' else 'none%d' % tier]; kind = WT.EL_KIND[el][0]; h = 46
    def one(k, ero):
        a = np.zeros((KH, KW, 4), np.uint8); F = KX + 27
        def cres(FX, hh, th, cols, e=0, gap=0):   # 초승달: 앞날은 위아래 대칭, 살짝 앞으로 기욺
            for i in range(int(hh * 3) + 1):
                u = i / (hh * 3) * 2 - 1; y = KY - 1 - (u + 1) / 2 * hh; bow = math.sqrt(max(0, 1 - u * u)); x1 = FX - (1 - bow) * hh * .42 + u * 2; w = th * bow ** 1.2 + .6
                for q in np.arange(0, w, .5):
                    v = q / w
                    if e and noise(q / 3 + 9, i / 9 + k * 2) < e: continue
                    if gap and v > .62 and noise(q, i / 6 - k * 0 + 3) < gap: continue
                    WT.put(a, x1 - q, y, cols[4 if v < .34 else 3 if v < .6 else 2 if v < .82 else 1])
        th = dict(long=11, short=5, axe=17)[cls]
        if tier == 2: cres(F - 26, h * .8, th * .6, [R[0], R[1], R[1], R[2], R[2]], max(ero, .3))
        if tier >= 1: cres(F - (13 if cls != 'axe' else 18), h * .92, th * .5, [R[0], R[1], R[1], R[2], R[2]], max(ero, .2))
        if cls == 'short': cres(F - 8, h * .84, th, [R[0], R[1], R[2], R[2], R[3]], ero)
        cres(F, h, th, R, ero)
        o = a.copy(); rim(a, R[0])
        r = np.random.RandomState(4)
        for j in range({0: 3, 1: 5, 2: 7}[tier]):         # 뒤로 흐르는 줄: 4장에 한 바퀴
            y = KY - 6 - j * (36 / {0: 3, 1: 5, 2: 7}[tier]) - r.uniform(0, 4); L = r.uniform(9, 20); x = F - 20 - th - ((k + r.randint(4)) % 4) * 6
            if ero < .5:
                for xx in np.arange(x - L, x): WT.put(a, xx, y, R[3] if xx > x - L * .5 else R[2])
        if cls == 'axe':
            for j in range(3 + tier):
                p = ((k + r.randint(4)) % 4) / 4; rock(a, F - 6 - p * 34 - r.uniform(0, 8), KY - 1 - math.sin(p * 3.14) * r.uniform(8, 18), 1 + j % 2)
        if cls != 'short' or tier:
            for x in range(F - 34, F - 2):
                if noise(x / 4 + k * 16, 7) > .5 and ero < .6: WT.put(a, x, KY - 1, R[3])
        for j in range({0: 0, 1: 5, 2: 14}[tier]):
            g = (k + r.randint(4)) % 4; z = r.uniform(3, 46); up = {'fire': 2.5, 'holy': 1.5}.get(el, -1.2); dx, an = r.uniform(2, 30), r.uniform(0, 6.28)
            WT.particle(a, kind, F - dx - g * 6, KY - max(2, z + up * g), g if kind != 'bolt' else g // 2, R, an)
        if tier == 2 and k % 2 == 0 and not ero: WT.star(a, F - 2, KY - 24, 6, R[4], R[3], 2)
        return a
    export(name + '_loop', [one(k, 0) for k in range(4)], [50] * 4, out, (KW, KH), (KX, KY), True)
    export(name + '_end', [one(1, .3), one(2, .55), one(3, .75)], [50] * 3, out, (KW, KH), (KX, KY), False)

def thrust(tier, el, name, out, src='C:/temp/thrust/fx/hero_command_wave_se'):
    """몸과 같이 도는 찌르기 줄기: 색표만 바꿈"""
    R = RAMPS[el if el != 'none' else 'none%d' % tier]; M = [((122, 74, 26), R[0]), ((227, 179, 79), R[2]), ((255, 226, 140), R[3]), ((255, 255, 255), R[4])]
    j = json.load(open(src + '/timing.json')); os.makedirs(f'{out}/{name}', exist_ok=True)
    for i in range(len(j['durations'])):
        a = np.array(Image.open(f'{src}/f{i:02d}.png').convert('RGBA')); b = a.copy(); d = np.stack([np.abs(a[..., :3].astype(int) - c).sum(2) for c, _ in M]).argmin(0)
        for q, (_, c) in enumerate(M): b[..., :3][d == q] = c
        Image.fromarray(b).save(f'{out}/{name}/f{i:02d}.png')
    j['animation'] = name; json.dump(j, open(f'{out}/{name}/timing.json', 'w'), indent=1)

def export(name, fr, T, out, size, org, loop):
    d = f'{out}/{name}'; os.makedirs(d, exist_ok=True)
    for i, a in enumerate(fr): Image.fromarray(a).save(f'{d}/f{i:02d}.png')
    json.dump(dict(animation=name, fps=20, speed_fps=20.0, loop=loop, durations=[t / 50 for t in T], duration_ms=float(sum(T)), frame_size=list(size), origin='floor', origin_in_frame=list(org), scale=3,
                   opaque_px=[int((a[..., 3] > 0).sum()) for a in fr]), open(d + '/timing.json', 'w'), indent=1)
COMBO = [('long', 0, 'none'), ('long', 1, 'ice'), ('axe', 2, 'fire'), ('short', 2, 'lightning')]
def nm(c, t, e): return f"{c}_{'nrl'[t]}_{e}"
if __name__ == '__main__':
    out = sys.argv[1]
    for c, t, e in COMBO:
        n = nm(c, t, e); wave(c, t, e, 'sfwave_' + n, out); ki(c, t, e, 'ki_' + n, out); thrust(t, e, 'cw_' + n, out)
