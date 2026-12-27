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
RAMPS['holy'] = [hx(c) for c in ("#d29a1e", "#f1e8cc", "#fcf9ee", "#fffefa", "#ffffff")]      # 흰빛 몸통 + 금 테두리(사용자 12/27). 평타 궤적의 신성색(WT.RAMPS)은 그대로
W, H, OX, OY = 400, 184, 150, 170            # 큰 파도 캔버스, 발 기준점

def crv(P, n):
    """Catmull-Rom"""
    P = np.array(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); m = len(P) - 3
    u = np.linspace(0, m - 1e-6, n); i = u.astype(int); t = (u - i)[:, None]; a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]
    return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
# 높이 1인 파도. 앞면은 바닥(0,0)에서 파였다가 마루가 앞으로 말림
FR0 = [(0, 0), (-.03, .2), (-.06, .42), (-.11, .64), (-.19, .84), (-.3, 1.0)]                                     # 막 일어선 초승달
BK0 = [(-.34, 0), (-.29, .2), (-.27, .42), (-.27, .64), (-.28, .84), (-.3, 1.0)]
FR1 = [(0, 0), (-.13, .07), (-.24, .25), (-.28, .5), (-.22, .72), (-.1, .85), (.01, .82), (.05, .68)]            # 말린 파도
BK1 = [(-2.0, 0), (-1.62, .1), (-1.2, .3), (-.86, .63), (-.5, .93), (-.14, 1.05), (.09, .93), (.05, .68)]            # 2판: 뒤가 길게 깔린 덩어리
N = 420
def shape(c): return tuple(crv(a, N) * (1 - c) + crv(b, N) * c for a, b in ((FR0, FR1), (BK0, BK1)))

rng = np.random.RandomState(7); NOISE = rng.rand(64, 64)
def noise(u, v):
    u, v = np.asarray(u) % 64, np.asarray(v) % 64; i, j = u.astype(int), v.astype(int); a, b = u - i, v - j
    n = NOISE; return (n[i, j] * (1 - a) + n[(i + 1) % 64, j] * a) * (1 - b) + (n[i, (j + 1) % 64] * (1 - a) + n[(i + 1) % 64, (j + 1) % 64] * a) * b

def body(a, F, floor, h, curl, R, cls, tier, phase, ero=0., vmax=1., xmin=-999, ghost=False, seed=0, small=False, open_=0.):
    """파도 한 겹. v=0 앞면 → 1 뒷면. 앞날 = 꽉 찬 색, 뒤로 갈수록 흐름 줄 사이가 비어 뒤가 보임"""
    f, b = shape(curl); nv = 26 if small else 170
    band = dict(long=(.05, .15, .27), short=(.07, .18, .3), axe=(.08, .2, .31))[cls]
    lines = dict(long=12, short=9, axe=9)[cls]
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
            keep = .40 + .34 * (v - band[2]) / (1 - band[2])
            keep = keep + np.where(p[:, 1] * h < 84, open_, open_ * .3)                  # 사람 키 높이는 더 틔움
            col = np.where(flow > keep + .2, 2, 1); ok &= (flow > keep)
        if ghost: col = np.where(v < band[1], 2, 1); ok &= (v < band[1]) | (flow > .6)
        if ero > 0: ok &= noise(p[:, 0] * h / 7 + 5, p[:, 1] * h / 7 - phase * .3) > ero * (1.05 + .25 * v) - .25 * (1 - s) * (1 - ero)
        for c in range(5):
            m = ok & (col == c)
            if m.any(): a[y[m], x[m]] = R[c] + (255,)

def stroke(a, pts, w0, R, c, taper=1.):
    """굵기가 가운데서 두껍고 양끝이 가는 획"""
    n = len(pts)
    for q, (x, y) in enumerate(pts):
        w = w0 * math.sin(math.pi * min(1, (q + .5) / n) ** taper)
        (x0, y0), (x1, y1) = pts[max(0, q - 2)], pts[min(n - 1, q + 2)]; m = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / m, (x1 - x0) / m
        for d in np.arange(-w / 2, w / 2 + .01, .45): WT.put(a, x + nx * d, y + ny * d, R[c])

def curl_mark(a, x, y, rad, turn, R, c, flip=1):
    """휘도는 바람결: 소용돌이 획"""
    P = []
    for q in np.linspace(0, 1, int(rad * 9)):
        g = turn + q * 5.2; rr = rad * (1 - .82 * q); P.append((x + math.cos(g) * rr * flip, y - math.sin(g) * rr * .8))
    stroke(a, P, 2.2 if rad > 7 else 1.4, R, c, .6)

def wind(a, F, floor, h, curl, R, cls, tier, phase, ero, seed=0, back=False):
    """무속성 = 돌풍: 윤곽은 파도 그대로, 속은 휘도는 결, 가장자리는 갈래로 갈라짐"""
    f, b = shape(curl * .72); rnd = np.random.RandomState(seed + 21); wide = dict(long=1., short=.7, axe=1.4)[cls]
    n = (11, 14, 17)[tier] if not back else 9
    order = sorted(range(n), key=lambda q: -q)
    for q in order:                              # 뒤 결 → 앞 결
        v = (q / n) ** 1.25 * .95; ph = (phase * .09 + rnd.rand()) % 1; ln = rnd.uniform(.4, .75); s0 = max(0, ph * 1.25 - .3); s1 = min(1, s0 + ln)
        if v < .1: s0, s1 = 0, 1                 # 앞날은 끊기지 않음
        if s1 - s0 < .12 or rnd.rand() < ero * 1.15: continue
        P = [f[int(z * (N - 1))] * (1 - v) + b[int(z * (N - 1))] * v for z in np.linspace(s0, s1, 220)]
        P = [(F + p[0] * h, floor - p[1] * h) for p in P]
        if s1 > .93:                             # 마루 끝이 갈래로 뻗어 나감
            dx, dy = 1.2, rnd.uniform(-.75, .35); x, y = P[-1]; P += [(x + dx * z, y + dy * z + .02 * z * z) for z in range(int(rnd.uniform(6, 20) * (1 + .3 * tier)))]
        c = 4 if v < .05 else 3 if v < .17 else 2 if v < .5 else 1
        if back: c = max(1, c - 1)
        w = (8.5 if v < .1 else 6 if v < .3 else 4.4 if v < .6 else 3) * wide * (1 - .5 * ero) * h / 110
        stroke(a, P, w, R, c, .55)
        if c < 4: stroke(a, [(x + 1, y - .5) for x, y in P[len(P) // 6:-len(P) // 6]], w * .4, R, c + 1, .7)      # 결마다 밝은 등
    for q in range((3, 6, 9)[tier] if not back else 3):   # 몸통 속 소용돌이
        z, v = rnd.uniform(.25, .98), rnd.uniform(.15, .8); p = f[int(z * (N - 1))] * (1 - v) + b[int(z * (N - 1))] * v
        if rnd.rand() > ero: curl_mark(a, F + p[0] * h, floor - p[1] * h, rnd.uniform(5, 9 + 2 * tier) * wide ** .5, phase * .5 + rnd.uniform(0, 6), R, 3 if v < .45 else 2)

def leaf(a, x, y, g, R, big):
    """흩날리는 잎·종잇조각: 돌면서 모양이 바뀜"""
    S = [((-1, 0), (0, 0), (1, 0), (2, -1)), ((0, -1), (0, 0), (1, 1)), ((-1, 1), (0, 0), (1, -1), (0, -1)), ((-1, 0), (0, 0), (1, 1))][int(g) % 4]
    for q, (dx, dy) in enumerate(S): WT.put(a, x + dx, y + dy, R[4 if q == 0 else 3]); big and WT.put(a, x + dx, y + dy + 1, R[2])

def sign(a, B, el, tier, t, F, h, R, k):
    """속성 서명: 레어 = 작게, 레전드 = 크게. a 앞 층, B 뒤 층"""
    big = tier == 2; r = np.random.RandomState(17)
    if el == 'ice':                               # 지나간 바닥에서 솟는 얼음 기둥
        for q in range(9 if not big else 15):
            x = OX + 14 + q * (196 / (9 if not big else 15)) + r.uniform(-4, 4); t0 = float(np.interp(x - OX, [front(z) for z in range(0, 540, 10)], range(0, 540, 10))) + 20; L = r.uniform(20, 40) * (1.5 if big else 1); lean = r.uniform(-.25, .45); w = r.uniform(3, 6) * (1.3 if big else 1)
            g = min(1, (t - t0) / 45); g *= 1 - max(0, (t - 400) / 110)
            if g <= 0: continue
            for z in np.arange(0, L * g, .5):
                hw = w * (1 - z / (L * g)) + .3
                for d in np.arange(-hw, hw + .1, .5): WT.put(B, x + lean * z + d, OY - z, R[4] if d > hw * .45 else R[3] if d > -hw * .2 else R[2] if d > -hw * .7 else R[1])
    if el == 'fire' and tier:                     # 뒤에 줄지어 치솟는 불기둥
        for q in range(4 if not big else 7):
            x = OX + 6 + q * (190 / (4 if not big else 7)); t0 = float(np.interp(x - OX, [front(z) for z in range(0, 540, 10)], range(0, 540, 10))) + 30; u = (t - t0) / 230
            if not 0 < u < 1: continue
            L = (52 if not big else 96) * math.sin(math.pi * min(1, u * 1.15) ** .6) * r.uniform(.75, 1.1); w0 = 7 if not big else 11
            for z in np.arange(0, max(0, L), .5):
                y = z / L; hw = w0 * (1 - y) ** .7 * (1 + .25 * math.sin(z * .35 - k * 1.6 + q)); cx = x + 5 * math.sin(z * .13 - k * .9 + q * 2) * y
                for d in np.arange(-hw, hw + .1, .5):
                    e = abs(d) / (hw + .1) + y * .35
                    if noise((x + d) / 4, z / 6 - k * .8) > .25 + .5 * max(0, u - .55) * 2 - .2 * (1 - y): WT.put(B, cx + d, OY - z, R[4] if e < .3 else R[3] if e < .55 else R[2] if e < .85 else R[1])
    if el == 'lightning' and tier:                # 하늘에서 떨어지는 벼락
        for q in range(3 if not big else 7):
            t0 = 60 + q * (330 / (3 if not big else 7)); u = t - t0
            if 0 <= u < 75:
                x = OX + min(front(t0) - 10, 206) + r.uniform(-30, 14); top = 12 if big else 60; rr = np.random.RandomState(q * 9 + int(u // 38)); P = [(x + r.uniform(-8, 16), top)]
                while P[-1][1] < OY: P.append((P[-1][0] + (x - P[-1][0]) * .3 + rr.uniform(-9, 9), min(OY, P[-1][1] + rr.uniform(9, 17))))
                for p0, p1 in zip(P, P[1:]):
                    for d in ((-2, 1), (2, 1), (-1, 3), (1, 3), (0, 4)) if u < 50 else ((0, 3),): WT.line(B, (p0[0] + d[0], p0[1]), (p1[0] + d[0], p1[1]), R[d[1]])
                    if rr.rand() < .4: WT.line(B, p0, (p0[0] + rr.uniform(-20, 20), p0[1] + rr.uniform(6, 16)), R[3])
                for d in range(-14, 15): WT.put(a, x + d, OY - max(0, 3 - abs(d) // 4), R[4 if abs(d) < 7 else 3])
    if el == 'none' and tier:                     # 뒤에서 따라 도는 회오리
        for q in range(1 if not big else 3):
            x = OX + max(-20, front(t - 50 * (q + 1)) - 52 * (q + 1)); g = min(1, max(0, (t - 60 - 40 * q) / 90)) * (1 - max(0, (t - 380) / 130)); L = (74 if not big else 128 - 22 * q) * g
            for z in np.arange(0, L, 5.5 if big else 7):
                hw = (3 + z * .2) * (1.15 if big else 1); g0 = k * 1.3 + z * .35; cx = x + 5 * math.sin(z * .06 + k * .5)
                P = [(cx + math.cos(g0 + e) * hw, OY - 2 - z + math.sin(g0 + e) * hw * .26) for e in np.linspace(0, 4.1, int(hw * 6) + 6)]; stroke(B, P, 2.4, R, 3 if int(z) % 3 else 2)
    cross = lambda x: float(np.interp(x - OX, [front(z) for z in range(0, 540, 10)], range(0, 540, 10)))      # 앞면이 지나는 때
    if el == 'holy' and tier:                     # 하늘에서 내리는 빛기둥 + (레전드) 뒤에 뜨는 후광
        n = 3 if not big else 6
        for q in range(n):
            x = OX + 14 + (q + .5) * 186 / n + r.uniform(-5, 5); u = (t - cross(x) - 5) / (210 if big else 170)
            if not 0 < u < 1: continue
            hw = (4.5 if not big else 8) * math.sin(math.pi * min(1, u * 1.3 + .12)) * r.uniform(.8, 1.2); top = 58 if not big else 4
            if hw < .6: continue
            for y in range(int(top + 40 * max(0, u - .6)), OY + 1):
                fl = min(1, (y - top) / 26); w = hw * (.72 + .28 * (y - top) / (OY - top))
                for d in np.arange(-w, w + .1, .5):
                    e = abs(d) / w
                    if noise((x + d) / 2.5, y / 14 + k * .5) > .95 * (1 - fl): WT.put(B, x + d, y, R[4 if e < .45 else 3 if e < .72 else 2 if e < .9 else 0])
            for g in np.linspace(0, 6.283, 90): WT.put(B, x + math.cos(g) * hw * 2.1, OY - 1 + math.sin(g) * hw * .5, R[0 if math.sin(g) > 0 else 2])
        if big and 70 < t < 440:
            g0 = min(1, (t - 70) / 70); cx, cy = OX + front(t) - 58, OY - h * .86; rr = 34 * g0
            for g in np.linspace(0, 6.283, 420):
                for d, c in ((0, 0), (1, 3), (2, 4), (3, 4), (4, 0)): WT.put(B, cx + math.cos(g) * (rr + d), cy - math.sin(g) * (rr + d), R[c])
            for q in range(12):
                g = q * math.pi / 6 + k * .06; L = 15 if q % 3 == 0 else 8; pts = [(cx + math.cos(g) * (rr + 7 + z), cy - math.sin(g) * (rr + 7 + z)) for z in np.arange(0, L * g0, .5)]
                if len(pts) > 3: stroke(B, pts, 3.4 if q % 3 == 0 else 2, R, 4, .5)
    if el == 'poison' and tier:                   # 지나간 바닥에 고이는 웅덩이 + 부풀어 터지는 거품 + 피어오르는 독기
        n = 4 if not big else 8
        for q in range(n):
            x = OX + 8 + (q + .5) * 196 / n + r.uniform(-6, 6); t0 = cross(x) + 15; u = (t - t0) / 300; pw = (9 if not big else 15) * r.uniform(.8, 1.2)
            if 0 < u < 1:
                g = min(1, u * 5) * (1 - max(0, u - .7) / .3)
                for d in np.arange(-pw * g, pw * g + .1, .5):
                    z = 2.6 * math.sqrt(max(0, 1 - (d / (pw * g + .1)) ** 2))
                    for y in np.arange(-z, z + .1, .5): WT.put(B, x + d, OY + y, R[0 if abs(y) > z - .7 else 2 if y < 0 else 1])
        for q in range(9 if not big else 24):
            x = OX + r.uniform(4, 204); t0 = cross(x) + r.uniform(10, 130); u = (t - t0) / r.uniform(120, 200); R0 = r.uniform(2.5, 5) * (1.7 if big else 1); up = r.uniform(18, 60) * (1.5 if big else 1)
            if not 0 < u < 1: continue
            y = OY - 3 - up * u; x += 4 * math.sin(u * 6 + q)
            if u < .8:
                q0 = R0 * min(1, .3 + u * 1.3)
                for yy in np.arange(-q0, q0 + .1, .5):
                    for xx in np.arange(-q0, q0 + .1, .5):
                        d = math.hypot(xx, yy)
                        if d <= q0: WT.put(B, x + xx, y + yy, R[0] if d > q0 - .9 else R[3] if xx + yy < -q0 * .5 else R[2] if xx + yy < q0 * .45 else R[1])
                WT.put(B, x - q0 * .4, y - q0 * .45, R[4])
            else:                                # 터짐
                for g in np.linspace(0, 6.283, 9)[:-1]: WT.put(B, x + math.cos(g) * R0 * (1 + (u - .8) * 5), y + math.sin(g) * R0 * (1 + (u - .8) * 5), R[3]); WT.put(B, x + math.cos(g) * R0 * (1 + (u - .8) * 5), y + 1 + math.sin(g) * R0 * (1 + (u - .8) * 5), R[2])
        if big:
            for q in range(7):
                x = OX + 10 + q * 28; u = (t - cross(x) - 40) / 260
                if 0 < u < 1:                    # 물마루 위로 피어오르는 독기 줄기 + 끝이 말린 소용돌이
                    top = 58 + 72 * u; pts = [(x + 6 * math.sin(q) + 7 * math.sin(z * .07 - k * .5 + q) * z / top, OY - z) for z in np.arange(20 + 50 * u, top, .5)]
                    stroke(B, pts, 7 * (1 - u) + 2, R, 0, .6); stroke(B, pts, 5 * (1 - u) + 1, R, 2 if u < .6 else 1, .6)
                    curl_mark(B, pts[-1][0], pts[-1][1], 9 + 8 * u, k * .35 + q, R, 3 if u < .5 else 2, 1 if q % 2 else -1)
            for q in range(9):                   # 물마루 위로 떠올라 터지는 큰 거품
                x = OX + 4 + q * 23 + r.uniform(-6, 6); u = (t - cross(x) - r.uniform(0, 70)) / r.uniform(230, 300); R0 = r.uniform(6, 10); hi = r.uniform(96, 146)
                if not 0 < u < 1: continue
                y = OY - 30 - (hi - 30) * (1 - (1 - min(1, u / .8)) ** 2); x += 5 * math.sin(u * 5 + q); q0 = R0 * min(1, .35 + u * 1.4)
                if u < .8:
                    for yy in np.arange(-q0, q0 + .1, .5):
                        for xx in np.arange(-q0, q0 + .1, .5):
                            d = math.hypot(xx, yy)
                            if d <= q0: WT.put(B, x + xx, y + yy, R[0] if d > q0 - 1.1 else R[3] if xx + yy < -q0 * .75 else R[2] if xx + yy < q0 * .5 else R[1])
                    for g in np.linspace(3.5, 4.6, 12): WT.put(B, x + math.cos(g) * q0 * .62, y + math.sin(g) * q0 * .62, R[4])
                else:
                    e = (u - .8) * 5
                    for g in np.linspace(0, 6.283, 11)[:-1]: blob(B, x + math.cos(g) * R0 * (1 + e * .9), y + math.sin(g) * R0 * (1 + e * .9) + 6 * e * e, 1.7 * (1 - e * .6), R, 3)
    if el == 'blood' and tier:                    # 공간을 할퀴는 세 줄 발톱 자국 + 솟구치는 핏줄기
        for q in range(2 if not big else 4):
            t0 = 70 + q * (150 if not big else 85); u = (t - t0) / 170; sz = 1 if not big else 1.65; x0 = OX + front(t0) - 40; y0 = OY - (46 if not big else 66) - (q % 2) * 14; fl = 1 if q % 2 else -1
            if 0 < u < 1:
                for j in (-1, 0, 1):
                    P = [(x0 + (z * 34 + j * 8) * sz, y0 + fl * (z * 24 - 9 * (1 - z * z)) * sz + j * 6 * sz) for z in np.linspace(-1, min(1, -1 + u * 9), 120)]
                    if len(P) > 5: w = (3.4 if j else 4.6) * sz * (1 - u) ** .6; stroke(B, P, w + 1.6, R, 0, .7); stroke(B, P, w, R, 3 if u < .45 else 2, .7); u < .4 and stroke(B, P, w * .4, R, 4, .7)
        for q in range(4 if not big else 8):
            x = OX + 12 + (q + .5) * 190 / (4 if not big else 8); t0 = cross(x) + 15
            for z in range(9 if not big else 15):
                v0 = r.uniform(.22, .42) * (1 if not big else 1.3); vx = r.uniform(-.09, .11); dt = t - t0 - r.uniform(0, 45); y = v0 * dt - .00125 * dt * dt; rr = r.uniform(.9, 2.3) * (1 if not big else 1.35)
                if dt > 0 and y > 0:
                    X, Y = x + vx * dt, OY - y; blob(B, X, Y, rr, R, 3); tl = max(0, v0 - .0025 * dt) * 14
                    for d in np.arange(0, tl, .5): WT.put(B, X - vx * d * 2, Y + rr + d, R[2 if d < tl * .5 else 1])
            u = (t - t0 - 160) / 200
            if 0 < u < 1:                        # 바닥 핏자국
                for d in np.arange(-9, 9.1, .5): WT.put(B, x + d, OY + (1 if abs(d) < 6 else 0), R[1]); abs(d) < 7 and WT.put(B, x + d, OY, R[2])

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

def wave(cls, tier, el, name, out, part=None, R=None):
    """part: None = 다, 'body' = 물결/바람 몸통·물보라·돌·바닥 자국·터짐, 'spark' = 속성 알갱이·장식(종류 공용)"""
    R = R or RAMPS[el if el != 'none' else 'none%d' % tier]; kind = WT.EL_KIND[el][0]; sp = part == 'spark'
    hh = dict(long=112, short=106, axe=112)[cls] * (1, 1.03, 1.1)[tier]; air = el == 'none'; frames = []; backs = []; st = np.cumsum([0] + T[:-1])
    rnd = np.random.RandomState(hash_(name)); P = []
    n = {0: 0, 1: 60, 2: 150}[tier] if not air else {0: 12, 1: 34, 2: 80}[tier]
    for i in range(n):                          # 속성 알갱이: 마루와 앞면에서 태어남
        t0 = rnd.uniform(50, 380); q = rnd.uniform(.1, 1.05)
        P.append((t0, front(t0) - rnd.uniform(-.1, .45) * hh * (.4 + .6 * q), q * hh, rnd.uniform(.05, .22), rnd.uniform(-.02, .1), rnd.uniform(0, 6.28)))
    S = [(rnd.uniform(200, 330), rnd.uniform(-34, 26), rnd.uniform(.55, 1.0) * hh, rnd.uniform(-.02, .2), rnd.uniform(-.06, .1), rnd.choice([1, 1, 2, 2, 3])) for _ in range({0: 18, 1: 34, 2: 54}[tier])]
    for k, t in enumerate(st):
        a = np.zeros((H, W, 4), np.uint8)
        if k == len(T) - 1: frames.append(a); backs.append(a.copy()); break
        tm = t + T[k] / 2; F = OX + front(t)
        env = lambda u: (hh * float(np.interp(u, [0, 50, 100, 200, 265, 340, 480], [.32, .66, .86, 1.03, 1.1, .84, .45])), float(np.interp(u, [40, 130, 220], [0, .8, 1])), float(np.interp(u, [245, 310, 490], [0, .28, .98])))
        h, curl, ero = env(tm); ph = tm / 34; xmin = 0
        BK = np.zeros_like(a); a, front_a = BK, a
        if not sp and tier == 2 and 25 <= t < 500:         # 바닥 자국: 지나간 자리에 남는 빛 줄
            for x in range(OX - 14, int(F) - 4):
                g = (x - OX + 14) / (F - OX + 10); n0 = noise(x / 7, 3); y = OY + 2 + int(2 * noise(x / 11, 9))
                if n0 > .25 + .6 * max(0, (tm - 260) / 240) * (1.2 - g): a[y, x] = R[3 if n0 > .6 and tm < 300 else 2] + (255,); a[y + 1, x] = R[1] + (255,)
                if n0 > .62 and tm < 400: a[min(H - 1, y + 3), x] = R[1] + (255,)
        if part != 'body': sign(front_a, BK, el, tier, tm, F, h, R, k)
        for j in range(0 if sp else tier, 0, -1):            # 레어 두 겹, 레전드 세 겹: 뒤 파도는 늦게 일어나 따라옴
            u = tm - 62 * j
            if u > 0:
                h2, c2, _ = env(min(u, 265)); e2 = env(tm - 18 * j)[2]; F2 = min(OX + front(t - 62 * j), F - 46 * j); b2 = np.zeros_like(a); R2 = [R[0], R[1], R[2], R[2], R[3]] if j == 1 else [R[0], R[0], R[1], R[2], R[2]]
                if air: wind(b2, F2, OY, h2 * (1 - .1 * j), c2, R2, cls, tier, ph + 3 * j, e2, 3 * j, True); m = b2[..., 3] > 0; a[m] = b2[m]; continue
                body(b2, F2, OY, h2 * (1 - .1 * j), c2, R2, cls, 0, ph + 3 * j, e2, .62, xmin, seed=3 * j); rim(b2, R[0]); m = b2[..., 3] > 0; a[m] = b2[m]
        a = front_a; backs.append(BK)            # 뒤따르는 겹·바닥 자국은 캐릭터들 뒤 층
        L = np.zeros_like(a)
        if sp: pass
        elif air: wind(L, F, OY, h, curl, R, cls, tier, ph, ero); rim(L, R[0])
        elif cls == 'short':                      # 얇은 날이 겹쳐 한 덩어리
            for j in (2, 1, 0):
                l = np.zeros_like(a); body(l, F - 24 * j, OY, h * (1 - .12 * j), curl * .8, R if j == 0 else [R[0], R[1], R[2], R[2], R[3]], cls, tier, ph + j, min(1, ero + .05 * j), .3 if j < 2 else .8, xmin, seed=j, open_=.16)
                rim(l, R[0]); m = l[..., 3] > 0; (L if j == 0 else BK)[m] = l[m]      # 둘째·셋째 날은 뒤 층
        else: body(L, F, OY, h, curl, R, cls, tier, ph, ero, 1., xmin, open_=.2 if cls == 'axe' else .14); rim(L, R[0])
        m = L[..., 3] > 0; a[m] = L[m]
        # 마루 거품(손가락처럼 갈라짐)
        if tm > 70 and ero < .8 and not air and not sp:
            f, b = shape(curl); r2 = np.random.RandomState(k // 2 + 11)
            for j in range({0: 7, 1: 13, 2: 20}[tier]):
                q = r2.uniform(.72, 1); p = b[int(q * (N - 1))]; r = (1.6 if cls == 'short' else 2.6 if cls == 'long' else 3.3) * r2.uniform(.5, 1.1) * (1 - ero)
                blob(a, F + p[0] * h + r2.uniform(-1, 5), OY - p[1] * h + r2.uniform(-4, 2), r, R, 4)
        # 바닥 물보라: 앞면이 바닥을 쓰는 자리
        if t >= 25 and ero < .75 and not sp:
            r2 = np.random.RandomState(k + 31)
            if air:                             # 쓸려 가는 먼지
                for j in range((7, 11, 16)[tier]):
                    d = r2.uniform(0, 1); curl_mark(a, F - 2 - d * 90, OY - 3 - r2.uniform(0, 8) * (1 - d), r2.uniform(3, 7) * (1 - .5 * d), k * .8 + j, R, 3 if d < .4 else 2)
            for j in range(0 if air else {0: 9, 1: 16, 2: 22}[tier] + (4 if cls == 'axe' else 0)):
                d = r2.uniform(0, 1) ** 1.6; blob(a, F + 3 - d * 46, OY - 1 - r2.uniform(0, 9) * (1 - d) - (r2.rand() < .25) * 7, r2.uniform(.4, 2.4) * (1 - .6 * d) * (1 - ero), R, 4 if r2.rand() < .5 else 3)
            x0, x1 = int(max(OX - 60, F - 130)), int(F + 5)
            for x in range(x0, x1):
                if noise(x / 5, k * .9) > .32: a[OY, x] = R[3] + (255,); a[OY - 1, x] = (R[4] if x > F - 30 else R[2]) + (255,)
        if cls == 'axe' and not sp:                        # 바닥 균열 + 돌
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
        for t0, dx, z0, vx, vz, r in ([] if sp else S):
            dt = tm - t0
            if 0 < dt < 230 and not air:
                z = z0 * .92 + vz * dt - .0011 * dt * dt
                if z > 0: blob(a, OX + front(t0) + dx + vx * dt, OY - z, r * (1 - dt / 260), R, 4 if dt < 80 else 3 if dt < 150 else 2)
        up = {'fire': .11, 'holy': .07, 'lightning': 0}.get(el, -.05)
        for t0, px, z0, vx, vz, an in ([] if part == 'body' else P):
            dt = tm - t0; life = 90 if kind == 'bolt' else 190
            if 0 <= dt < life:
                z = z0 + (up + vz) * dt; ag = int(dt / life * (3 if kind == 'bolt' else 4))
                if z > 2:
                    if air: leaf(a, OX + px + vx * 1.8 * dt, OY - z - 5 * math.sin(dt / 30 + an), dt / 28 + an, R, an > 3); continue
                    WT.particle(a, kind, OX + px + vx * dt, OY - z, ag, R, an)
                    if tier and kind in ('ember', 'shard', 'drop', 'blood') and ag < 3 and an > (3.6 if tier == 1 else 1.6):      # 레전드: 절반 넘게 큰 알갱이
                        X, Y = OX + px + vx * dt, OY - z; blob(a, X, Y, (1.6 if tier == 1 else 2.2) - .5 * ag, R, 4 - min(ag, 2))
                        if kind == 'ember': [WT.put(a, X + (q > 2), Y - 2 - q, R[max(1, 3 - q // 2)]) for q in range(4 - ag)]      # 불꼬리
        if part != 'body' and tier == 2 and el == 'lightning' and 50 <= t <= 340:      # 앞면을 타고 흐르는 번개
            r4 = np.random.RandomState(k + 77); f, b = shape(curl * .75)
            for j in range(3):
                q = r4.randint(20, N - 160); pts = [f[q + z * 26] + r4.uniform(-.06, .1, 2) * (1, .5) for z in range(6)]
                for p0, p1 in zip(pts, pts[1:]):
                    A, B = ((F + p[0] * h + 3 + j * 3, OY - max(0, p[1]) * h) for p in (p0, p1)); WT.line(a, A, B, R[4]); WT.line(a, (A[0] + 1, A[1]), (B[0] + 1, B[1]), R[2])
        if not sp and tier == 2 and t in (0, 25): WT.star(a, OX + 34, OY - 40, 22 if t == 0 else 12, R[4], R[3], 10 if t == 0 else 5)
        if not sp and tier and 225 <= t < 400:              # 무너질 때 터짐: 고리 + 살(레어 작게, 레전드 크게)
            u = (tm - 225) / 175; rr = (30 if tier == 1 else 58) * u ** .55; cx, cy = OX + 196, OY - 46
            for g in np.linspace(0, 6.283, 240):
                if noise(g * 4, k * .7) > .25 + .55 * u:
                    for d in range(1 if tier == 1 else 2): WT.put(BK, cx + math.cos(g) * (rr + d), cy - math.sin(g) * (rr + d) * .8, R[4 - d])
            for j in range(9 if tier == 1 else 18):
                g = j * 6.283 / (9 if tier == 1 else 18) + .2; r0 = rr * .7; r1 = rr * (1.1 if j % 2 else 1.4) * (1 - .3 * u); WT.line(BK, (cx + math.cos(g) * r0, cy - math.sin(g) * r0 * .8), (cx + math.cos(g) * r1, cy - math.sin(g) * r1 * .8), R[3])   # 베는 순간 섬광
        frames.append(a)
    fr, bk = [], []                              # 몸 뒤 층 / 앞 층: 발 앞 20px에서 나눔(바닥 균열은 발아래라 앞 층)
    for a, B0 in zip(frames, backs):
        b = a.copy(); b[:, OX + 20:] = 0; b[OY + 1:] = 0; m = b[..., 3] == 0; b[m] = B0[m]; f = a.copy(); f[:OY + 1, :OX + 20] = 0; bk.append(b); fr.append(f)
    export(name, fr, T, out, (W, H), (OX, OY), False); export(name + '_back', bk, T, out, (W, H), (OX, OY), False)

def hash_(s): return sum(ord(c) * (i + 3) for i, c in enumerate(s)) % 99991

# ---------------------------------------------------------------- 커맨드 기공파(날아가는 루프 4장 + 끝 3장)
KW, KH, KX, KY = 172, 92, 82, 84
BT = [25] * 13; SP, V, BE = 6.7, .1733, 325       # 태어남 13장: 칼끝 → 판정과 만남(325ms)
def ki(cls, tier, el, name, out):
    R = RAMPS[el if el != 'none' else 'none%d' % tier]; kind = WT.EL_KIND[el][0]; h = 68
    def one(k, ero, gr=1., F=None, cy=None):
        a = np.zeros((KH, KW, 4), np.uint8); F = KX + 27 if F is None else F; bot = 0 if cy is None else cy - h * gr / 2      # bot = 바닥에서 뜬 높이
        def cres(FX, hh, th, cols, e=0, gap=0):
            hh, th = hh * gr, th * gr   # 초승달: 앞날은 위아래 대칭, 살짝 앞으로 기욺
            for i in range(int(hh * 3) + 1):
                u = i / (hh * 3) * 2 - 1; y = KY - 1 - bot - (u + 1) / 2 * hh; bow = math.sqrt(max(0, 1 - u * u)); x1 = FX - (1 - bow) * hh * .42 + u * 2; w = th * bow ** 1.2 + .6
                for q in np.arange(0, w, .5):
                    v = q / w
                    if e and noise(q / 3 + 9, i / 9 + k * 2) < e: continue
                    if gap and v > .62 and noise(q, i / 6 - k * 0 + 3) < gap: continue
                    WT.put(a, x1 - q, y, cols[4 if v < .34 else 3 if v < .6 else 2 if v < .82 else 1])
        th = dict(long=15, short=7, axe=23)[cls]
        if tier == 2: cres(F - 36 * gr, h * .78, th * .6, [R[0], R[1], R[1], R[2], R[2]], max(ero, .3))
        if tier >= 1: cres(F - (18 if cls != 'axe' else 25) * gr, h * .9, th * .5, [R[0], R[1], R[1], R[2], R[2]], max(ero, .2))
        if cls == 'short': cres(F - 11 * gr, h * .84, th, [R[0], R[1], R[2], R[2], R[3]], ero)
        cres(F, h, th, R, ero)
        o = a.copy(); rim(a, R[0])
        r = np.random.RandomState(4)
        for j in range({0: 3, 1: 5, 2: 7}[tier]):         # 뒤로 흐르는 줄: 4장에 한 바퀴
            y = KY - 6 - j * (36 / {0: 3, 1: 5, 2: 7}[tier]) * 1.5 - r.uniform(0, 4); L = r.uniform(9, 20); x = F - 20 - th - ((k + r.randint(4)) % 4) * 6
            if ero < .5 and gr > .85:
                for xx in np.arange(x - L, x): WT.put(a, xx, y, R[3] if xx > x - L * .5 else R[2])
        if cls == 'axe' and gr > .85:
            for j in range(3 + tier):
                p = ((k + r.randint(4)) % 4) / 4; rock(a, F - 6 - p * 34 - r.uniform(0, 8), KY - 1 - math.sin(p * 3.14) * r.uniform(8, 18), 1 + j % 2)
        if (cls != 'short' or tier) and gr > .85:
            for x in range(int(F) - 34, int(F) - 2):
                if noise(x / 4 + k * 16, 7) > .5 and ero < .6: WT.put(a, x, KY - 1, R[3])
        for j in range({0: 0, 1: 5, 2: 14}[tier]):
            g = (k + r.randint(4)) % 4; z = bot + r.uniform(3, 66) * gr; up = {'fire': 2.5, 'holy': 1.5}.get(el, -1.2); dx, an = r.uniform(2, 36) * gr, r.uniform(0, 6.28)
            WT.particle(a, kind, F - dx - g * 6, KY - max(2, z + up * g), g if kind != 'bolt' else g // 2, R, an)
        if tier == 2 and k % 2 == 0 and not ero: WT.star(a, F - 2, KY - bot - 34 * gr, 6, R[4], R[3], 2)
        return a
    B = []; t = 0                                # 태어남: 그림 앞면은 칼끝(80px)에서 커지다 떠나 325ms에 판정(앞면 +27)과 같은 자리·같은 속도
    for i, d in enumerate(BT):
        q = (t + d / 2) / BE; node = SP + V * (t + d / 2); B.append(one(i % 4, 0, .22 + .78 * q ** .75, KX + 80 + (SP + 27 + V * BE - 80) * q ** 5.6 - node, 43 - 9 * q)); t += d
    export(name + '_birth', B, BT, out, (KW, KH), (KX, KY), False)
    export(name + '_loop', [one(k, 0) for k in range(4)], [50] * 4, out, (KW, KH), (KX, KY), True)
    export(name + '_end', [one(1, .3), one(2, .55), one(3, .75)], [50] * 3, out, (KW, KH), (KX, KY), False)

TW, TH, TX, TY = 432, 160, 216, 148             # 지금 hero_command_wave_se와 같은 캔버스·기준점
TT = [112.5, 18.75, 18.75] + [25] * 7 + [75]      # 총 400ms. 줄기는 112.5ms에 나옴(타격 120ms). 150·225ms에 몸 그림이 바뀌는 것과 장 경계를 맞춤
TIPS = dict(long=((70, 45), (83, 46), (82, 44)), short=((56, 43), (69, 44), (69, 42)), axe=((59, 44), (72, 45), (71, 43)))   # 아트 12/27: 몸 f04·f05·f06의 무기 끝(발에서 앞, 위). 도끼 = 자루 끝
REACH = dict(long=208, short=208, axe=208)       # 줄기 끝(발에서, 그림 px). 판정이 무기와 상관없이 같으므로 셋 다 같음(총괄 12/27)
def thrust(cls, tier, el, name, out, part=None, R=None):
    """part: None = 한 장에 다, 'body' = 줄기·고리·나선만, 'spark' = 속성 알갱이만(무기 종류 공용)"""
    R = R or RAMPS[el if el != 'none' else 'none%d' % tier]; kind = WT.EL_KIND[el][0]; fr = [np.zeros((TH, TW, 4), np.uint8)]; rn = np.random.RandomState(hash_(name))
    PP = [(rn.uniform(0, 1), rn.uniform(-1, 1), rn.uniform(-.05, .12), rn.uniform(0, 110), rn.uniform(0, 6.28)) for _ in range({0: 0, 1: 22, 2: 64}[tier])]
    half = 11 if part == 'spark' else dict(long=6.5, short=9, axe=17)[cls]
    for k in range(9):
        a = np.zeros((TH, TW, 4), np.uint8); tm = k * 25 + 12; head = (.62, 1, 1, 1, 1, 1, 1, 1, 1)[k]; tail = (0, 0, 0, .04, .16, .34, .55, .74, .9)[k]; pw = (.8, 1.15, 1, .86, .66, .48, .34, .24, .14)[k]; fi = 0 if k < 2 else 1 if k < 5 else 2; tx, ty = TIPS[cls][fi]; X0 = TX + tx; L = REACH[cls] - tx; y0 = TY - ty
        if k < 6:                                # 칼을 감싸며 뒤로 빠지는 바람 두 줄(칼날은 비움)
            for sgn in (-1, 1): stroke(a, [(X0 + 4 - z * (44 + 5 * k), y0 + sgn * (3 + (half * .55 + 7) * z ** .7)) for z in np.linspace(0 if cls != 'axe' else 26 / (44 + 5 * k), 1, 90)], 2.4 - .3 * k, R, 3 if k < 3 else 2)
        def lance(y1, u0, u1, w, cs, wob=0., blunt=0.):
            """끝 점이 REACH에 정확히 닿는 창. y1 = 끝의 세로 벌어짐"""
            for x in range(int(X0 + L * u0), int(X0 + L * u1) + 1):
                u = (x - X0) / L; v = min(1., max(0., (u - u0) / max(1e-6, u1 - u0))); env = min(1, v / .12) ** .6 * (max(0., 1 - v) ** (.62 if not blunt else .3) if v > .12 else 1); hw = w * env; c = y0 + y1 * u ** 1.15
                if wob: c += wob * math.sin(u * 9 - k * 1.4)
                for d in np.arange(-hw, hw + .1, .5):
                    e = abs(d) / (hw + .3); fl = noise(x / 13 - k * 2.2, d / 2.2 + 30)
                    if tail > .3 and noise(x / 6 + k, d / 2 + 9) < tail * .75: continue
                    if e > .62 and cs[0] == 4 and fl < .33: continue           # 가장자리 결
                    WT.put(a, x, c + d, R[cs[0] if e < .42 else cs[1] if e < .74 else cs[2]])
        if cls == 'long':
            lance(0, tail, head, half * pw, (4, 3, 2))
            if tier: [lance(s_ * 11, tail + .03, head * .72, 1.7 * pw, (3, 2, 2)) for s_ in (-1, 1)]
        elif cls == 'short':
            for q, (y1, u1, w) in enumerate(((-19, .78, 2.3), (17, .82, 2.3), (-10, .92, 2.7), (8, .95, 2.7), (0, 1, 3.4))): lance(y1, tail + .02 * (4 - q), max(tail + .05, head * u1), w * pw, (4, 3, 2) if q > 1 else (3, 2, 1))
            if tier: [lance(y1, tail, head * u1, 1.4 * pw, (3, 2, 1)) for y1, u1 in ((-28, .6), (25, .64))]
        else:
            lance(0, tail, head, half * pw, (3, 2, 1), blunt=1.); lance(0, tail, head * .985, half * .58 * pw, (4, 3, 2), blunt=1.)
            if k < 7: [lance(s_ * 15, tail + .3, head * (.9 if s_ < 0 else .86), 2.6 * pw, (3, 2, 2)) for s_ in (-1, 1)]
        rim(a, R[0])
        if part == 'spark': a[:] = 0
        def ring(u, ry, thick, c):
            cx = X0 + L * u
            for g in np.linspace(0, 6.283, 260):
                for d in np.arange(0, thick, .5): WT.put(a, cx + math.cos(g) * (ry * .27 + d * .5), y0 - math.sin(g) * (ry + d), R[c if math.cos(g) > -.2 else c - 1])
        rh = dict(long=15, short=19, axe=26)[cls]
        if part != 'spark' and tier == 1 and 1 <= k < 7: ring(.35 + .09 * k, rh * (.75 + .1 * k), 2 if k < 4 else 1, 4 if k < 4 else 3)
        if part != 'spark' and tier == 2:
            for q in range(4):
                g = k - q * .8
                if .4 < g < 7: ring(min(.97, .14 + .2 * q + .055 * g), rh * (1.35 - .16 * q) * (.62 + .11 * g), 2.5 if g < 3.5 else 1, 4 if g < 3 else 3 if g < 5 else 2)
            if 1 <= k < 7:                       # 줄기를 감는 나선 두 가닥
                for ph in (0, 3.14):
                    P = [(X0 + L * z, y0 + math.sin(z * 17 - k * 1.1 + ph) * (half + 6) * (1 - .55 * z)) for z in np.linspace(max(tail, .03), .93, 420)]
                    for z, (x, y) in enumerate(P):
                        if math.cos(z / 420 * 17 - k * 1.1 + ph) > -.35: WT.put(a, x, y, R[3]); WT.put(a, x, y + 1, R[2])
            if k in (1, 2, 3): WT.star(a, X0 + L - 3, y0, (17, 13, 8)[k - 1], R[4], R[3], (8, 6, 3)[k - 1])   # 끝에서 터지는 빛
        elif part != 'spark' and tier == 1 and k in (1, 2): WT.star(a, X0 + L - 3, y0, 7 if k == 1 else 4, R[4], R[3], 2)
        up = {'fire': -.09, 'holy': -.05}.get(el, .03)
        for u, v, vx, t0, an in ([] if part == 'body' else PP):
            dt = tm - t0
            if 0 <= dt < (60 if kind == 'bolt' else 120):
                x, y = X0 + L * u * .97 + vx * dt, y0 + v * (half + 9) + up * dt; g = int(dt / (30 if kind == 'bolt' else 35))
                if el == 'none': leaf(a, x, y, dt / 25 + an, R, tier == 2)
                else:
                    WT.particle(a, kind, x, y, g, R, an)
                    if tier == 2 and kind != 'bolt' and an > 3: blob(a, x, y, 1.7 - .5 * g, R, 4 - min(2, g)) if g < 3 else None
        a[:, TX + REACH[cls] + 1:][:, :] = a[:, TX + REACH[cls] + 1:] * (tier > 0)      # 노말은 끝 너머 0
        hx_, hy_ = ((26, 40.5), (39, 40.7), (38.5, 39.7))[fi]                             # 칼날 자리: 주먹에서 무기 끝까지 기운 선을 따라 비움
        for x in range(TX + 22, X0):
            c = TY - (hy_ + (ty - hy_) * (x - TX - hx_) / (tx - hx_)); ax = cls == 'axe' and x > X0 - 22; a[max(0, int(c - (15 if ax else 3))):int(c + (18 if ax else 4)), x] = 0
        a[:, :TX + (22, 36, 36)[fi]] = 0                                                               # 몸·얼굴 자리
        fr.append(a)
    fr.append(np.zeros((TH, TW, 4), np.uint8)); export(name, fr, TT, out, (TW, TH), (TX, TY), False)

SW, SH, SX, SY = 288, 200, 144, 164              # 기 모으기 + 베는 궤적(몸과 같이 시작, 총 500ms)
ST = [50, 25, 25, 25, 25, 25, 18.75, 18.75, 25, 25, 237.5]      # 몸 f04 150 / f05 175 / f06 212.5 / f07 262.5ms 경계에 맞춤
SBODY = [0, 2, 2, 3, 3, 4, 5, 5, 6, 6, 7]                       # 궤적 장마다 그때 나오는 몸 장
SFK = 'super_finisher'; AP = 'C:/GameDev/BeltScrollGame/art_preview/weapons/'
def sf_mask(cls, f, need=1):
    """구운 무기 그림 자리(같은 종류 16종의 합)를 궤적 캔버스로"""
    import glob
    m = np.zeros((SH, SW), int)
    for d in glob.glob(AP + cls + '_*/'):
        l = json.load(open(d + 'layer.json'))['frames'][SFK][f]; g = np.array(Image.open(d + l['png']).convert('RGBA'))[..., 3] > 0
        x, y = l['x'] + SX - 96, l['y'] + SY - 148; h, w = g.shape; m[y:y + h, x:x + w] += g
    return m >= need
def biggest(a):
    """무기 자리에 잘려 떨어진 조각은 지우고 가장 큰 덩어리만"""
    m = a[..., 3] > 0; seen = np.zeros(m.shape, bool); big = []
    for y0, x0 in zip(*np.where(m)):
        if seen[y0, x0]: continue
        q = [(y0, x0)]; seen[y0, x0] = True
        for y, x in q:
            for v in (-1, 0, 1):
                for u in (-1, 0, 1):
                    Y, X = y + v, x + u
                    if 0 <= Y < m.shape[0] and 0 <= X < m.shape[1] and m[Y, X] and not seen[Y, X]: seen[Y, X] = True; q.append((Y, X))
        if len(q) > len(big): big = q
    k = np.zeros(m.shape, bool)
    if big: k[tuple(np.array(big).T)] = True
    a[~k] = 0
TIP = [(-55, 10), (-24, -5), (26, -5), (62, 10), (77, 35), (71, 75)]; HND = [(-14.5, 28), (0, 28), (18, 31), (25.5, 34), (33.5, 37.5), (35, 50)]   # review_1227_super_wave/table.md
def swing(cls, tier, el, name, out, R=None):
    R = R or RAMPS[el if el != 'none' else 'none%d' % tier]; kind = WT.EL_KIND[el][0]; q_ = dict(long=1.02, short=.70, axe=.77)[cls]; fr = []; rn = np.random.RandomState(hash_(name) + 5)
    n = 300; hd = crv(HND, n); tp = hd + (crv(TIP, n) - hd) * q_; M = [(rn.uniform(0, 6.283), rn.uniform(26, 58), rn.uniform(.15, 1), rn.uniform(0, .45)) for _ in range((12, 26, 48)[tier])]
    for k in range(len(ST)):
        a = np.zeros((SH, SW, 4), np.uint8)
        P = lambda p: (SX + p[0], SY - p[1])
        if 1 <= k <= 4:                          # 50~150ms: 사방에서 칼로 빨려 드는 줄 + 칼 둘레 빛
            g = k / 4; h0, t0 = np.array(HND[0], float), tp[0]; d = (t0 - h0) / np.hypot(*(t0 - h0)); nn = np.array([-d[1], d[0]]); Lb = np.hypot(*(t0 - h0))
            for an, r0, u, dl in M:
                z = min(1, max(0, (g - dl) / .55))
                if 0 < z < 1:
                    c = h0 + d * Lb * u; r1 = r0 * (1 - z) ** 1.3; r2 = r1 + 9 * (1 - z) + 2; v = np.array([math.cos(an), math.sin(an)]); A, B = P(c + v * r1), P(c + v * r2)
                    if el == 'none' : leaf(a, *A, an + k, R, tier == 2)
                    WT.line(a, A, B, R[3 if z > .4 else 2]); WT.put(a, *A, R[4])
            for sg in (-1, 1):                   # 칼날은 비우고 둘레만 밝힘
                for z in np.linspace(.12, 1.06, 110):
                    o = 3.2 + (1.5 + 2.2 * tier) * g * (.55 + .45 * math.sin(z * 14 - k * 2.1 + sg)) * (1 - abs(z - .55)); 
                    for w in np.arange(3, o + .6 * tier, .5): WT.put(a, *P(h0 + d * Lb * z + nn * sg * w), R[4 if w < 3.8 else 3 if w < 5 else 2])
            if cls == 'axe':                     # 도끼날은 축에서 옆으로 나오므로 날 둘레도 밝힘
                m0 = sf_mask(cls, SBODY[k], 8); d0 = m0.copy()
                for w in range(1, 2 + tier):
                    d1 = d0.copy()
                    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): d1 |= np.roll(np.roll(d0, dy, 0), dx, 1)
                    for y, x in zip(*np.where(d1 & ~d0)):
                        if noise(x / 5 + k * 1.7, y / 5) < .2 + (.16, .22, .3)[tier] * g + .06 * (2 - w): a[y, x] = tuple(R[4 if w == 1 else 3 if w == 2 else 2]) + (255,)
                    d0 = d1
            if k >= 3: WT.star(a, *P(t0), (5, 9, 15)[tier] - (4 - k) * 3, R[4], R[3], (2, 4, 7)[tier])
        if 5 <= k <= 9:                          # 150~275ms: 뒤 → 바닥 가까이 → 앞 수평 → 앞 위
            u0, u1 = ((0, .6), (.14, .8), (.36, .8), (.5, 1), (.78, 1))[k - 5]; th = dict(long=.3, short=.28, axe=.46)[cls] * (1, .95, .8, .5, .25)[k - 5] * (1 + .12 * tier)
            for r in np.linspace(1, 0, 60):
                for i in range(int(u0 * (n - 1)), int(u1 * (n - 1)) + 1):
                    v = (i / (n - 1) - u0) / (u1 - u0); w = th * math.sin(math.pi * min(1, v * .93 + .02) ** .75)
                    if r * w > w or w < .01: continue
                    p = tp[i] + (hd[i] - tp[i]) * r * w
                    if r > .5 and noise(i / 16 - k * 2, r * 6) < .42: continue
                    WT.put(a, *P(p), R[4 if r < .25 else 3 if r < .5 else 2 if r < .8 else 1])
            if tier:                             # 바깥에 한 줄(레전드 두 줄) 더
                for j in range(tier): stroke(a, [P(tp[i] + (tp[i] - hd[i]) * (.12 + .11 * j)) for i in range(int((u0 + .06) * (n - 1)), int((u1 - .05) * (n - 1)))], 2.4 - .7 * j, R, 3 - j)
            rim(a, R[0])
            a[sf_mask(cls, SBODY[k])] = 0; biggest(a)      # 그려진 무기 자리(16종 합)
        if 1 <= k <= 4: a[sf_mask(cls, SBODY[k], 8)] = 0      # 기 모으는 빛은 절반 이상이 겹치는 자리만 비움
        fr.append(a)
    export(name, fr, ST, out, (SW, SH), (SX, SY), False)

def export(name, fr, T, out, size, org, loop):
    d = f'{out}/{name}'; os.makedirs(d, exist_ok=True)
    for i, a in enumerate(fr): Image.fromarray(a).save(f'{d}/f{i:02d}.png')
    json.dump(dict(animation=name, fps=20, speed_fps=20.0, loop=loop, durations=[t / 50 for t in T], duration_ms=float(sum(T)), frame_size=list(size), origin='floor', origin_in_frame=list(org), scale=3,
                   opaque_px=[int((a[..., 3] > 0).sum()) for a in fr]), open(d + '/timing.json', 'w'), indent=1)
COMBO = [('long', 0, 'none'), ('long', 1, 'ice'), ('axe', 2, 'fire'), ('short', 2, 'lightning'), ('long', 2, 'none')]
def nm(c, t, e): return f"{c}_{'nrl'[t]}_{e}"
if __name__ == '__main__':
    out = sys.argv[1]
    for c, t, e in COMBO:
        n = nm(c, t, e); wave(c, t, e, 'sfwave_' + n, out); swing(c, t, e, 'sfswing_' + n, out); thrust(c, t, e, 'cw_' + n, out)      # 기공파 ki()는 사용자 결정으로 뺌(12/27)
