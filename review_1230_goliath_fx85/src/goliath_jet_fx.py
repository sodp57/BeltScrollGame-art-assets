"""12/26 골리앗 급강하 솟기: 부츠 분사 3종. 분사구 자리 = art-assets review_1226_goliath_jet/table.md (192x208, 발 (96,196)).
goliath5_jet_ready  dive_ready와 같이 시작, 몸 뒤, 300ms: 발밑 증기 -> 130ms에 분사구가 열리며 불씨가 모이고 작은 불
goliath5_jet_flame  dive f00과 같이 시작, 몸 뒤, 몸을 따라 올라감, 480ms: 터지는 불꽃 -> 불꽃 꼬리
goliath5_jet_blast  dive f00과 같이 시작, 솟은 자리 바닥에 남음, 몸 뒤, 1000ms: 낮은 먼지 고리 + 그을음 + 연기 기둥. 판정 없음
usage: python goliath_jet_fx.py <out_dir>"""
import os, sys, math, json
import numpy as np
import goliath_v5_fx as G, boss_extra_fx as B, bomb_v5_fx as K, mask_v5_fx as M
HOT = K.HOT; W, H = 260, 320; OX = 130
READY = [((57, 189), -170, 11), ((107, 189), -170, 9)]; RISE = [[((70, 198), -93, 14), ((110, 195), -103, 12)], [((76, 198), -88, 14), ((102, 191), -128, 13)]]
S = G.S; at_ = lambda p: (96 + (p[0] - 96) * S, 196 + (p[1] - 196) * S); READY = [(at_(p), a, w * S) for p, a, w in READY]; RISE = [[(at_(p), a, w * S) for p, a, w in q] for q in RISE]
WARM = ["#f4efec", "#d8d0cf", "#b3abb0", "#8b838d", "#675f6b", "#494250"]; DUST = ["#c9c0b7", "#aaa198", "#8c837e", "#6f6764", "#565053", "#423d43"]


def setup(oy): M.W, M.H, M.GAS, M.EDGE, M.OY = W, H, WARM, "#3a333d", oy + 60


def flame(c, x, y, ang, ln, w, f, seed, hot=1.0):
    """입구에서 부풀었다가 뾰족해지는 불꽃. 가장자리가 장마다 흔들림"""
    a = math.radians(ang); dx, dy = math.cos(a), -math.sin(a); r = np.random.default_rng(seed * 97 + f); ph = r.uniform(0, 6.28); n = int(ln * 1.5) + 3
    for k, (kw, kl, col) in enumerate(((1, 1, HOT[5]), (.82, .9, HOT[4]), (.6, .72, HOT[2]), (.36, .5 * hot, HOT[0]))):
        for i in range(n):
            s = i / (n - 1); half = w * .5 * kw * (.8 + .45 * math.sin(math.pi * min(1, s * 1.7))) * (1 - s) ** .65 * (1 + .22 * math.sin(s * 11 - f * 2.4 + ph)); q = s * ln * kl; sway = math.sin(s * 5 - f * 1.9 + ph) * 1.6 * s
            if half > .45: c.disc(x + dx * q - dy * sway, y + dy * q + dx * sway, half, half, col)
    for i in range(3):                                                                     # 떨어져 나온 불티
        s = r.uniform(.75, 1.25); o = r.uniform(-.45, .45) * w; px, py = x + dx * s * ln - dy * o, y + dy * s * ln + dx * o; c.line(px, py, px + dx * 2, py + dy * 2, HOT[(2, 3, 4)[i]])


def ready():
    oy = 230; setup(oy); sx, sy = OX - 96, oy - 196; n1, n2 = B.noise(W, H, 61, 3), B.noise(W, H, 62, 7); fr = []; r = np.random.default_rng(8); MS = 37.5
    lob = [(((-41, 9)[i % 2] + r.uniform(-6, 4)) * S, r.uniform(3, 7.5) * S, r.uniform(-.5, 5), r.uniform(3.5, 5.5), r.uniform(6, 15) * S, r.uniform(2, 9) * S) for i in range(20)]; em = [(i % 2, r.uniform(-2.7, 2.7), r.uniform(9, 20), r.uniform(3, 6)) for i in range(22)]
    for f in range(8):
        c = B.Canvas(W, H); L = []; warp = (np.roll(n1, -f * 2, 0) * .5 + n2 * .5) * 2 - 1
        for x, rad, b, l, back, up in lob:
            q = (f + 1 - b) / l
            if 0 < q < 1: e = 1 - (1 - q) ** 2; L.append((OX + x - back * e * (1.3 if f > 3 else .6), oy + 1 - rad * .55 - up * e, rad * (.55 + .5 * min(1, q * 2.5)) * (1 - max(0, q - .5) / .5) ** .7, q * .5))
        L and M.mass(c, L, n2, warp, 0, .1)
        if f >= 3:                                                                         # 분사구가 열린 뒤: 불씨가 입구로 모이고 불이 붙음
            for (p, a, w), k in zip(READY, (0, 1)): flame(c, sx + p[0], sy + p[1], a, (5, 9, 12, 16, 20)[f - 3] * S, w * (.55, .62, .7, .8, .9)[f - 3], f, k + 3)
            for k, a, d, b in em:
                q = (f - b + 1) / 3
                if 0 <= q < 1: p = READY[k][0]; R = d * S * (1 - q); x, y = sx + p[0] - 4 - abs(math.cos(a)) * R, sy + p[1] + math.sin(a) * R * .8; c.line(x, y, x - 1.5 * abs(math.cos(a)), y + math.sin(a), HOT[(2, 3, 4)[int(q * 3)]])
        fr.append(c)
    K.save("goliath5_jet_ready", fr, (OX, oy), False, "with dive_ready f00, BEHIND the body, 300 ms + one empty frame. Steam, then embers gather at the opened boot nozzles from 112 ms (dive_ready f01 = 130 ms)", fps=1000 / MS, layer="behind")


def rise():
    oy = 110; sx, sy = OX - 96, oy - 196; fr = []; LN = (30, 62, 74, 68, 58, 64, 54, 60, 52, 58, 50, 56, 48, 52, 44, 46); WD = (1.5, 1.45, 1.25, 1.1)
    for f in range(16):
        c = B.Canvas(W, H); S = RISE[0 if f < 4 else 1]
        for k in (1, 0): (p, a, w) = S[k]; flame(c, sx + p[0], sy + p[1], a, LN[f] * G.S * (1, .84)[k], w * (WD[f] if f < 4 else 1), f, k + 11)
        fr.append(c)
    K.save("goliath5_jet_flame", fr, (OX, oy), False, "with dive f00, BEHIND the body and MOVING with it (same y as enemy.sprite), 480 ms + one empty frame. Nozzles switch with the body at 120 ms", fps=1000 / 30, layer="behind")


def blast():
    oy = 262; setup(oy); n1, n2 = B.noise(W, H, 71, 3), B.noise(W, H, 72, 7); fr = []; r = np.random.default_rng(12); N = 25; MS = 40
    ring = [((-1 if i % 2 else 1) * r.uniform(14, 47), r.uniform(-1.5, 4), r.uniform(3.2, 6), r.uniform(-.5, .8), r.uniform(8, 13)) for i in range(30)]
    col = []; h = 0.0                                                                      # 두 줄기가 바닥에서 떠오르며 하나로 뭉침: 크기가 들쭉날쭉한 덩이
    while h < 172:
        k = h / 172
        for x0 in (-25, 10): col.append(((x0 * (1 - .55 * k) - 7 * .55 * k + r.uniform(-5, 5)) * S, h + r.uniform(-4, 4), r.choice([5.5, 7.5, 10, 13], p=[.3, .3, .25, .15]) * (1.08 - .5 * k) * S, r.uniform(.8, 1.2), r.uniform(-1, 1)))
        h += 7.5
    emb = [(((-24, 10)[i % 2] + r.uniform(-4, 4)) * S, r.uniform(-1, 1), r.uniform(2.2, 4.8), r.uniform(5, 13)) for i in range(18)]
    for f in range(N):
        c = B.Canvas(W, H); t = (f + .5) * MS; warp = (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1
        for x0, rx in ((-25 * S, 13 * S), (10 * S, 11 * S)):                                               # 그을음: 끝에 점점이 사라짐
            g = min(1, (f + 1) / 3); d = ((c.xx + .5 - OX - x0) / (rx * g)) ** 2 + ((c.yy + .5 - oy - 2) / (rx * .3 * g)) ** 2 + (n1 - .5) * .7; keep = n1 > max(0, f - 16) / 8
            c.put((d < 1) & keep, "#2b2427"); c.put((d < .45) & keep, "#191519")
            if f < 9: c.put((d < .5) & (n1 > .35 + f * .07), HOT[min(7, 3 + f // 2)])
        L = []; M.GAS, M.EDGE = DUST, "#3f3a3d"
        for x, y, rad, b, l in ring:                                                       # 낮고 옅은 먼지 고리
            q = (f + 1 - b) / l
            if 0 < q < 1: e = 1 - (1 - q) ** 2.4; L.append((OX - 7 + x * (.35 + .65 * e), oy + 1 + y - rad * .4 - 2 * q, rad * (.6 + .4 * min(1, q * 3)) * (1 - max(0, q - .35) / .65) ** .8, q * .6 * np.sign(x)))
        L and M.mass(c, L, n2, warp, max(0, f / 12 - .45) * .5, .1)
        L = []; M.GAS, M.EDGE = WARM, "#5b525c"
        for x, h, rad, l, tn in col:                                                       # 분사구가 지나간 길에 남는 연기: 위쪽이 먼저 풀림
            q = (t - 50 - max(0, h) / .6) / ((840 - h * 1.7) * l)
            if 0 < q < 1: L.append((OX + x + tn * 7 * q + math.sin(h * .05 + f * .13) * 3 * q, oy - 2 - rad * .5 - h - 15 * q ** .8, rad * (.55 + .6 * min(1, q * 3)) * (1 - max(0, q - .7) / .3) ** .6, tn * .5 + q * .5))
        if L:
            P = B.Canvas(W, H); e = max(0, f - 9) / (N - 10); M.mass(P, L, n1 * .45 + np.roll(n2, -f, 0) * .55, warp * 1.3, e * .62, .15 + e * .7)
            m = P.a[..., 3] > 0; al = .92 - .5 * e; P.a[m, 3] = int(255 * al)
            im = B.Image.fromarray(c.a, "RGBA"); im.alpha_composite(B.Image.fromarray(P.a, "RGBA")); c.a = np.array(im)
        if f < 3:                                                                          # 바닥에 부딪혀 옆으로 눕는 불
            for x0 in (-25, 10):
                for s in (-1, 1): flame(c, OX + x0 * S + s * 3, oy + 1, 180 if s < 0 else 0, (15, 20, 11)[f] * S, (6, 6, 3.4)[f] * S, f, x0 + 40 + s, .8)
        for x, v, u, l in emb:
            if f < l: y = oy - 2 - u * f + .14 * f * f; X = OX + x + v * 2.6 * f; y < oy + 2 and c.line(X, y, X - v, y + 1, HOT[1 if f < 3 else 3 if f < 7 else 5])
        fr.append(c)
    K.save("goliath5_jet_blast", fr, (OX, oy), False, "with dive f00 at the take-off feet position, STAYS on the floor, BEHIND the body, above its shadow, 1000 ms + one empty frame. No damage: ring is low, grey, within 50 px", fps=1000 / MS, layer="behind")


if __name__ == "__main__":
    assert len(sys.argv) > 1, "출력 폴더를 줄 것(설치는 통과 뒤)"
    os.makedirs(K.OUT, exist_ok=True); ready(); rise(); blast()
    for n in ("ready", "flame", "blast"): p = f"{K.OUT}/goliath5_jet_{n}/timing.json"; t = json.load(open(p)); t["recipe"] = "tools/goliath_jet_fx.py"; json.dump(t, open(p, "w"), indent=1)
