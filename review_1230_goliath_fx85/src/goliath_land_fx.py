"""12/26 골리앗 급강하 착지(사용자: 넓고 화려하게). goliath5_dive_land 한 종만 다시 만듦. dive_fx, 발 기준, 몸과 같이 뒤집음, 몸 앞.
착지 장(dive_land f02 = 150ms)과 같이 시작. 섬광 -> 충격 고리(판정 = 그림 50 x 17.5) -> 철판·돌·불티가 양옆으로 -> 낮은 먼지.
밝고 또렷한 것은 판정 안. 밖(+-80)은 흐린 먼지와 작은 조각만. 몸(발 위 10px부터)이 있는 자리는 비움.
usage: python goliath_land_fx.py <out_dir>"""
import sys, os, json, math, glob
import numpy as np
from PIL import Image
import goliath_v5_fx as G, boss_extra_fx as B, bomb_v5_fx as K, mask_v5_fx as M, orc_rock_v5_fx as R
K.OUT = sys.argv[1]; HOT = K.HOT; W, H, OX, OY = 220, 130, 110, 100; RX, RY, TIP, MS, N = 50, 17.5, G.CON, 40, 27
FIN = os.environ.get("GOL_FIN") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "enemy_v2", "_wip", "goliath_v5", "fin")
BODY = [np.array(Image.open(p).convert("RGBA"))[..., 3] > 0 for p in sorted(glob.glob(FIN + "/dive_land/f*.png"))]; END = np.cumsum(json.load(open(os.environ.get("GOL_MS", FIN) + "/dive_land/ms.json")))
DUST = ["#d6cdc4", "#b3a99f", "#8f867f", "#6e6764", "#524d50", "#3b373d"]; FAR = ["#a39a93", "#8f8781", "#7b7471", "#686264", "#565156", "#48444a"]
STONE = (["#4f484b", "#7a706c", "#a79c92"], ["#d9d0c4", "#a79c92"]); IRON = (["#2c2e39", "#4a4e5c", "#767c8c"], ["#c3cad6", "#8f97a6"])
M.W, M.H, M.OY = W, H, OY + 8; G.W, G.H, G.OX, G.OY = W, H, OX, OY


def body(ms):
    a = BODY[min(len(BODY) - 1, int(np.searchsorted(END, 150 + ms, "right")))]; m = np.zeros((H, W), bool); y0 = 196 - OY; m[:] = a[y0:y0 + H, :W] if a.shape[0] >= y0 + H and a.shape[1] >= W else False
    if not m.any():
        for y, x in zip(*np.nonzero(a)):
            Y, X = y - 196 + OY, x - 96 + OX
            if 0 <= Y < H and 0 <= X < W: m[Y, X] = True
    return m, m & (np.mgrid[:H, :W][0] < OY - 10)


def alpha(c, L, al):
    a = L.a.copy(); a[a[..., 3] > 0, 3] = int(255 * al); im = Image.fromarray(c.a, "RGBA"); im.alpha_composite(Image.fromarray(a, "RGBA")); c.a = np.array(im)


def bank(lobes, f, n1, n2, ramp, edge, cut=0.0, tone=0.0):
    """lobes = (x0, x1, 높이, 반지름, 시작, 길이). 바깥으로 밀려 나가며 풀림"""
    M.GAS, M.EDGE = ramp, edge; L = B.Canvas(W, H); P = []; warp = (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1
    for x0, x1, y, r, b, l in lobes:
        q = (f + 1 - b) / l
        if 0 < q < 1: e = 1 - (1 - q) ** 2.6; P.append((OX + x0 + (x1 - x0) * e, OY + 2 + y - r * .45 - 5 * q, r * (.5 + .6 * min(1, q * 3)) * (1 - max(0, q - .45) / .55) ** .8, q * np.sign(x1)))
    if P: M.mass(L, P, n1 * .5 + np.roll(n2, -f, 0) * .5, warp * 1.2, cut, tone)
    return L


def ring(c, f):
    k = (.5, .84, 1, 1, 1, 1, 1, 1)[f]; w = (3.4, 3.2, 2.6, 2, 1.6, 1.2, .9, .7)[f]; cols = ((0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (6, 6))[f]
    for i in range(420):
        a = 2 * math.pi * i / 420; s = math.sin(a)
        if f > 2 and math.sin(a * 9 + 1.3) + .7 * math.sin(a * 17 + f * .4) < (f - 5) * .42 - .55: continue
        z = max(.6, w * (.62 + .38 * s)); x, y = OX + (RX - z) * k * math.cos(a), OY + (RY - z * .6) * k * s; c.disc(x, y + .7, z, max(.55, z * .62), HOT[min(7, cols[1])])
        if z > .9: c.disc(x, y, z * .6, max(.5, z * .36), HOT[cols[0]])


def main():
    r = np.random.default_rng(26); n1, n2 = B.noise(W, H, 81, 3), B.noise(W, H, 82, 7); fr = []
    far, near, plume = [], [], []
    for s in (-1, 1):
        for i in range(17): x = r.uniform(48, 74); far.append((s * r.uniform(28, 42), s * x, r.uniform(-9, 9), r.uniform(6, 10.5) * (1.2 - (x - 48) / 52), r.uniform(0, 3.5), r.uniform(16, 27)))
        for a, R0, b0, n in (((20, 7.5, .8, 6), (57, 5, 2.4, 4)) if s < 0 else ((31, 6.6, 1.2, 6), (74, 4, 2.8, 3))):      # 크기 다른 덩이를 겹쳐 네 무더기, 사이는 비움(고르게 놓으면 구슬 줄)
            for i in range(n): u = math.radians(a + r.uniform(-9, 9)); near.append((s * 24 * math.cos(u), s * 45 * math.cos(u) + r.uniform(-3, 3), 16 * math.sin(u) - (0, 4, 1, 5, 2, 3)[i], R0 * (1, .75, .62, .5, .85, .4)[i], b0 + i * .35, r.uniform(11, 20)))
        for x, h, rad, b in ((40, 4, 9, -.6), (47, 5, 8.5, -.4), (45, 14, 9, -.2), (50, 19, 7.5, 0), (46, 26, 7, .3), (54, 28, 6.4, .5), (50, 36, 6, .8), (58, 35, 4.8, 1), (56, 44, 4.6, 1.3), (61, 47, 3.2, 1.6), (62, 26, 3.6, 1), (53, 53, 2.8, 1.9)): plume.append((s, x + r.uniform(-1, 1), h * (1 if s < 0 else .88) + r.uniform(-2, 2), rad, b, r.uniform(10, 16)))
    chips = []
    for s in (-1, 1):                                                                       # 큰 조각은 판정 안쪽에 떨어지고 작은 것만 멀리
        for i in range(13): big = i < 5; chips.append((s, (47, 38, 52, 42, 33)[i] if big else r.uniform(30, 52), r.uniform(-4, 9), r.uniform(.2, 1.1) if big else r.uniform(1.2, 2.7), r.uniform(4.2, 6.8) if big else r.uniform(3.4, 6.9), r.uniform(3.6, 5.4) if big else r.uniform(1.4, 2.2), i % 5 in (0, 3), r.uniform(0, 6), r.uniform(.4, 1) * s, i))
    emb = [(-1 if i % 2 else 1, r.uniform(28, 46), r.uniform(.6, 3.2), r.uniform(3, 8.6), r.uniform(7, 15), r.uniform(-4, 8)) for i in range(44)]
    cr = [[(0, 0), (-12, 4), (-26, 1), (-41, 5), (-56, 2), (-74, 4)], [(-12, 4), (-22, 9), (-35, 11)], [(-26, 1), (-38, -4), (-52, -6)], [(0, 0), (5, 3), (12, 2)], [(-41, 5), (-52, 9), (-61, 8)], [(0, 0), (-4, 7), (-13, 13)]]
    for f in range(N):
        c = B.Canvas(W, H); full, bd = body(f * MS); e = f / (N - 1)
        L = bank(far, f, n1, n2, FAR, FAR[5], max(0, e - .45) * 1.0, .1); alpha(c, L, .78 - .4 * e)                                   # 판정 밖: 흐리고 납작한 먼지
        if f < 4: g = (.5, .84, 1, 1)[f]; d = ((c.xx + .5 - OX) / (RX * g)) ** 2 + ((c.yy + .5 - OY) / (RY * g)) ** 2; T = B.Canvas(W, H); an = np.arctan2((c.yy + .5 - OY) / RY, (c.xx + .5 - OX) / RX); ray = np.sin(an * 11 + 1) + .7 * np.sin(an * 19 + 2) + .5 * np.sin(an * 5); T.put((d < 1) & (d > (0, 0, .2, .5)[f]) & (ray > (-9, -.2, .3, .7)[f] - d * .5), HOT[(1, 2, 3, 4)[f]]); alpha(c, T, (.9, .6, .45, .35)[f])      # 고리 안 바닥이 달아오름
        G.OX = OX + TIP; f < N - 5 and [G.crack(c, p, min(1, .4 + f * .3), f, min(7, 1 + f // 2)) for p in cr]; G.OX = OX
        if f < 8: ring(c, f)
        full[OY + 2:] = False; c.a[full] = 0
        L = B.Canvas(W, H); M.GAS, M.EDGE = DUST, "#2b282e"; P = []                                                                  # 양옆으로 솟는 흙기둥
        for s, x, h, rad, b, l in plume:
            q = (f + 1 - b) / l
            if 0 < q < 1: u = 1 - (1 - min(1, q * 1.9)) ** 2; P.append((OX + s * (x - 9 + 9 * u + 5 * q), OY - h * u + 13 * max(0, q - .5) ** 1.3 - rad * .3, rad * (.6 + .5 * min(1, q * 4)) * (1 - max(0, q - .35) / .65) ** .75, s * (.3 + q)))
        if P: M.mass(L, P, n1 * .5 + n2 * .5, (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1, max(0, f / 14 - .35) * .75, -.15); alpha(c, L, .95 if f < 5 else max(.5, .95 - (f - 4) * .05))
        if f < 4:                                                                                                                       # 기둥 뿌리에서 비스듬히 뿜는 불
            for s in (-1, 1):
                for j, (a, ln) in enumerate(((84, 42), (71, 60), (58, 43), (42, 24))):
                    ln *= (.62, 1, .9, .7)[f] * (1 if s < 0 else .85); a = math.radians(a + 5 * (s > 0)); t0 = (0, 0, .35, .65)[f]
                    for lay, (k, col) in enumerate(((1, HOT[4]), (.62, HOT[2]), (.3, HOT[0]))):
                        if lay == 2 and f > 1: continue
                        for i in range(40):
                            u = t0 + (1 - t0) * i / 39; z = 4.3 * k * (1 - u) ** .7 * (1, 1, .75, .5)[f] * min(1, .35 + i / 9)
                            if z > .4: c.disc(OX + s * ((33 if s < 0 else 43) + math.cos(a) * ln * u + math.sin(u * 8 + j) * .8), OY + 2 - math.sin(a) * ln * u, z, z, col)
        for s, x, y, vx, vy, z, iron, rot, sp, k in chips:
            t = f - (k % 4) * .8 + .2
            if t < 0: continue
            X = x + vx * t; Y = y - 2 - vy * t + .52 * t * t
            if Y > y + 1 and t > 2:                                                                                                   # 떨어진 뒤 바닥에 잠깐 남고 꺼짐
                td = (vy + math.sqrt(vy * vy + 4 * .52 * 3)) / 1.04
                if t > td + 5: continue
                X = x + vx * td + vx * .3 * min(3, t - td); Y = y + 1; z *= max(.45, 1 - (t - td) * .12); rot += sp * td
            else: rot += sp * t
            Lc = B.Canvas(W, H); R.RAMP, R.CUT = IRON if iron else STONE; R.shard(Lc, OX + s * X, OY + Y, max(1.1, z), rot, k); Lc.outline("#17151b") if z > 1.8 else None; c.over(Lc)
        L = bank(near, f, n1, n2, DUST, "#2b282e", max(0, e - .3) * 1.2, .1); c.over(L)
        for s, x, vx, vy, l, y in emb:
            if 2 <= f < l:
                P = [(OX + s * (x + vx * t), OY + y - vy * t + .3 * t * t) for t in (f, f + (.9 if f < 5 else .5))]
                if P[1][1] < OY + 13 and abs(P[1][0] - OX) < 82: q = f / l; c.line(*P[0], *P[1], HOT[1 if q < .2 else 2 if q < .4 else 3 if q < .65 else 5])
        if f < 2: G.flash(c, OX + TIP, OY - 1, (19, 24)[f], f, ("#ffffff", "#fff1a8"), 41)
        c.a[bd] = 0
        xs = np.nonzero((c.a[..., 3] > 0).any(0))[0]; ys = np.nonzero((c.a[..., 3] > 0).any(1))[0]
        hot = np.isin((c.a[..., :3].astype(int) * (65536, 256, 1)).sum(-1), [int(h[1:], 16) for h in HOT[:3]]) & (c.a[..., 3] > 0); hx = np.nonzero(hot.sum(0) > 2)[0]
        fr.append(c)
        len(xs) and print(f, "x", xs.min() - OX, xs.max() - OX, "top", OY - ys.min(), "bright", (hx.min() - OX, hx.max() - OX) if len(hx) else None)
    K.save("goliath5_dive_land", fr, (OX, OY), False, "dive_fx at the feet, MUST be flipped with the body, starts at the landing frame dive_land f02 (150 ms). Bright ring = damage ellipse 50 x 17.5 native; outside it only dim dust and small chips to +-80. Body pixels above the feet are empty", fps=25)
    p = K.OUT + "/goliath5_dive_land/timing.json"; t = json.load(open(p)); t["recipe"] = "tools/goliath_land_fx.py"; json.dump(t, open(p, "w"), indent=1)


main()
