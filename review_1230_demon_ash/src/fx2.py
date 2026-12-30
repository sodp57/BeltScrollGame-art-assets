"""적 보완 이펙트 시안(생성 0, 코드로 그림). usage: python fx2.py  → ../fx/<이름>/fNN.png + timing.json
demon_awake_axe_se  심연 2페이즈 공격: 지금 궤적 + 도끼가 닿는 순간의 용암 튐(제 시계)
demon_axe_impact    심연 2페이즈 내려치기의 바닥 충격(slam_fx)
demon_charge_fire   심연 2페이즈 돌진(charge_aura_fx, 몸 뒤 반복)   fire_track  지나간 바닥 불길(charge_dust_fx)
commander_sweep_se  지휘관 휩쓸기(alt_attack_trail_animation, 제 시계)
amalgam_spit_se     아말감 침 뱉기(ranged_body_fx, 몸 앞, 제 시계)
hound_charge_fire   헬 하운드 돌진(charge_aura_fx, 몸 뒤 반복)"""
import os, json, math, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'; V = 'C:/GameDev/BeltScrollGame/art_preview/vfx/'
h = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
FIRE = [h(c) for c in ('#2a0d18', '#7a1a10', '#c83a10', '#f07a1c', '#ffb840', '#fff0b4')]      # 테두리, 식은 것 → 가장 뜨거운 것
SOUL = [h(c) for c in ('#1a4252', '#2a7480', '#3aa0a8', '#7fe8e0', '#e8fffa')]
SLUDGE = [h(c) for c in ('#1a1e18', '#344a30', '#54703e', '#8ca058', '#c8d08a')]
class Cv:
    def __init__(s, w, hh): s.w, s.h = w, hh; s.g = np.zeros((hh, w), int); s.Y, s.X = np.mgrid[0:hh, 0:w]
    def disc(s, x, y, r, c, ry=None): m = ((s.X - x) / r) ** 2 + ((s.Y - y) / (ry or r)) ** 2 < 1; s.g[m] = np.maximum(s.g[m], c)
    def img(s, pal, rim=True):
        a = np.zeros((s.h, s.w, 4), np.uint8)
        for c in range(1, len(pal)): a[s.g == c] = (*pal[c], 255)
        if rim:
            on = s.g > 0; z = np.pad(on, 1); nb = z[:-2, 1:-1] | z[2:, 1:-1] | z[1:-1, :-2] | z[1:-1, 2:]; a[nb & ~on] = (*pal[0], 255)
        return a
def over(a, b): m = b[..., 3] > 0; a = a.copy(); a[m] = b[m]; return a
def save(name, F, ms, org, loop=False, note=''):
    d = f'{HERE}/fx/{name}'; os.makedirs(d, exist_ok=True)
    for f in os.listdir(d): os.remove(f'{d}/{f}')
    for i, a in enumerate(F): Image.fromarray(a).save(f'{d}/f{i:02d}.png')
    c = np.rint(np.cumsum([0] + list(ms)) * .06).astype(int); t = [int(x) for x in np.diff(c)]; hh, w = F[0].shape[:2]
    json.dump({'animation': name, 'fps': 60, 'speed_fps': 60.0, 'loop': loop, 'durations': t, 'duration_ms': round(sum(t) / .06, 1), 'frame_size': [w, hh], 'origin': 'feet', 'origin_in_frame': list(org), 'recipe': 'fx2.py', 'note': note}, open(f'{d}/timing.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(name, len(F), (w, hh), org, sum(t))

# ---------- 도끼가 바닥에 닿는 순간: 번쩍 → 용암 덩어리가 솟아 갈라져 떨어짐 → 바닥 금이 식음
def impact(i, w, hh, cx, fy, k, seed=3):
    c = Cv(w, hh); R = np.random.default_rng(seed); t = i + .6
    gl = [5, 5, 4, 4, 3, 3, 2, 2, 1, 1, 0, 0][i]                                             # 바닥 금: 가운데서 납작하게 뻗고 끝부터 식음
    if gl:
        for a, L in ((4, 34), (176, 31), (24, 22), (155, 24), (-16, 20), (198, 18), (62, 9), (118, 10)):
            L = L * k * min(1, (i + 1.2) / 2.6) * (1 if i < 6 else 1 - (i - 5) * .14); px, py = math.cos(math.radians(a)), math.sin(math.radians(a)) * .32
            for s in np.arange(0, L, .5):
                j = 1.1 * math.sin(s * .9 + a); th = 1.5 * (1 - s / L) + .5; c.disc(cx + px * s, fy + py * s + j * .5, th, max(1, gl - int(2 * s / L)), max(.6, th * .6))
    if i < 2:                                                                                 # 번쩍: 납작하고 울퉁불퉁한 덩어리
        for n in range(7): q = (n - 3) / 3; c.disc(cx + q * (13, 17)[i] * k, fy - 2 - (5, 3)[i] * k * (1 - q * q) * (.6 + .5 * (n % 2)), (5.5 - 2.6 * abs(q)) * k, 5, (4.6 - 2 * abs(q)) * k)
    for n in range(17):                                                                       # 덩어리: 옆으로 벌어지는 부채꼴, 큰 것은 낮게
        side = -1 if n % 2 else 1; big = n < 7; ang = math.radians(R.uniform(38, 78) if big else R.uniform(22, 72)); sp = R.uniform(8.5, 12.5) * k if big else R.uniform(10, 15.5) * k; r0 = (R.uniform(3.6, 5.2) if big else R.uniform(1.3, 2.1)) * (k ** .5); g = 3.6
        tt = t - R.uniform(0, .5)
        if tt <= 0: continue
        x = cx + side * (3 + math.cos(ang) * sp * tt * .82); y = fy - math.sin(ang) * sp * tt + g * tt * tt / 2
        if y > fy + 1: continue
        r = r0 * max(.45, 1 - tt * .07); vy = -math.sin(ang) * sp + g * tt; vx = side * math.cos(ang) * sp * .82; q = math.hypot(vx, vy)
        hot = 5 if tt < 1.4 else 4 if tt < 3 else 3 if tt < 5 else 2
        for s in np.linspace(1, 0, 6): c.disc(x - vx / q * r * 1.7 * s, y - vy / q * r * 1.7 * s, r * (1 - .6 * s), max(1, hot - 2 - (s > .6)))
        c.disc(x, y, r * .68, hot - 1)
        if r > 1.7: c.disc(x - .4, y - .5, r * .36, hot)
    if 1 <= i <= 7:                                                                           # 가운데: 울퉁불퉁하게 부푼 용암 언덕이 갈라지며 주저앉음
        H = [0, 13, 15, 13, 10, 7, 5, 3][i] * k; B = [0, 13, 17, 19, 19, 17, 14, 10][i] * k; hot = [0, 5, 5, 4, 4, 3, 3, 2][i]
        for n in range(9):
            q = (n - 4) / 4; bx = cx + q * B + 1.5 * math.sin(n * 2.3 + i); e = H * (1 - abs(q) ** 1.4) * (.72 + .28 * math.sin(n * 2.6 + i * 1.1)); rr = (4.6 - 1.8 * abs(q)) * k ** .5 * (1 if i < 5 else .8)
            for v in np.linspace(0, 1, 6):
                x, y = bx + q * 4 * v, fy - v * e; c.disc(x, y, rr * (1 - .35 * v), max(1, hot - 2))
                if v < .85: c.disc(x, y + .8, rr * .66 * (1 - .3 * v), max(1, hot - 1))
                if v < .5 and abs(q) < .8: c.disc(x, y + 1, rr * .36, hot)
    c.g[int(fy) + 6:] = 0
    return c.img(FIRE)
# ---------- 뒤로 끌리는 불꽃 한 가닥(반복): 몸 쪽이 굵고 뜨겁고, 끝에서 덩어리가 떨어져 나감
def streamer(c, x0, y0, L, th, rise, seed, i, n, hot=5):
    ph = 2 * math.pi * i / n
    for s in np.arange(0, L, .5):
        u = s / L; y = y0 - rise * u ** 1.4 + (1 + 3.4 * u) * math.sin(s / 9.5 - ph * 2 + seed) * min(1, u * 3); w = th * (1 - u) ** .75 * (.8 + .34 * math.sin(s / 6.2 - ph * 3 + seed * 2.1)) * min(1, .45 + u * 5)
        if u > .55 and math.sin(s / 5.3 - ph * 3 + seed) > 1.15 - .55 * u: continue           # 끝쪽은 끊겨 조각남
        if w < .7: w = .7
        x = x0 - s; c.disc(x, y, w, 1 if u > .72 else 2)
        if u < .8 and w > 1.2: c.disc(x, y + .4, w * .68, min(hot, 3))
        if u < .52 and w > 1.8: c.disc(x, y + .5, w * .42, min(hot, 4))
        if u < .26 and hot > 4 and w > 2.4: c.disc(x, y + .5, w * .22, 5)
def embers(c, x0, x1, y0, y1, m, i, n, seed):
    R = np.random.default_rng(seed)
    for _ in range(m):
        p = (R.random() + i / n) % 1; y = R.uniform(y0, y1) - 10 * p; x = x0 + (x1 - x0) * (p * .8 + R.random() * .2); r = R.uniform(.8, 1.7) * (1 - p * .5)
        c.disc(x, y, r, 4 if p < .4 else 3 if p < .7 else 2); c.disc(x + 1.5, y, r * .7, 3 if p < .6 else 2)
def flame_low(c, x, y, H, wd, i, n, seed):                                                    # 발밑 불길: 뒤로 눕는 혀
    ph = 2 * math.pi * i / n
    for s in np.linspace(0, 1, 22):
        q = H * (.8 + .25 * math.sin(ph * 2 + seed)); cx = x - s * wd - 2 * s * math.sin(ph * 2 + s * 3 + seed); cy = y - q * math.sin(s * 1.5) * (.35 + .65 * s); r = 3.3 * (1 - s) ** .7 + .5
        c.disc(cx, cy, r, 2 if s > .5 else 3)
        if s < .6: c.disc(cx, cy + .4, r * .55, 4)
def demon_charge(i, n=8):
    c = Cv(300, 200); o = 212 - 128                                                           # 몸 192x200 → 발 (212,188)
    for k, (x, y, L, th, r) in enumerate(((84, 84, 70, 7, -13), (80, 97, 96, 10, -9), (80, 113, 112, 12.5, -1), (82, 130, 104, 12, 5), (88, 146, 90, 10.5, 9), (96, 163, 66, 7.5, 9))): streamer(c, x + o, y, L, th, r, k * 1.9, i, n)
    for x, s in ((97, 0), (140, 2)): flame_low(c, x + o, 186, 13, 34, i, n, s)
    embers(c, 70 + o, 4, 84, 178, 13, i, n, 5); return c.img(FIRE)
HB = [np.array(Image.open(f'C:/GameDev/BeltScrollGame/art_preview/enemy_v2/hell_hound/charge/f{k:02d}.png').convert('RGBA'))[..., 3] > 0 for k in range(1, 5)]
def lick(c, x0, y0, L, th, rise, seed, i, n):
    """몸에 묻혀 시작해 뒤로 갈수록 가늘게 찢어지는 불꽃"""
    ph = 2 * math.pi * i / n
    for s in np.arange(-6, L, .5):
        u = max(0, s) / L; y = y0 - rise * u + 3.2 * u * math.sin(s / 8 - ph * 2 + seed); w = th * (1 - u) ** 1.25 * (.86 + .26 * math.sin(s / 5 - ph * 3 + seed * 2)); x = x0 - s
        if u > .68 and math.sin(s / 4 - ph * 3 + seed) > .75: continue
        w = max(w, .7); c.disc(x, y, w, 1 if u > .74 else 2)
        if u < .74 and w > 1.1: c.disc(x, y + .4, w * .66, 3)
        if u < .5 and w > 1.6: c.disc(x, y + .5, w * .4, 4)
        if u < .22 and w > 2.4: c.disc(x, y + .5, w * .22, 5)
def hound_charge(i, n=8):
    """달리기 4장(장당 0.1초)과 같은 박자 → 두 장씩 그 몸의 등·꼬리 윤곽에 붙임"""
    c = Cv(300, 160); o = 172 - 128; b = HB[i // 2]; top = lambda x: int(np.nonzero(b[:, x])[0][0]); tx = int(np.nonzero(b[:115].any(0))[0][0]) + 3; ty = top(tx + 3) + 2.5
    for x in range(tx + 6, 133):                                                              # 등과 꼬리 윗선을 따라 낮게 붙은 불
        y = top(x); q = 2.2 + 2.6 * abs(math.sin(x * .33 + i * math.pi / 4 * 1)) + 1.2 * math.sin(x * .9)
        for v in np.linspace(0, 1, 6): c.disc(x + o - v * q * .9, y + 2 - v * q, 1.9 * (1 - v * .6), 2 if v > .5 else 3)
        c.disc(x + o, y + 1, 1.2, 4)
    for k, (x, L, th, rise) in enumerate(((126, 58, 5, 5), (114, 62, 6, 3), (103, 66, 6.4, 0), (93, 56, 5.6, -3))): lick(c, x + o, top(x) + 2, L, th, rise, k * 1.9, i, n)
    lick(c, tx + 5 + o, ty, 46, 4.6, -1, 4, i, n)
    low = b[118:, :].copy(); xs = np.nonzero(low.any(0))[0]; feet = []                       # 바닥에 가까운 발마다
    for x in xs:
        y = 118 + int(np.nonzero(low[:, x])[0][-1])
        if y >= 132 and (not feet or x - feet[-1][1] > 3): feet.append([x, x, y])
        elif y >= 132: feet[-1][1] = x; feet[-1][2] = max(feet[-1][2], y)
    for q, (xa, xb, y) in enumerate(feet):
        if xb - xa >= 5: lick(c, xa + 4 + o, y - 2.5, 24, 3.2, 5, q * 2.1, i, n)
    embers(c, 74 + o, 14, 80, 144, 11, i, n, 8); return c.img(FIRE)
def track(i):
    c = Cv(64, 28); H = [5, 9, 10, 8, 6, 4, 2, 0, 0][i]; hot = [5, 5, 4, 4, 3, 3, 2, 2, 1][i]
    for x in np.arange(13, 51, .5): e = 1 - abs(x - 32) / 20; c.disc(x, 22 + .8 * math.sin(x * .7), 1.7 * e + .3, max(1, hot - 2), .9 * e + .3)
    for n, x in enumerate((17, 24, 31, 38, 45)):
        q = H * (.6, 1, .75, 1.05, .55)[n] * (.85 + .2 * math.sin(i * 2 + n * 2))
        for s in np.linspace(0, 1, 12):
            if q < 1: break
            r = 2.5 * (1 - s) ** .7 + .4; c.disc(x - s * 5, 21 - s * q, r, max(1, hot - 2)); 
            if s < .6: c.disc(x - s * 5, 21.4 - s * q, r * .5, hot - 1)
    return c.img(FIRE)
# ---------- 지휘관: 칼끝이 지난 자리(가로 타원 앞쪽 반), 뒤는 가늘고 앞은 굵게
def blade(c, P, th, t0, t1, cols, lead=.93, inner=0):
    """P(u)=바깥 가장자리 점, 안쪽으로 th(u). u t0→t1만 그림"""
    for u in np.arange(t0, t1, .0015):
        q = (u - t0) / (t1 - t0); x, y, nx, ny = P(u); w = th * min(1, q ** 1.1 * 1.05) * (1 if q < lead else max(.12, (1 - q) / (1 - lead)))
        for s in np.arange(0, max(w, .8), .5):
            e = s / max(w, .8); k = 0 if e < .3 else 1 if e < .66 else 2; k = max(k, 2 if q < .22 else 1 if q < .5 else 0); xi, yi = int(round(x + nx * s)), int(round(y + ny * s))
            if 0 <= xi < c.w and 0 <= yi < c.h: c.g[yi, xi] = max(c.g[yi, xi], cols[k])
def ell(u): a = math.radians(112 * (1 - u)); return 108 + 82 * math.cos(a), 115 + 14 * math.sin(a) ** .8, -.25 * u, -1
def up(u): a = math.radians(3 - 43 * u); r = 67 + 11 * u; return 122 + r * math.cos(a), 118 + r * math.sin(a), -math.cos(a), -math.sin(a)
def back(u): p0, p1, p2 = (157, 88), (163, 122), (143, 137); x = (1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0]; y = (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1]; n = math.hypot(110 - x, 112 - y); return x, y, (110 - x) / n, (112 - y) / n
def commander():
    W, H = 192, 176; F, ms = [], []
    def add(t, *q):
        c = Cv(W, H); [blade(c, *z) for z in q]; F.append(c.img(SOUL)); ms.append(t)
    B, M, D = (4, 3, 2), (3, 3, 2), (2, 2, 1)
    add(100); add(67, (back, 3.2, 0, 1, D)); add(433)
    add(50, (ell, 12, 0, 1, B)); add(50, (ell, 11, .1, 1, B)); add(50, (ell, 7, .35, 1, M)); add(50, (ell, 3.5, .62, 1, D)); add(50)
    add(58, (up, 13, 0, 1, M, .95)); add(59, (up, 6, .45, 1, D, .95)); add(117 + 99); return F, ms
# ---------- 아말감: 입에 고임 → 0.5초에 왈칵 → 턱에서 늘어져 떨어짐
def spit(i):
    c = Cv(192, 160); t = i * 50; mx, my = 126, 101; R = np.random.default_rng(11)
    if 300 <= t < 500:                                                                        # 몸을 숙이며 입가에 부풀어 오름
        q = (t - 250) / 250; c.disc(116, 88, 2.2 + 3.2 * q, 2); c.disc(116.5, 87.5, 1.4 + 2 * q, 3); c.disc(115.5, 86, .8 + .7 * q, 4)
        for s in np.arange(0, 3 + 9 * q, .5): c.disc(114, 90 + s, 1.1 - s * .04, 2)
    if t >= 500:
        k = (t - 500) / 50 + .6
        if k < 5.5:                                                                           # 앞으로 벌어지는 굵은 물살 + 이마 쪽 되튐
            L = [15, 27, 31, 25, 13][int(k)]; st = [0, 0, 5, 13, 21][int(k)] 
            for s in np.arange(min(st, L - 4), L, .5):
                u = s / 31; w = (3.6 + 5.2 * u ** .8 + 1.9 * math.sin(s * .75 + k * 2.2) * u) * [1, 1, .85, .6, .35][int(k)] * (1 if s < L - 5 else max(.3, (L - s) / 5)); y = my + 1.8 * math.sin(s * .55 + k) + 5 * u * u; x = mx - 2 + s
                c.disc(x, y, w, 2); c.disc(x, y - 1, w * .62, 3)
                if k < 3.5: c.disc(x, y - 1.6, w * .28, 4)
        for n in range(16):
            a = math.radians(R.uniform(-62, 26) if n < 12 else R.uniform(-125, -80)); sp = R.uniform(4, 9.5) if n < 12 else R.uniform(4, 6); r = R.uniform(1.2, 3.1) if n < 12 else R.uniform(1.4, 2.4); x = mx + 1 + math.cos(a) * sp * k; y = my + math.sin(a) * sp * k + .95 * k * k
            if y < 149 and k < 9: c.disc(x, y, r, 2); c.disc(x - .3, y - .4, r * .55, 3 if k > 3 else 4)
        q = min(1, k / 4); jx, jy = (125, 105) if t < 950 else (122, 102)                     # 턱에서 늘어지는 줄 두 가닥
        if k < 9.5:
            for dx, L, d in ((0, 13, 0), (-5, 7, 1.5)):
                e = max(0, k - 5 - d); 
                for s in np.arange(e * 9, L * q + e * 7, .5): 
                    if jy + s < 148: c.disc(jx + dx, jy + s, 1.5 - .5 * math.sin(s * .5), 2)
                if jy + min(L * q + e * 7, L + e * 7) < 146: yy = jy + min(L * q + e * 7, L + e * 7); c.disc(jx + dx, yy, 2.3, 2); c.disc(jx + dx - .5, yy - .5, 1.1, 4)
    return c.img(SLUDGE)
if __name__ == '__main__':
    old = [np.array(Image.open(f'{V}demon_awake_axe_se/f{k:02d}.png').convert('RGBA')) for k in range(9)]; z = np.zeros((200, 256, 4), np.uint8)
    IM = [impact(i, 256, 200, 174, 189, .86) for i in range(11)]; arc = {0: 4, 1: 4, 2: 5}
    save('demon_awake_axe_se', [z] + [over(old[arc[i]], a) if i in arc else a for i, a in enumerate(IM)] + [z], [700] + [50] * 11 + [67], (128, 188))
    save('demon_axe_impact', [impact(i, 176, 112, 88, 98, 1.12) for i in range(11)] + [np.zeros((112, 176, 4), np.uint8)], [50] * 12, (88, 98), note='slam_impact_offset (42,2)')
    save('demon_charge_fire', [demon_charge(i) for i in range(8)], [50] * 8, (212, 188), True); save('hound_charge_fire', [hound_charge(i) for i in range(8)], [50] * 8, (172, 148), True)
    save('fire_track', [track(i) for i in range(9)] + [np.zeros((28, 64, 4), np.uint8)], [50] * 10, (32, 22))
    F, ms = commander(); save('commander_sweep_se', F, ms, (96, 164)); save('amalgam_spit_se', [spit(i) for i in range(20)], [50] * 20, (96, 148))
