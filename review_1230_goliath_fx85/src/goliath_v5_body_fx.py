"""12/26 골리앗 새 몸(goliath_v5, 192x208, 발 (96,196)) 맞춤. goliath_v5_fx.py 출력(통과한 7종)이 먼저 있어야 함.
새로: goliath5_thrust_se   찌르기 궤적 10장, 몸과 같은 시간(타격 f05 683ms): 드릴을 감는 바람 + 불티
      goliath5_drill_wind  charge_windup_fx, 몸 뒤, 300ms(+빈 장): 드릴이 돌기 시작(바람은 몸에 가려 끝의 불티와 발밑 먼지로 보임)
      goliath5_drill_spin  charge_aura_fx, 몸 뒤, 6장 x 80ms = 달리기 한 바퀴
      goliath5_drill_spin_end  멈출 때 1회, 몸 뒤, 200ms(+빈 장)
고침: goliath5_slam·_drill_dust  접점(발 앞 35, 아래 2)에서 드릴·얼굴을 덮는 픽셀을 비움(바닥 10px은 남겨 드릴이 박혀 보이게)
      goliath5_roar_wave   고리 중심을 새 입 높이(발 위 94)로
      goliath5_dive_land   첫 두 장은 드릴 끝(앞 37)에서 터지고 좌우로 번짐
      goliath5_quake_blast 옛 불 폭발 대신 돌·먼지
dive_land와 quake_blast는 좌우가 달라 몸을 따라 뒤집어야 함(개발 연결 필요: boss_dive.gd _impact, boss_quake.gd _blast).
usage: python goliath_v5_body_fx.py <통과본 폴더> <출력 폴더>"""
import os, sys, json, glob, math, shutil
import numpy as np
from PIL import Image
SRC, DST = sys.argv[1], sys.argv[2]; sys.argv = sys.argv[:1] + [DST]
import goliath_v5_fx as G, boss_extra_fx as B, bomb_v5_fx as K, orc_v5_fx as ORC
K.OUT = G.OUT = DST; O = ORC.O; W, H, OX, OY = 192, 208, 96, 196
S = G.S; at_ = lambda x, y: (96 + (x - 96) * S, 196 + (y - 196) * S)      # 옛 몸 자리 -> 줄인 몸 자리(발 기준)
FIN = os.environ.get("GOL_FIN") or os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "enemy_v2", "_wip", "goliath_v5", "fin"))
WH, PA, ST = "#f4f8fc", "#b9c6d8", "#73829b"; HOT = ("#fff6c8", "#ffc04a", "#ec7a22")
RUN = [((92, 149), (151, 155)), ((91, 148), (150, 153)), ((90, 145), (149, 151)), ((90, 149), (149, 155)), ((91, 148), (150, 153)), ((92, 145), (150, 151))]
READY = [((73, 148), (131, 161)), ((75, 151), (134, 157))]; RUN, READY = ([tuple(at_(*q) for q in p) for p in L] for L in (RUN, READY))
body = lambda a, f: np.array(Image.open(f"{FIN}/{a}/f{f:02d}.png").convert("RGBA"))[..., 3] > 0


def axis(p):
    (bx, by), (tx, ty) = p; L = math.hypot(tx - bx, ty - by); d = ((tx - bx) / L, (ty - by) / L); return lambda s, n: (bx + d[0] * s * L - d[1] * n, by + d[1] * s * L + d[0] * n)


def wind(c, p, ph, gap, w=1.7, n=2, cols=(WH, PA, ST), lo=.3):
    """드릴을 감는 바람: 위아래로 번갈아 나오는 기운 초승달, ph가 늘면 끝 쪽으로 감겨 나감"""
    q = axis(p)
    for side in (-1, 1):
        for k in range(n):
            u = (k + (0 if side < 0 else .5) + ph) % n / n; s = lo + (1 - lo) * u; r = (15.5 * (1 - u) + gap) * S; e = w * min(1, .35 + 2.6 * u, 2.6 * (1 - u) + .35)
            for i in range(27):
                t = i / 13 - 1; x, y = q(s + t * .125, side * (r + 1.5 - 5 * S * (t * .75 + .1) ** 2 - 1.6 * S * t)); z = e * (1 - t * t) ** .6 * (.75 + .25 * t)      # 뒤가 길고 가는 초승달
                if z > .35: c.disc(x, y, max(.55, z), max(.55, z), cols[0] if t > -.05 else cols[1] if t > -.55 else cols[2])


def spark(c, x, y, a, l, i): c.line(x, y, x + math.cos(a) * l, y + math.sin(a) * l, HOT[i % 3])


def meta(n, note, **k):
    p = f"{DST}/{n}/timing.json"; t = json.load(open(p)); t["recipe"] = "tools/goliath_v5_body_fx.py"; t["note"] = note + (f" | body scale {S}: body-relative numbers in this note are x{S}" if S != 1 and "body scale" not in note else ""); t.update(k); json.dump(t, open(p, "w"), indent=1)


def thrust():
    ms = json.load(open(os.environ.get("GOL_MS", FIN) + "/attack/ms.json")); n = "goliath5_thrust_se"; os.makedirs(f"{DST}/{n}", exist_ok=True); px = []
    P = {4: ((89, 138), (148, 139)), 5: ((114, 138), (173, 139)), 6: ((114, 139), (173, 140))}; P = {k: tuple(at_(*q) for q in v) for k, v in P.items()}
    for f in range(10):
        c = B.Canvas(W, H)
        if f == 4:
            wind(c, P[4], .2, 4.5, 1.5)
            for y, x0, x1 in ((118, 22, 44), (131, 8, 34), (146, 14, 46), (158, 30, 50)): (x0, y), (x1, _) = at_(x0, y), at_(x1, y); x0, x1, y = round(x0), round(x1), round(y); c.line(x0, y, x1, y, ST); c.line((x0 + x1) // 2, y, x1, y, PA)
        if f == 5:
            wind(c, P[5], .72, 5.5, 2)
            for i, (a, l) in enumerate(((-62, 9), (-38, 6), (44, 7), (66, 10), (-84, 7), (88, 6))): a = math.radians(a); X, Y = at_(169, 139); spark(c, X + math.cos(a) * 3, Y + math.sin(a) * 6 * S, a, l * S, i)
        if f == 6:
            wind(c, P[6], .95, 9, .8, cols=(PA, ST, ST))
            for i, (x, y) in enumerate(((163, 122), (172, 127), (175, 151), (166, 158), (158, 163))): x, y = map(round, at_(x, y)); c.line(x, y, x + 1, y + 1, HOT[1 + i % 2])
        a = c.a; a[body("attack", f)] = 0; Image.fromarray(a, "RGBA").save(f"{DST}/{n}/f{f:02d}.png"); px.append(int((a[..., 3] > 0).sum())); xs = np.nonzero(a[..., 3].any(0))[0]; len(xs) and print(n, f, "x", xs.min() - OX, xs.max() - OX)
    json.dump({"animation": n, "fps": 60, "speed_fps": 60.0, "loop": False, "durations": [x * .06 for x in ms], "duration_ms": sum(ms), "frame_size": [W, H], "origin": "feet", "origin_in_frame": [OX, OY], "biggest_frame": 5, "opaque_px": px, "scale": 3, "facing": "east; flip_h with the body", "layer": "front",
               "recipe": "tools/goliath_v5_body_fx.py", "note": "SYNCED to goliath_v5/attack: same frame count and times, hit f05"}, open(f"{DST}/{n}/timing.json", "w"), indent=1)


def bow(c, p, k, w=1.5):
    """드릴 앞에 눌린 공기"""
    q = axis(p)
    for side in (-1, 1):
        for i in range(19):
            n = (3 + (13 + 3 * k) * i / 18) * S; x, y = q(1, side * n); z = w * (1 - i / 20); c.disc(x + 6 * S + (k == 1) - .055 / S * n * n, y, max(.55, z), max(.55, z), WH if i < 9 else PA)


def spin():
    fr = []
    for f in range(6):
        c = B.Canvas(W, H); wind(c, RUN[f], 1 - 0 + f * .5, 5.5, 1.9); bow(c, RUN[f], f % 3)
        for i, (y, v) in enumerate(((112, 0), (127, 3), (166, 1.5), (178, 4.5))):                         # 몸 뒤로 흐르는 바람 줄
            u = ((f + v) % 6) / 6; x, y = at_(62 - 44 * u, y); y = y if S == 1 else round(y); l = 17 * S * math.sin(math.pi * min(1, u + .12)); l > 3 and (c.line(x - l, y, x, y, ST), c.line(x - l * .45, y, x, y, PA))
        for i in range(5):                                                                                  # 끝에서 뒤로 튀는 불티
            u = ((f + i * 1.2) % 6) / 6; s = -1 if i % 2 else 1; x = RUN[f][1][0] - 2 - 50 * S * u; y = RUN[f][1][1] + s * (5 + 22 * u ** .7) * S; u < .8 and c.line(x, y, x + 2.5 * (1 - u), y - s * (1 - u), HOT[0 if u < .25 else 1 if u < .55 else 2])
        fr.append(c)
    K.save("goliath5_drill_spin", fr, (OX, OY), True, "", fps=12.5, layer="behind"); meta("goliath5_drill_spin", "charge_aura_fx BEHIND the body, 6 x 80 ms = one run cycle, start with charge f00")


def windup():
    fr = []; ph = 0
    for f in range(6):
        c = B.Canvas(W, H); p = READY[0 if f < 3 else 1]; ph += (.12, .18, .26, .34, .42, .5)[f]; wind(c, p, ph, (3, 3.8, 4.6, 5.2, 5.5, 5.5)[f], (.9, 1.1, 1.4, 1.6, 1.8, 1.9)[f], cols=(PA, ST, ST) if f < 2 else (WH, PA, ST))
        for x, d in ((at_(58, 0)[0], -1), (at_(140, 0)[0], 1)):                                                                   # 몸이 바람을 가리므로 버틴 발 양옆 먼지로 떨림을 보임
            for k in range(3): u = (f - k * .8) / 5; r = (4.6, 3.6, 2.6)[k] * S * math.sin(math.pi * min(1, u + .25)); u >= 0 and r > .8 and B.puff(c, x + d * (3 + k * 5 + 7 * u) * S, OY - 1 - r * .7 - 2 * u, r, ("#bfb5ab", "#988e87", "#706866", "#4c4649"))
        for i in range(2 + 2 * f):                                                                          # 드릴 끝에서 앞으로 쏟아지는 불티
            u = ((i * .37 + f * .29) % 1); a = math.radians((-58, -20, 12, -40, 30, -5)[i % 6]); l = (6 + 3.2 * f) * S * (.35 + .65 * u); x = p[1][0] + 4 + math.cos(a) * l; y = p[1][1] + math.sin(a) * l + 7 * u * u; c.line(x, y, x + math.cos(a) * 2.5 * (1 - u), y + math.sin(a) * 2.5 * (1 - u) + u, HOT[0 if u < .3 else 1 if u < .65 else 2])
        fr.append(c)
    K.save("goliath5_drill_wind", fr, (OX, OY), False, "", fps=20, layer="behind"); meta("goliath5_drill_wind", "charge_windup_fx BEHIND the body, 300 ms + one empty frame = charge_ready, runs into goliath5_drill_spin")


def spin_end():
    fr = []; ph = 3.2
    for f in range(4): c = B.Canvas(W, H); ph += (.3, .2, .12, .08)[f]; wind(c, RUN[5], ph, 7 + 2.4 * f, (1.6, 1.2, .85, .6)[f], cols=((WH, PA, ST), (PA, PA, ST), (PA, ST, ST), (ST, ST, ST))[f]); fr.append(c)
    K.save("goliath5_drill_spin_end", fr, (OX, OY), False, "", fps=20, layer="behind"); meta("goliath5_drill_spin_end", "once when the charge stops, 200 ms + one empty frame, BEHIND the body at the stop position, replaces deleting charge_aura_fx")


def clear(n, seq, at=(G.CON, 2)):
    """접점 이펙트에서 드릴·얼굴 자리 비우기. seq(ms) -> (동작, 장, 드릴 통, 드릴 끝, 얼굴)"""
    t = json.load(open(f"{DST}/{n}/timing.json")); ox, oy = t["origin_in_frame"]; st = 0; yy, xx = np.mgrid[:H, :W]; cut = 0
    for f, p in enumerate(sorted(glob.glob(f"{DST}/{n}/f*.png"))):
        a, i, b, e, h = seq(st); b, e, h = at_(*b), at_(*e), at_(*h); st += t["durations"][f] * 1000 / t["speed_fps"]; im = np.array(Image.open(p).convert("RGBA")); L = math.dist(b, e); d = ((e[0] - b[0]) / L, (e[1] - b[1]) / L); s = (xx - b[0]) * d[0] + (yy - b[1]) * d[1]; k = np.abs(-(xx - b[0]) * d[1] + (yy - b[1]) * d[0])
        m = body(a, i) & (((k < 20 * S) & (s > -26 * S)) | (np.hypot(xx - h[0], yy - h[1]) < 18 * S)) & (yy < OY - 10); x0, y0 = OX + at[0] - ox, OY + at[1] - oy; big = np.zeros((H + 200, W + 200), bool); big[100:100 + H, 100:100 + W] = m; q = big[100 + y0:100 + y0 + im.shape[0], 100 + x0:100 + x0 + im.shape[1]]; cut += int((q & (im[..., 3] > 0)).sum()); im[q] = 0; Image.fromarray(im).save(p)
    meta(n, t["note"] + "; pixels over the new body's drill and face are empty"); print(n, "비운 픽셀", cut)


TIP = round(37 * S)                                                                                                # 드릴이 박히는 자리(발 앞)


def dive():
    """첫 두 장은 드릴 끝에서만 터지고, 셋째 장부터 좌우로 번져 판정 끝 +-50까지"""
    N = 18; n1, n2 = G.fields(41); rnd = np.random.default_rng(41); fr = []; LIM = 50; lo, hi = -LIM - TIP, LIM - TIP
    def lump(x, y, r, l): d = abs(x - TIP); return (x - TIP, y, r, 0 if d < 14 else 2 + (d - 14) / 73 * 2.4, l)
    du = [lump(*q) for q in ((43, 4, 6.5, 13), (31, 3, 6.5, 11), (38, 7, 5.5, 9), (24, 6, 6.5, 12), (15, 4, 7, 12), (4, 6, 6.5, 11), (-7, 4, 6.5, 11), (-17, 7, 7, 12), (-28, 4, 7.5, 12), (-36, 7, 7, 12), (-42, 4, 7.5, 12))]
    sh = [(rnd.uniform(-5, 3), math.radians(a), rnd.uniform(3.4, 5.8), rnd.uniform(1.6, 3.2), int(rnd.integers(9, 15))) for a in (62, 78, 96, 108, 120, 132, 144, 153, 160)]
    cr = [[(0, 0), (-12, 3), (-24, 0), (-38, 4), (-54, 1), (-72, 3)], [(-12, 3), (-22, 7), (-36, 8)], [(-24, 0), (-36, -5), (-52, -5)], [(0, 0), (6, 2), (12, 0)]]
    for f in range(N):
        c = B.Canvas(G.W, G.H); warp = (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1; ox, G.OX = G.OX, G.OX + TIP
        if f < N - 3: [G.crack(c, p, min(1, .18 + f * .2), f, f) for p in cr]
        G.shards(c, sh, f, lo, hi); G.dust(c, du[1::2], f, N, warp, n2, lo, hi, .4); G.dust(c, du[::2], f, N, warp, n2, lo, hi)
        if f < 2: G.flash(c, G.OX, G.OY - 1, 14, f, ("#ffffff", "#fff1a8"), 41)
        G.OX = ox
        if 2 <= f < 6:
            for k in (-1, 1):
                for j, y in enumerate((4, 7, 10)): e = LIM * (.8, .95, 1, 1)[f - 2] - j * 3; c.line(G.OX + k * e, G.OY + y - 1, G.OX + k * (e - (18, 14, 9, 5)[f - 2]), G.OY + y - 1, G.DUST[f - 2])
        if f == N - 1: c.a[:] = 0
        fr.append(c)
    G.ext("dive_land", fr); G.save("goliath5_dive_land", fr, (G.OX, G.OY), False, ""); meta("goliath5_dive_land", "dive_fx at the feet, MUST be flipped with the body (starts at the drill 37 ahead for 80 ms, then spreads to the damage radius 50 native px on both sides)")


def blast():
    """지반 붕괴 마지막: 드릴 끝에서 돌·먼지가 솟고 바닥이 갈라짐. 판정은 첫 순간 타원 57 x 20(170 화면 px, 깊이 x.35) -> 첫 장부터 테두리를 보임"""
    N = 19; RX, RY = 56.5, 19.5; n1, n2 = G.fields(61); rnd = np.random.default_rng(61); fr = []; lo, hi = -RX - TIP, RX - TIP; back, front, col = [], [], []
    for i, a in enumerate((8, 24, 52, 97, 128, 141, 168, 187, 206, 243, 262, 291, 322, 340)):           # 테두리 쪽으로 굴러 나가는 먼지: 크기와 간격을 고르지 않게
        a = math.radians(a); r = (6.5, 4, 5, 6, 8, 4.5, 7.5, 5, 8.5, 5, 7, 4.5, 8, 5)[i]; x = (RX - r) * math.cos(a); y = -(RY - r * .5) * math.sin(a); d = math.hypot(x - TIP, y * 2); (front if y < 0 else back).append((x - TIP, y + 1.5, r, 1 + d / 95 * 2.6, (9, 11, 8, 10, 12)[i % 5]))
    for x, y, r, b, l in ((-20, 6, 8, 0, 10), (12, 4, 6, 0, 8), (-25, 17, 8, .3, 11), (-29, 29, 7, .9, 11), (-23, 40, 5.4, 1.6, 10), (-35, 11, 7, .8, 10), (-31, 45, 3.8, 2.2, 8)): col.append((x, y, r, b, l))
    sp = [(-1, -7, 22, 5, .3, -.28), (-12, 5, 31, 6, .6, -.2), (-22, -5, 20, 4.4, 1, -.3), (-31, 7, 25, 5.4, 1.4, -.22), (-44, 0, 17, 4.6, 2, -.3), (-9, 14, 14, 4, 1, -.1), (18, 12, 17, 4.6, .5, .1), (47, 8, 18, 4.4, .4, .2), (33, 16, 11, 3.6, .8, .15), (50, -4, 13, 3.6, .8, .1)]      # 발 기준 x, 바닥 아래로, 높이, 폭, 나오는 때, 기울기
    sh = [(rnd.uniform(-22, -8) if k % 3 else rnd.uniform(4, 10), math.radians(a if k % 3 else 90 + k), rnd.uniform(6, 10), rnd.uniform(1.8, 4.2), int(rnd.integers(12, 17))) for k, a in enumerate(np.linspace(68, 128, 18))]
    cr = [[(0, 0), (-11, 4), (-24, 1), (-38, 6), (-55, 2), (-74, 5), (-91, 1)], [(0, 0), (8, -3), (18, -1)], [(0, 0), (7, 5), (12, 9)], [(-11, 4), (-20, 11), (-36, 15)], [(-24, 1), (-33, -6), (-50, -11)], [(-38, 6), (-52, 12), (-66, 13)], [(-55, 2), (-68, -6), (-80, -8)], [(0, 0), (-7, -8), (-17, -14)]]
    cr = [[(x * (54 + TIP) / 91 if x < 0 else x, y) for x, y in p] for p in cr]      # 금은 드릴에서 시작해 판정 안에서 끝남
    for f in range(N):
        c = B.Canvas(G.W, G.H); warp = (np.roll(n1, -f, 0) * .5 + n2 * .5) * 2 - 1
        if f < 9:                                                                                       # 판정 범위 테두리: 갈수록 성기게
            for i in range(300):
                a = 2 * math.pi * i / 300
                if f > 1 and (i * 7 // 25 + f) % (9 - f if f < 7 else 2) == 0: continue
                X, Y = G.OX + RX * math.cos(a), G.OY + RY * math.sin(a); c.disc(X, Y, *(((1.1, 1.0) if f < 3 else (.7, .7)) + ((G.DUST[0], G.DUST[0], G.DUST[1], G.DUST[2], G.DUST[2], G.DUST[3], G.DUST[3], G.DUST[4], G.DUST[4])[f],)))
        ox, G.OX = G.OX, G.OX + TIP
        if f < N - 3: [G.crack(c, p, min(1, .45 + f * .28), f, min(7, 3 + f // 3)) for p in cr]
        G.dust(c, back, f, N, warp, n2, lo, hi, .35); 
        for x, y, h, w, b, ln in sorted(sp, key=lambda q: q[1]):
            q = f - b; k = 0 if q < 0 else (.6, 1.1, 1)[int(q)] if q < 3 else 1 if q < 7 else max(0, 1 - (q - 7) / 4); G.spike(c, G.OX - TIP + x, G.OY + y, h * k, w, ln)
        G.shards(c, sh[::2], f, lo, hi); G.dust(c, col, f, N, warp, n2, lo, hi); G.shards(c, sh[1::2], f, lo, hi); G.dust(c, front, f, N, warp, n2, lo, hi, .1)
        if f < 2: G.flash(c, G.OX, G.OY - 1, 15, f, ("#ffffff", "#ffe0a0"), 61)
        G.OX = ox
        if f == N - 1: c.a[:] = 0
        fr.append(c)
    G.ext("quake_blast", fr); G.save("goliath5_quake_blast", fr, (G.OX, G.OY), False, ""); meta("goliath5_quake_blast", "quake_blast_fx at the feet, MUST be flipped with the body (bursts at the drill 37 ahead). Outline = damage ellipse 57 x 20 native, shown from the first frame because the damage is instant")


def slam_seq(ms):
    return ("slam", 5, (125, 140), (133, 199), (143, 125)) if ms < 90 else ("slam", 6, (125, 143), (132, 202), (143, 128)) if ms < 270 else ("slam", 7, (119, 138), (135, 195), (140, 122)) if ms < 390 else ("slam", 8, (96, 140), (134, 185), (128, 112)) if ms < 500 else ("slam", 9, (79, 141), (128, 174), (112, 108))


def roar():
    n = "goliath5_roar_wave"; w, h, o = 292, 226, (146, 180); head = (146, 180 - round(94 * S)); V = ("#b07cff", "#6f48b8", "#eadcff"); R = O.ROAR; fr = []; key = {(90, 14, 20): "#2e1f4a", (224, 74, 58): V[0], (168, 34, 28): V[1], (255, 154, 122): V[2]}
    for k in range(13):
        im = np.zeros((h, w, 4), np.uint8)
        if k < 12:
            for j, lag in enumerate((0, 2.2, 4.4)):
                r = 24 + 8 * (k - lag)
                if 23 <= r <= 66: O.ring(im, head[0], head[1], r, 1.0, [R[0], R[2]] if r < 50 else [R[0], R[1]], thick=3 if r < 40 else 2, gaps=5, ph=j * 1.3 + k * .4, front_hi=r < 44)
            if k >= 1: O.ring(im, *o, 18 + 122 * min(1, k / 10), .3, [R[0], R[2]] if k < 8 else [R[0], R[1]], thick=2, gaps=7 if k >= 8 else 0, ph=k)
        b = im.copy()
        for q, v in key.items(): b[(im[..., :3] == q).all(-1) & (im[..., 3] > 0), :3] = B.rgb(v)
        Image.fromarray(b).save(f"{DST}/{n}/f{k:02d}.png")
    meta(n, "roar_fx once at the FEET at the shout (roar f04 = 560 ms). Rings centred 94 up (new mouth), floor ring to the stun radius 140 native. Symmetric, not flipped", frame_size=[w, h], origin_in_frame=list(o), frame_centre_from_origin_east=[0.0, h / 2 - o[1]])
    p = f"{DST}/vfx_anchors.json"; an = json.load(open(p)) if os.path.exists(p) else {}; an[n] = [w, h, *o]; json.dump(an, open(p, "w"), indent=1)


if __name__ == "__main__":
    os.makedirs(DST, exist_ok=True)
    for d in glob.glob(SRC + "/goliath5_*"): shutil.copytree(d, f"{DST}/{os.path.basename(d)}", dirs_exist_ok=True)
    os.path.exists(SRC + "/vfx_anchors.json") and shutil.copy(SRC + "/vfx_anchors.json", DST)
    thrust(); windup(); spin(); spin_end(); dive(); blast(); clear("goliath5_dive_land", lambda ms: slam_seq(min(ms, 200)), (0, 0)); clear("goliath5_quake_blast", lambda ms: slam_seq(ms + 270), (0, 0)); clear("goliath5_slam", slam_seq); clear("goliath5_drill_dust", lambda ms: slam_seq(min(ms, 200))); roar()
