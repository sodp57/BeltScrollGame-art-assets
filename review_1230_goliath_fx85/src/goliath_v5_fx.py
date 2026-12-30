"""12/26 goliath (stage 3 boss) effects that do not depend on the new body's pose. Stone grey, heat orange only in cracks.
goliath5_spikes     shockwave_fx LOOP: danger zone = GroundWave.half_size.x 40 WORLD px = +-13 native (the 11/14 art was +-40); dark rubble behind is harmless
goliath5_slam       slam_fx_layers: a fissure runs FORWARD from the drill (contact = feet + 35) and spikes erupt along it. Slam box = 20..100 from the feet = -15..+65 from the contact
goliath5_drill_dust slam_fx (used by the quake's drill-in, no damage): short stone spray at the drill
goliath5_dive_land  dive_fx at the feet: radius 150 WORLD px = +-50 native
goliath5_rock_land  quake_rock_fx: radius 55 WORLD px = +-18 native
goliath5_overheat   phase2_fx: steam and heat bursting up round the body, no ring (no damage)
goliath5_roar_wave  roar_fx: orc5_roar_wave in violet, radius 140 native
usage: python goliath_v5_fx.py [out_dir]"""
import os, json, math
import numpy as np
from PIL import Image, ImageDraw
import boss_extra_fx as B
import bomb_v5_fx as K
import mask_v5_fx as M
import orc_rock_v5_fx as R
W, H = M.W, M.H; OX, OY = 96, 130; OUT = K.OUT
DUST = ["#e4ddd4", "#bfb5ab", "#988e87", "#706866", "#4c4649", "#322e34"]; EDGE = "#17151b"
STEAM = ["#ffffff", "#e9e6ea", "#c9c4cc", "#a29ca8", "#77707e", "#544e5c"]
S = float(os.environ.get("GOL_S", 1)); CON = round(35 * S)      # 몸 배율(12/30, 85% = 0.85), 드릴 접점(발 앞)
ROCK = ["#d9d0c4", "#a79c92", "#7a706c", "#4f484b"]; HOT = K.HOT; VIO = ("#e0c4ff", "#9a5cf0")


def save(name, *a, **k):
    K.save(name, *a, **k); p = os.path.join(OUT, name, "timing.json"); t = json.load(open(p)); t["recipe"] = "tools/goliath_v5_fx.py"; json.dump(t, open(p, "w"), indent=1)


def ext(name, fr): print(name, [(int(x.min() - OX), int(x.max() - OX), int(OY - y.min())) if len(x) else None for y, x in (np.nonzero(c.a[..., 3]) for c in fr)])
def fields(seed): return B.noise(W, H, seed, 3), B.noise(W, H, seed + 1, 7)


def spike(c, x, base, h, w, lean, hot=0):
    """faceted stone spike: lit left face, dark right face, optional glowing foot"""
    if h < 2: return
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); tip = (x + lean * h, base - h); rid = (x + w * .12 + lean * h * .15, base)
    f = lambda col: tuple(B.rgb(col)) + (255,)
    d.polygon([(x - w, base), tip, rid], fill=f(ROCK[1])); d.polygon([rid, tip, (x + w, base)], fill=f(ROCK[3])); d.polygon([(x + w * .1, base), tip, (x + w * .5, base)], fill=f(ROCK[2])); d.line([(x - w * .55, base - h * .2), (tip[0] - .4, tip[1] + h * .12)], fill=f(ROCK[0]))
    L = B.Canvas(W, H); L.a = np.array(im); L.a[L.a[..., 3] < 255] = 0
    if hot: m = (L.a[..., 3] > 0) & (L.yy > base - hot); L.put(m, HOT[4]); L.put(m & (L.yy > base - hot * .5), HOT[2])
    L.outline(EDGE); c.over(L)


def dust(c, du, f, N, warp, hole, lo, hi, tone=0.0, ramp=DUST):
    """du = (x, y, r, born, life). Solid dust never leaves lo..hi"""
    M.GAS, M.EDGE, M.OY = ramp, EDGE, OY; L = []
    for x, y, r, b, l in du:
        q = (f + 1 - b) / l
        if 0 < q < 1: rr = r * (.62 + .5 * min(1, q * 3)) * (1 - max(0, q - .4) / .6) ** .8; e = 1 - (1 - min(1, q * 2.4)) ** 2; X = min(hi - rr, max(lo + rr, x * (.55 + .45 * e))); L.append((OX + X, OY + 2 - y * (.35 + .65 * e) - q * 4, rr, q * (1 if x > 0 else -1)))
    if L: M.mass(c, L, hole, warp, 0, f / N * .9 - .3 + tone)


def shards(c, sh, f, lo, hi, vio=False):
    for i, (x0, a, v, z, l) in enumerate(sh):
        if f >= l: continue
        t = f + 1; x = min(hi - z, max(lo + z, x0 + math.cos(a) * v * t)); y = min(OY + 1 + i % 5, OY - 2 - math.sin(a) * v * t + .42 * t * t); s = z * (1 if f < l - 3 else .65)
        R.RAMP, R.CUT = ([ROCK[3], ROCK[2], ROCK[1]], (VIO if vio and i % 3 == 0 else (ROCK[0], ROCK[1]))); L = B.Canvas(W, H); R.shard(L, OX + x, y, max(1.3, s), a + f * .7, i); L.outline(EDGE); c.over(L)


def flash(c, x, y, r, f, cols, seed=1):
    """uneven fan of short rays hugging the ground (a four-point star read as a cross-hair)"""
    q = np.random.default_rng(seed)
    for a in np.linspace(8, 172, 9):
        a = math.radians(a + q.uniform(-8, 8)); ln = r * q.uniform(.5, 1.05) * (1.15 - .4 * math.sin(a)); s = (0, .5)[f] * ln
        for i in range(14): d = s + (ln - s) * i / 13; th = r * (.16, .09)[f] * (1 - i / 14); c.disc(x + math.cos(a) * d, y - math.sin(a) * d * .8, max(.6, th), max(.6, th), cols[0 if i < 6 and f == 0 else 1])


def crack(c, pts, g, f, heat):
    n = len(pts) - 1
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        if i >= n * g: break
        c.line(OX + p[0], OY + p[1] + 1, OX + q[0], OY + q[1] + 1, "#4c4649"); c.line(OX + p[0], OY + p[1], OX + q[0], OY + q[1], HOT[(1, 2, 3, 4, 5, 6, 7)[heat]] if heat < 7 else "#0f0d12")


def spikes():
    N = 8; n1, n2 = fields(5); warp = (n1 * .5 + n2 * .5) * 2 - 1; fr = []
    for f in range(N):
        c = B.Canvas(W, H); u = f / N
        for i in range(6):
            q = (i / 6 + u) % 1; x = OX - 13 - 15 * q; z = 2.6 * (1 - q) + .4; c.disc(x, OY + (3, 0, 4, 1, 3, -1)[i], z * 1.3, z * .8, "#37323a" if q < .5 else "#26232b")
        M.GAS, M.EDGE, M.OY = DUST, EDGE, OY; T = 2 * math.pi * u
        for i in range(3):                                                                            # spikes are born at the front, stand, sink at the back: moving with the wave
            q = ((i + 2 * u * 1.5) % 3) / 3; x = 8.5 - 18 * q; h = 23 * math.sin(math.pi * min(1, q * .8 + .2)) ** .7 * (1 if q < .72 else max(0, 1 - (q - .72) / .28)); spike(c, OX + x, OY + 3, h, 3.9, .16 - .1 * q, 3 if q < .25 else 0)
        M.mass(c, [(OX + x + math.sin(T + k) * .7, OY + 2 - y + math.cos(T + k) * .6, r, .2 * math.sin(T + k)) for k, (x, y, r) in enumerate(((-9.5, 2, 3.4), (-4, 1, 3.6), (2, 1.5, 3.2), (7.5, 2, 4)))], n2, warp, 0, .1)
        for i in range(3): q = (i / 3 + u) % 1; X = OX + 5 + 6.5 * q; Y = OY - 1 - 15 * math.sin(math.pi * q); c.disc(X, Y, 1.6 - .6 * q, 1.4 - .5 * q, EDGE); c.disc(X, Y, .9, .8, ROCK[1])
        fr.append(c)
    ext("spikes", fr); save("goliath5_spikes", fr, (OX, OY), True, "shockwave_fx LOOP travelling east; bright part = danger zone +-13 native px")


def slam():
    N = 17; n1, n2 = fields(11); rnd = np.random.default_rng(12); fr = []; LO, HI = -30, 100 - CON; far = lambda x: x * HI / 65 if x > 0 else x      # 판정 끝은 발 앞 100 그대로
    main = [(-4, 0), (7, 2), (14, -1), (24, 2), (32, 0), (43, 3), (51, 0), (63, 2)]; side = [[(14, -1), (20, -5), (27, -5)], [(24, 2), (29, 7), (37, 8)], [(43, 3), (49, 7), (56, 7)], [(-4, 0), (-12, 2), (-22, 1)]]
    sp = [(7, 16, 4, 0, -.04), (17, 25, 5, .8, .08), (24, 14, 3.4, 1.2, .3), (31, 33, 6, 1.5, .12), (43, 27, 5.4, 2.2, .2), (50, 14, 3.4, 2.6, -.1), (56, 18, 4.2, 3, .26)]
    du = [(-9, 4, 6, 0, 9), (4, 0, 4.4, 0, 9), (10, 9, 6.5, .5, 9), (20, -1, 4.8, 1, 10), (26, 12, 7, 1.4, 9), (34, -1, 4.6, 1.8, 10), (40, 10, 6.5, 2.2, 9), (47, 0, 4.6, 2.6, 10), (52, 8, 5.4, 3, 9), (60, 0, 4, 3.2, 9), (-19, 1, 4.4, 1, 8), (-3, -1, 3.6, .5, 8)]
    sh = [(x, math.radians(rnd.uniform(50, 105)), rnd.uniform(4, 6), rnd.uniform(1.8, 3.3), int(rnd.integers(10, 15))) for x in (10, 28, 45, 54)]
    sh += [(x, math.radians(a), v, z, l) for x, a, v, z, l in ((-6, 101, 7.6, 2.6, 15), (2, 84, 9.3, 3.6, 16), (6, 76, 8.2, 2.2, 15), (12, 80, 9, 3, 16), (20, 82, 7.4, 3.4, 14), (-2, 95, 8.7, 2, 16), (30, 86, 6.8, 2.6, 13), (16, 72, 6.4, 2, 12))]      # thrown to the middle of the drill housing (about 50 up)
    main = [(far(x), y) for x, y in main]; side = [[(far(x), y) for x, y in s] for s in side]; sp = [(far(q[0]), *q[1:]) for q in sp]; du = [(far(q[0]), *q[1:]) for q in du]; sh = [(far(q[0]), *q[1:]) for q in sh]
    jet = [(-9, 20, 3.4, -.16), (-3, 37, 5, -.05), (4, 48, 6, .05), (11, 34, 4.8, .14), (18, 22, 3.6, .24), (28, 15, 3, .2)]
    for f in range(N):
        c = B.Canvas(W, H); warp = (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1
        if f < 15: crack(c, main, min(1, .35 + f * .25), f, max(0, f // 1 - 1)); [crack(c, s, min(1, max(0, f - 1) * .4), f, max(0, f)) for s in side]
        shards(c, sh, f, LO, HI)
        dust(c, du[::2], f, N, warp, n2, LO, HI, .45)
        for x, h, w, b, ln in sp:
            q = f - b; k = 0 if q < 0 else (.62, 1.08, 1)[int(q)] if q < 3 else 1 if q < 6.5 else max(0, 1 - (q - 6.5) / 4); spike(c, OX + x, OY + 3, h * k, w, ln, 4 if 0 <= q < 3 else 0)
        dust(c, du[1::2], f, N, warp, n2, LO, HI)
        if f < 4:                                                                                     # contact: molten grit bursts straight up, white -> yellow -> orange, base lets go first
            for j, (x, h, w, ln) in enumerate(jet):
                top = h * (.72, 1, .98, .9)[f]; bot = (0, 0, .34, .66)[f] * top; n = int(top - bot)
                for lay, sc in ((0, 1), (1, .62), (2, .3)):
                    if lay == 2 and f > 1: continue
                    for i in range(n + 1):
                        y = bot + i; u = y / top; r = w * sc * (1 - u) ** .6 * (1, .95, .8, .5)[f] * (1 if f < 2 else min(1, .3 + i / 6)); X = OX + x + ln * y + math.sin(y * .33 + j * 2 + f) * 1.3 * u
                        if r > .45: c.disc(X, OY - y, r, r, (HOT[2], HOT[1], "#ffffff")[lay] if f < 2 else (HOT[3 + (f == 3)], HOT[2])[lay])
        if f < 2: flash(c, OX, OY - 1, 21, f, ("#ffffff", "#fff1a8"))
        if f == N - 1: c.a[:] = 0
        fr.append(c)
    ext("slam", fr); save("goliath5_slam", fr, (OX, OY), False, "slam_fx_layers entry, origin = drill contact, runs forward to +65 = end of the slam box")


def burst(name, lim, N, seed, du, ns, vmax, note, glow, lane=0, vio=False, cr=None, heat=99):
    n1, n2 = fields(seed); rnd = np.random.default_rng(seed); fr = []
    sh = [(rnd.uniform(-.15, .15) * lim, math.radians(a + rnd.uniform(-6, 6)), rnd.uniform(.6, 1) * vmax, rnd.uniform(1.6, 3.2), int(rnd.integers(N * .55, N * .85))) for a in np.linspace(22, 158, ns)]
    for f in range(N):
        c = B.Canvas(W, H); warp = (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1
        for p in cr or ():
            if f < N - 3: crack(c, p, min(1, .5 + f * .3), f, f if heat != 99 else 9)
        shards(c, sh, f, -lim, lim, vio); dust(c, du[1::2], f, N, warp, n2, -lim, lim, .4); dust(c, du[::2], f, N, warp, n2, -lim, lim)
        if f < 3 and lane:                                                                            # flat pressure lines that stop at the damage radius
            for s in (-1, 1):
                for j, y in enumerate((4, 7, 10)): e = lim * (.7, .95, 1)[f] - j * 3; c.line(OX + s * e, OY + y - 1, OX + s * (e - (16, 12, 6)[f]), OY + y - 1, DUST[f])
        if f < 2: flash(c, OX, OY - 1, glow, f, ("#ffffff", "#fff1a8" if not vio else VIO[0]), seed)
        if f == N - 1: c.a[:] = 0
        fr.append(c)
    ext(name, fr); save(name, fr, (OX, OY), False, note)


def overheat():
    N = 20; n1, n2 = fields(21); rnd = np.random.default_rng(22); fr = []; cl = []
    for i in range(46):                                                                               # wide foot, two uneven shoulders, open top
        h = rnd.uniform(0, 1) ** .8; side = -1 if i % 2 else 1; top = 104 if side > 0 else 84; w = (52 - 8 * h) * S; cl.append((side * rnd.uniform(.55, 1) * w, 3 + top * S * h, (rnd.uniform(6.5, 11.5) * (1.12 - .35 * h) + (3 if i % 9 == 0 else 0)) * S, h * 4.5 + rnd.uniform(0, 1.2), rnd.uniform(9.5, 14), rnd.uniform(-.8, .8)))
    em = [(rnd.uniform(-30, 30) * S, rnd.uniform(2.6, 5.4) * S, rnd.uniform(0, 7), int(rnd.integers(6, 11)), rnd.uniform(0, 6)) for _ in range(26)]
    cr = [[(0, 0), (10, 2), (18, -1), (29, 2)], [(0, 0), (-9, 1), (-19, -2), (-31, 1)], [(4, 1), (11, 6), (22, 8)], [(-4, 1), (-10, 6), (-21, 7)]]; cr = [[(x * S, y) for x, y in p] for p in cr]
    for f in range(N):
        c = B.Canvas(W, H); warp = (np.roll(n1, -f * 2, 0) * .5 + n2 * .5) * 2 - 1
        if f < 16: [crack(c, p, min(1, .4 + f * .3), f, max(0, (f - 2) // 2)) for p in cr]
        M.GAS, M.EDGE, M.OY = STEAM, "#3d3846", OY + 40; L = []
        for x, y, r, b, l, tn in cl:                                                                  # one boiling bank: every lump has its own size, birth and end
            q = (f + 1 - b) / l
            if 0 < q < 1: e = 1 - (1 - min(1, q * 2.2)) ** 2; L.append((OX + x * (.55 + .45 * e) + math.sin(f * .4 + y) * .8, OY + 2 - y * (.3 + .7 * e) - 9 * q, r * (.5 + .6 * e) * (1 - max(0, q - .5) / .5) ** .7, tn + q * .6))
        if L: M.mass(c, L, n2, warp, max(0, f / N - .55) * 1.1, f / N * .8 - .25)
        if f < 7:                                                                                     # tongues of heat at the foot of each jet
            for j, x in enumerate((-24, 25, -11, 12, -34, 35)):
                h = (10, 22, 26, 22, 16, 10, 5)[f] * (1 if j < 4 else .6) * S
                for i in range(int(h)): u = i / h; r = 3.2 * (1 - u) ** .8; X = OX + x * S + math.sin(i * .5 + f * 1.3 + j) * 1.6 * u; c.disc(X, OY + 1 - i, r, r * .8, HOT[4]); c.disc(X, OY + 1 - i, r * .55, r * .5, HOT[1 if u < .4 else 2]) if r > 1.2 else None
        for x, v, b, l, w in em:
            q = f - b
            if 0 <= q < l: X = OX + x + math.sin(q * .7 + w) * 2.5; Y = OY - 4 - v * q; c.line(X, Y + 2 * (q < l * .6), X, Y, HOT[1 if q < l * .3 else 3 if q < l * .7 else 5])
        if f == N - 1: c.a[:] = 0
        fr.append(c)
    ext("overheat", fr); save("goliath5_overheat", fr, (OX, OY), False, "phase2_fx at the feet, behind the body: steam jets and heat, no ring")


def roar():
    """orc5_roar_wave (rings centred over the feet, face stays clear, stun radius 140 native) in the mana stone's violet"""
    import glob, shutil
    m = {(90, 14, 20): "#2e1f4a", (224, 74, 58): "#b07cff", (168, 34, 28): "#6f48b8", (255, 154, 122): "#eadcff"}; src = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(B.__file__))), "orc5_roar_wave"); d = os.path.join(OUT, "goliath5_roar_wave"); os.makedirs(d, exist_ok=True)
    for p in sorted(glob.glob(src + "/f*.png")):
        a = np.array(Image.open(p).convert("RGBA")); b = a.copy()
        for k, v in m.items(): b[(a[..., :3] == k).all(-1) & (a[..., 3] > 0), :3] = B.rgb(v)
        Image.fromarray(b).save(os.path.join(d, os.path.basename(p)))
    t = json.load(open(src + "/timing.json", encoding="utf-8")); t["animation"] = "goliath5_roar_wave"; t["recipe"] = "tools/goliath_v5_fx.py"; json.dump(t, open(d + "/timing.json", "w"), indent=1)
    q = os.path.join(OUT, "vfx_anchors.json"); an = json.load(open(q, encoding="utf-8")) if os.path.exists(q) else {}; an["goliath5_roar_wave"] = [*t["frame_size"], *t["origin_in_frame"]]; json.dump(an, open(q, "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); spikes(); slam()
    burst("goliath5_drill_dust", 26, 13, 31, [(-15, 3, 6, 0, 9), (-7, 8, 7, 0, 10), (5, 5, 7, 0, 9), (14, 8, 6.5, .5, 10), (1, 14, 5.5, 1, 9), (20, 2, 4.4, 1, 8)], 7, 4.6, "slam_fx at the drill (quake drill-in)", 11, heat=0, cr=[[(0, 0), (9, 2), (17, 0)], [(0, 0), (-8, 2), (-19, 1)]])
    burst("goliath5_dive_land", 50, 18, 41, [(-43, 5, 8.5, .5, 13), (-32, 9, 11, 0, 14), (43, 5, 8.5, .5, 13), (31, 8, 11.5, 0, 14), (-20, 5, 9, 0, 10), (-37, 19, 7, 1.4, 13), (19, 6, 9, 0, 10), (36, 20, 7.5, 1.4, 13), (-24, 22, 6, 1.6, 12), (24, 24, 5.4, 1.8, 12), (-7, 3, 6, 0, 7), (8, 3, 6, 0, 7)], 12, 5.6, "dive_fx at the feet: dust and pressure lines stop at the damage radius 50 native px", 20, lane=1, cr=[[(0, 0), (12, 3), (22, 0), (36, 4)], [(0, 0), (-13, 2), (-24, 5), (-38, 3)], [(4, -1), (15, -6), (28, -5)], [(-4, -1), (-16, -5), (-27, -7)]])
    burst("goliath5_rock_land", 18, 13, 51, [(-10, 3, 6.2, 0, 10), (-3, 9, 6.5, 0, 10), (9, 4, 6.4, 0, 10), (4, 13, 5, .6, 10), (-13, 9, 4, 1, 9), (13, 10, 3.8, 1, 9)], 8, 4.4, "quake_rock_fx: radius 18 native px", 14, lane=1, vio=True)
    overheat(); roar()
