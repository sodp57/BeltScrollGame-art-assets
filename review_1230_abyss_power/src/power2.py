"""심연 이펙트 강화 시안 2차(생성 0): 2페이즈 공격들. usage: python power2.py [이름...] → ../fx, ../sheet2.png
불은 모두 '이어진 덩어리' 방식(wall·blob·column): 화면 칸마다 불길 높이와 견주어 색을 정함 → 끊긴 줄기나 구슬이 생기지 않음"""
import sys; sys.dont_write_bytecode = True
from power import *
import fx2
cusp = lambda a: 1 - np.abs(np.sin(a))
def paint(c, m, e, hot, th=(0, .2, .46, .74), y0=None):                                         # e = 0 가장자리 → 1 심지
    for lv, t in zip((hot - 3, hot - 2, hot - 1, hot), th):
        q = m & (e > t); q = q if y0 is None else q & (c.Y >= y0); c.g[q] = np.maximum(c.g[q], max(1, lv))
def wall(c, xa, xb, y, H, hot, ph, lean=0., f=.23, soft=.22, base=None, deep=3):               # 이어진 불벽: xa~xb 바닥에서 솟고 lean만큼 눕음
    f = min(f, 13 / max(H, 1) if H > 60 else f); big = max(1, H / 60); v = y - c.Y; vv = np.maximum(v, 0); xr = c.X - lean * vv - .0016 * lean * vv * vv - (1.2 + .02 * H) * np.sin(vv / (6.5 * big) - ph * 2 + c.X * .04) * np.minimum(1, vv / 8)
    s = np.clip((xr - xa) / (xb - xa), 0, 1); e = np.minimum(1, np.minimum(s, 1 - s) / soft) ** .8; hh = H * e * (.34 + .5 * cusp(xr * f * .5 + ph) ** (1.5 / big ** .5) + .34 * cusp(xr * f * .83 - ph * .7 + 1.3) ** (1.5 / big ** .5) + (.1 * cusp(xr * .21 - ph) if big > 1 else 0)) * (base(s) if base else 1)
    u = vv / np.maximum(hh, .01); paint(c, (v > -deep * e) & (hh > 1.2) & (u < 1), 1 - u, hot, (0, .14, .36, .66))
def blob(c, x, y, R, hot, ph, n=7, amp=.35, sq=1., hole=0., clip=None):                       # 사방으로 갈라지는 불덩이, hole>0이면 속이 빔
    dx, dy = c.X - x, (c.Y - y) / sq; d = np.hypot(dx, dy); a = np.arctan2(dy, dx) + d / max(R, 4) * .25 * sin(ph)
    out = R * (1 - amp * .5 + amp * cusp(a * n / 2 + ph) ** 1.6 + amp * .5 * cusp(a * n * .81 - ph * 1.3 + 1) ** 1.5); inn = R * hole * (1 + .25 * np.sin(a * 5 + ph)); u = (d - inn) / np.maximum(out - inn, .5)
    e = 1 - u if hole <= 0 else 1 - np.abs(u - .45) / .55; m = (u < 1) & (d >= inn); m = m if clip is None else m & clip; paint(c, m, e, hot)
def jet(c, x, y, a, L, w, hot, ph, s0=0.):                                                     # 한 방향으로 뻗는 불길
    dx, dy = c.X - x, c.Y - y; t = (dx * cos(a) + dy * sin(a)) / L; q = -dx * sin(a) + dy * cos(a) + 1.6 * np.sin(t * 7 + ph) * np.clip(t, 0, 1)
    hw = w * np.clip(1 - t, 0, 1) ** .8 * np.sqrt(np.clip((t - s0) / .1, 0, 1)) * (.72 + .5 * cusp(t * 5 - ph + 1)); e = 1 - np.abs(q) / np.maximum(hw, .3); e = e * np.clip(1.35 - t, 0, 1); paint(c, (t > s0) & (t < 1) & (np.abs(q) < hw), e, hot)
def slabs(c, x, y, i, n, W, seed):                                                             # 파인 바닥에서 일어선 돌판
    R = np.random.default_rng(seed); up = (.5, 1, 1.1, 1, 1, 1, .95, .85, .7, .5, .3, .15, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)[min(i, 21)]
    for k in range(n):
        px = x + (k - (n - 1) / 2) / n * 2 * W + R.uniform(-3, 3); h = R.uniform(7, 14) * up; w = R.uniform(3.5, 6); t = R.uniform(-.5, .5)
        if h < 1.5: continue
        for s in np.linspace(0, 1, 10): C2.disc(c.rk, px + t * h * s, y - h * s, w * (1 - .55 * s), 1); C2.disc(c.rk, px + t * h * s - .7, y - h * s - .4, w * .7 * (1 - .55 * s), 2)
        C2.disc(c.rk, px + t * h - 1, y - h + .5, w * .35, 3)
def floorglow(c, x, y, rx, lv, i):                                                             # 발밑 붉은 빛: 납작한 얼룩(몸을 안 가리게 발 아래쪽만)
    d = np.hypot((c.X - x) / rx, (c.Y - y - 8) / 8) + .04 * np.sin(c.X * .5 + i); q = (d < 1) & (c.Y >= y); c.g[q] = np.maximum(c.g[q], lv)
def cool(c, xa, xb): m = (c.X < xa) | (c.X > xb); c.g[m] = np.minimum(c.g[m], 3)                 # 실제 판정 밖은 식은 색까지만
def below(c, y): c.g[:int(y)] = 0
def cast2(i):                                                                                  # 원거리: 불덩이가 도끼날보다 크게 자라고 바닥이 갈라짐 → 0.70초에 앞뒤로 터짐
    c = C2(330, 220); x, y = 196, 154; fx_, fy = 150, 199; R = np.random.default_rng(4); fl = min(1, (i + 1) / 9)
    if i < 24: cracks(c, fx_ + 14, fy + 5, 84, 5 - max(0, i - 15) // 2 if i > 13 else 2 + i // 5, 6, 11, fl, max(0, i - 16) / 8, 2.2); floorglow(c, fx_ + 14, fy - 2, 20 + 50 * fl * (1 if i < 18 else .6), 1, i); below(c, fy)
    if i < 14:
        u = (i + 1) / 14; r = 5 + 13.5 * u ** 1.2 + 1. * sin(i * 2.2)
        for k in range(44):                                                                    # 빨려 드는 불씨: 멀리서 휘어 들어옴
            p = (R.random() + i / 14 * 1.8) % 1; a = R.uniform(0, 2 * pi) + p * 1.9; d = (62 + 24 * R.random()) * (1 - p) ** 1.15 + r * .7; q = 4 if p > .45 else 3 if p > .2 else 2
            if d * u < 8: continue
            for s in np.linspace(0, 1, 7): c.disc(x + cos(a - s * .16) * (d + s * 9 * (.4 + p)), y + sin(a - s * .16) * (d + s * 9 * (.4 + p)) * .82, max(.6, (1.9 * p + .5) * (1 - .7 * s)), max(1, q - int(s * 2.5)))
        for k in range(3): a = i * .75 + k * 2.1; jet(c, x + cos(a) * r * 1.9, y + sin(a) * r * 1.7, a + pi - .8, r * 1.7, 2.6 * u + .8, 4, i + k)         # 감겨 드는 굵은 줄기
        blob(c, x, y, r * 1.18, 5, i * .9, 7, .38); c.disc(x, y, r * .58, 5); c.disc(x, y, r * (.3 + .07 * (i % 2)), 6)
    else:
        k = i - 14; hot = (6, 6, 5, 5, 4, 4, 3, 3, 2, 2, 1, 1)[min(k, 11)]
        if k < 9:
            g = (.75, 1, 1.05, 1, .92, .8, .66, .5, .34)[k]; s0 = (0, 0, .05, .18, .32, .46, .6, .72, .82)[k]
            for q, (a, L, w) in enumerate(((0, 104, 15), (.3, 72, 10), (-.3, 72, 10), (.72, 46, 8), (-.72, 46, 8), (pi - .42, 62, 9), (pi + .5, 66, 10), (pi + .08, 40, 8), (-1.35, 48, 8))): jet(c, x + 3, y, a, L * g, w * (1.1 - .09 * k), hot, k * 1.1 + q, s0)
            blob(c, x + 4, y, (27, 25, 25, 24, 22, 20, 17, 13, 8)[k], hot, k, 9, .4, 1, (0, 0, .2, .4, .55, .66, .75, .82, .88)[k])
        if k < 2: flash(c, x + 6, y, (25, 21)[k], k)
        debris(c, x + 6, y, k, 22, 13, 9, -35, 75, 1.8, .15, 10); debris(c, x - 4, y, k, 9, 9, 19, 110, 200, 1.8, 0, 8)
    return c.out()
def charge_stop2(i):                                                                           # 급정거: 바닥이 파이고 등 뒤의 불이 앞으로 쏠려 몸을 넘어 치솟음(몸 뒤)
    c = C2(320, 250); x, y = 130, 214; k = i
    if i < 16:
        for s in np.arange(-108, 40, 1.):                                                      # 깊게 긁힌 두 줄
            q = (s + 108) / 148; H_ = 5 - i // 3 - (q < .55) - (q < .25)
            if H_ > 0: [(c.disc(x + s, y + d + .9 * sin(s * .4), 2.3 * q + .5, max(1, H_ - 2), 1.6), c.disc(x + s, y + d + .9 * sin(s * .4), 1.3 * q + .2, H_, .8)) for d in (-4, 4)]
        cracks(c, x + 44, y, 78, max(1, 5 - i // 4), 31, 9, min(1, (i + 1) / 4), max(0, i - 7) / 9, 2.4)
    if i < 11:
        p = i * .75; wall(c, x - 78, x + 44, y - 2, (44, 104, 158, 184, 176, 152, 122, 90, 60, 34, 14)[i], (5, 5, 5, 5, 4, 4, 4, 3, 3, 2, 2)[i], p, (-.32, -.1, .16, .36, .5, .6, .66, .7, .72, .74, .75)[i], .17, .3)      # 등 뒤 불: 뒤로 눕다가 앞으로 쏠림
        wall(c, x + 14, x + 98, y + 3, (30, 62, 86, 92, 82, 64, 46, 30, 18, 9, 4)[i], (6, 6, 5, 5, 5, 4, 4, 3, 3, 2, 2)[i], p * 1.2 + 1, (.05, .12, .16, .18, .2, .2, .2, .2, .2, .2, .2)[i], .22, .3, lambda s: .5 + .8 * s, 5)                 # 앞 불물결: 멀리 가지 않고 높고 두꺼움
    if i < 2: flash(c, x + 40, y - 6, (24, 28)[i], i)
    slabs(c, x + 58, y + 4, i, 7, 40, 5); debris(c, x + 48, y, i, 30, 19, 8, 30, 118, 2.3, .72, 14); return c.out()
def bolt(i, n=8):                                                                              # 날아가는 불덩이(반복): 발사 직전 불덩이와 같은 크기
    c = C2(140, 64); x, y = 104, 32; p = 2 * pi * i / n
    for q, (dy, L, w) in enumerate(((0, 84, 15), (-7, 62, 8), (7, 66, 8))): jet(c, x + 4, y + dy, pi + .05 * sin(p + q * 2), L * (1 + .08 * sin(p * 2 + q)), w, 4, -p + q * 2)
    d = np.hypot(c.X - x, c.Y - y); paint(c, d < 17.5 + 1.6 * np.sin(np.arctan2(c.Y - y, c.X - x) * 5 - p), 1 - d / 18.5, 5); c.disc(x + 3, y, 11, 5); c.disc(x + 5, y - .5, 6 + .8 * sin(p * 2), 6)
    for k in range(6): t = (i / n + k * .37) % 1; c.disc(x - 30 - 66 * t, y + (k % 3 - 1) * 13 + 4 * sin(t * 6 + k), 1.7 * (1 - t) + .5, 4 if t < .4 else 3 if t < .7 else 2)
    return c.out()
def burst(i, c, x, y, S, clip=None, sq=1.):
    if i < 10:
        hot = (6, 6, 5, 5, 4, 4, 3, 3, 2, 2)[i]; blob(c, x, y, S * (.62, .95, 1.12, 1.2, 1.24, 1.27, 1.29, 1.3, 1.31, 1.32)[i], hot, i * .35 + 1, 9, .5, sq, (0, 0, .28, .46, .6, .7, .78, .84, .89, .93)[i], clip)
        if i < 8: [jet(c, x, y, a + .1 * sin(k), S * (1.5 + .5 * sin(k * 2.7)) * (.6, 1, 1.1, 1.1, 1.05, 1, .95, .9)[i], S * .17, max(1, hot - 1), i + k, (0, 0, .3, .45, .6, .7, .8, .88)[i]) for k, a in enumerate(np.arange(0, 2 * pi, 2 * pi / 11))]
    if i < 2: flash(c, x, y, S * (.6, .55)[i], i)
def bolt_hit(i): c = C2(200, 170); burst(i, c, 100, 80, 40); debris(c, 100, 88, i, 26, 15, 3, 0, 180, 2.3, .25, 12); return c.out()
def bolt_wall(i): c = C2(110, 170); burst(i, c, 106, 80, 42); debris(c, 104, 84, i, 20, 14, 5, 95, 200, 2.2, .5, 12); return c.out()
def bolt_floor(i):
    c = C2(220, 130); x, y = 110, 108
    if i < 15: cracks(c, x, y, 88, max(1, 5 - i // 4), 9, 10, min(1, (i + 1) / 3), max(0, i - 7) / 9, 2.6)
    if i < 10: wall(c, x - 46 - 2 * i, x + 46 + 2 * i, y + 3, (36, 66, 78, 74, 62, 48, 34, 22, 12, 6)[i], (6, 6, 5, 5, 5, 4, 4, 3, 3, 2)[i], i * .8, 0, .2, .34, lambda s: 1.15 - .9 * np.abs(s - .5), 5)
    if i < 2: flash(c, x, y - 8, (24, 28)[i], i)
    debris(c, x, y, i, 28, 17, 6, 20, 160, 2.4, .5, 13); return c.out()
def bolt_fizzle(i): c = C2(80, 64); i < 8 and blob(c, 44, 32, (16, 18, 19, 19, 18, 16, 13, 9)[i], (4, 4, 3, 3, 3, 2, 2, 1)[i], i * .7, 6, .45, 1, (0, .2, .4, .55, .66, .75, .82, .88)[i]); motes(c, i, 9, 3, 28, 60, 26, 46, 3, 8, 3); return c.out()
OLD = [np.array(Image.open(f'{V}demon_awake_axe_se/f{k:02d}.png').convert('RGBA')) for k in range(9)]
def pad(a, w, hh, ox, oy): o = np.zeros((hh, w, 4), np.uint8); o[oy:oy + a.shape[0], ox:ox + a.shape[1]] = a; return o
def axe(i):                                                                                    # 도끼 공격(몸 앞): 하얀 심지 → 도끼 앞에서 용암이 갈라져 솟음 → 금이 남음
    c = C2(340, 230); x, y = 196, 205
    if i < 13: cracks(c, x, y, 82, max(1, 5 - i // 3), 14, 10, min(1, (i + 1) / 3), max(0, i - 6) / 7, 2.5); below(c, y - 6)
    if i < 9:
        hot = (6, 6, 5, 5, 4, 4, 3, 3, 2)[i]; H = (40, 80, 98, 90, 72, 52, 34, 19, 8)[i]
        wall(c, x - 14, x + 17, y + 2, H, hot, i * .8, .05, .3, .3, None, 4); wall(c, x - 38, x - 2, y + 3, H * .55, hot, i * .8 + 2, -.3, .3, .3, None, 4)            # 앞쪽이 큼(판정 앞끝 62px 안), 뒤는 낮게
    if i < 2: flash(c, x - 4, y - 8, (19, 22)[i], i)
    debris(c, x, y, i, 30, 17, 11, 22, 150, 2.4, .5, 12); cool(c, x - 38, x + 17); return c.out()
def axe_frames(): o = [pad(OLD[k], 340, 230, 22, 16) for k in range(9)]; arc = {0: 4, 1: 4, 2: 5}; z = np.zeros((230, 340, 4), np.uint8); return [z] + [over(o[arc[i]], axe(i)) if i in arc else axe(i) for i in range(14)] + [z]
def slam(i):                                                                                   # 내려치기 바닥(몸 뒤): 넓은 불 고리와 솟는 용암 벽, 금이 화면 폭으로
    c = C2(400, 230); x, y = 200, 198
    if i < 20: cracks(c, x, y, 176, max(1, 5 - max(0, i - 4) // 4), 17, 13, min(1, (i + 1) / 4), max(0, i - 10) / 9, 3.4)
    m0 = x + 20                                                                                # 판정 가운데
    if i < 11:
        q = 1 - (1 - min(1, (i + 1) / 6)) ** 2; hot = (6, 6, 5, 5, 5, 4, 4, 3, 3, 2, 2)[i]; rx = 16 + 21 * q
        ring(c, m0, y + 1, rx, rx * .3, (20, 30, 32, 30, 26, 21, 16, 12, 8, 5, 3)[i], (6, 6.4, 6, 5.4, 4.6, 4, 3.4, 3, 2.2, 1.6, 1.2)[i], hot, i, 14, gap=0 if i < 6 else .4)
        H_ = (60, 124, 156, 150, 128, 100, 72, 48, 28, 14, 5)[i]; wall(c, m0 - 42, m0 + 4, y, H_ * .72, max(1, hot - 1), i * .75 + 2, .04 + .01 * i, .19, .4, lambda s: 1.15, 4); wall(c, m0 - 14, m0 + 40, y, H_, hot, i * .75, .04 + .015 * i, .19, .4, lambda s: 1.2, 4)
        if i > 1: rr = 46 + 66 * min(1, (i - 1) / 6); [c.disc(x + 10 + cos(a) * rr * (1 + .1 * sin(a * 7)), y + 2 + sin(a) * rr * .2, 1.6 - .1 * i + .5 * sin(a * 5), 2 if i < 7 else 1) for a in np.arange(0, 2 * pi, .23) if sin(a * 3.7 + i * .4) > -.3]                # 판정 밖: 식은 불씨만 퍼짐
    if i < 2: flash(c, m0, y - 14, (30, 36)[i], i)
    slabs(c, m0, y + 3, i, 9, 56, 12); debris(c, x, y - 4, i, 42, 22, 7, 25, 155, 2.6, .6, 15); motes(c, i - 4, 24, 5, 90, 310, 150, 200, 5, 12, 4); cool(c, x - 20, x + 61); return c.out()
def slam_front(i):                                                                             # 내려치기 앞 겹(몸 앞, 궤적 장에 얹음): 발 앞쪽으로만 낮게
    c = C2(400, 230); x, y = 200, 206
    if i < 7: wall(c, x - 22, x + 62, y - 3 + 8 * np.sqrt(np.clip(1 - ((c.X - x - 20) / 43) ** 2, 0, 1)), (16, 27, 29, 24, 17, 10, 5)[i], (6, 5, 5, 4, 4, 3, 2)[i], i * .9, 0, .3, .5, None, 2)      # 밑선이 앞으로 둥긂
    debris(c, x, y, i, 14, 12, 23, 30, 150, 2.2, .7, 10); return c.out()
def charge(i, n=8):                                                                            # 돌진(몸 뒤 반복): 앞을 밀어내는 불 앞머리 + 뒤로 끌리는 두꺼운 불
    c = C2(380, 230); o = 250 - 128; oy = 206 - 188; p = 2 * pi * i / n
    for k, (x, y, L, th, r) in enumerate(((104, 74, 104, 13, -14), (82, 92, 138, 15, -10), (84, 116, 164, 18, -2), (88, 140, 150, 16, 6), (98, 164, 110, 12, 8))): jet(c, x + o + 8, y + oy, pi + r * .008, L * (1 + .06 * sin(p + k)), th, 5, -p * 2 + k * 1.9)
    X = c.X - (128 + o); Y = c.Y - (122 + oy); fr = 54 - 26 * np.abs(Y / 72) ** 2 + 3 * np.sin(Y * .16 + p) + 1.6 * np.sin(Y * .37 - p * 2); bk = fr - 25 * np.clip(1 - np.abs(Y / 72) ** 2, 0, 1) - 26 * cusp(Y * .085 + p) ** 1.5 * np.clip(1 - np.abs(Y / 72) ** 4, 0, 1) * (.35 + np.abs(Y / 72))          # 앞머리: 초승달, 뒤끝이 불길로 찢어짐
    u = (fr - X) / np.maximum(fr - bk, 1); paint(c, (u > 0) & (u < 1) & (np.abs(Y) < 72), 1 - np.abs(u - .3) / np.where(u > .3, .7, .3), 5, (0, .22, .5, .78))
    [flame_low(c, x + o, 187 + oy, 17, 44, i, n, s) for x, s in ((108, 0), (150, 2), (182, 4))]; embers(c, 60 + o, 6, 90, 196, 20, i, n, 5); return c.out()
def track2(i):                                                                                 # 지나간 자리: 무릎 높이 불이 남았다 식음
    c = C2(110, 74); H = (20, 40, 46, 42, 36, 30, 24, 18, 12, 7, 3, 0, 0)[min(i, 12)]
    for s in np.arange(-44, 44, .7): e = 1 - abs(s) / 46; c.disc(55 + s, 60 + .8 * sin(s * .5), 2.6 * e + .5, max(1, 5 - i // 3), 1.3 * e + .4)
    H and wall(c, 12, 98, 62, H, max(1, 5 - i // 3), i * .7, -.18, .21, .3, None, 3); return c.out()
def pillar_front(i):                                                                           # 앞 겹(캐릭터 앞): 발밑 낮은 불과 파편만, 폭은 판정 안
    c = C2(120, 90); x, y = 60, 72
    if i < 11: wall(c, x - 23, x + 23, y - 2 + 6 * np.sqrt(np.clip(1 - ((c.X - x) / 24) ** 2, 0, 1)), (8, 15, 17, 16, 15, 14, 13, 11, 8, 5, 3)[i], (6, 5, 5, 5, 4, 4, 4, 4, 3, 3, 2)[i], i * .9, 0, .34, .45, None, 2)
    debris(c, x, y, i, 12, 9, 24, 25, 155, 1.8, .6, 10); return c.out()
def pillar(i):                                                                                 # 소환 기둥: 판정 0.08~0.38초 = 장 2~7, 가운데 기둥 폭 = 판정 46px
    c = C2(190, 236); x, y = 95, 218
    if i < 17: cracks(c, x, y, 82, max(1, 5 - i // 4), 27, 10, min(1, (i + 1) / 3), max(0, i - 9) / 8, 2.6)
    if i < 13:
        H = (34, 120, 186, 200, 202, 202, 200, 194, 0, 0, 0, 0, 0)[i]; W_ = (17, 22, 24, 24, 24, 23.5, 23, 20, 15, 11, 7, 4, 2)[i]; hot = (6, 6, 5, 5, 5, 5, 5, 4, 4, 3, 3, 2, 2)[i]; v = y - c.Y; cx = x + 2.6 * np.sin(v * .045 - i * .9) * np.clip(v / 60, 0, 1)
        lo = (0, 0, 0, 0, 0, 0, 0, 0, 40, 84, 120, 150, 172)[i]; H = H or 196; top = H - 26 * (1 - cusp((c.X - x) * .16 + i * .8) ** 1.3); s = np.clip(v / 200, 0, 1)
        hw = W_ * (1.12 - .34 * s + .3 * np.exp(-np.maximum(v, 0) / 12)) + 3.4 * cusp(v * .07 - i * 1.1 + np.sign(c.X - x)) ** 1.4 - 1.5; m = (v > -3) & (v < top) & (v > lo + 12 * cusp(c.X * .2 + i) * (lo > 0) - 3) & (np.abs(c.X - cx) < hw)
        e = (1 - np.abs(c.X - cx) / np.maximum(hw, .5)) * np.clip((top - v) / 30, .15, 1) + .12 * np.sin(v * .13 - i * 2.2 + (c.X - x) * .12); paint(c, m, e, hot, (-9, .16, .36, .62))
        if i < 11: K = (30, 56, 60, 54, 46, 40, 34, 27, 19, 11, 5)[i]; wall(c, x - 37, x - 6, y + 3, K * .8, max(1, hot - 2), i * .8, -.2, .25, .3, None, 4); wall(c, x + 6, x + 37, y + 3, K * .8, max(1, hot - 2), i * .8 + 2, .2, .25, .3, None, 4)
    if i < 2: flash(c, x, y - 8, (22, 26)[i], i)
    slabs(c, x, y + 4, i, 6, 40, 3); debris(c, x, y - 6, i, 30, 21, 4, 48, 132, 2.3, .5, 15); motes(c, i - 3, 18, 6, 60, 130, 60, 210, 7, 11, 4); cool(c, x - 24, x + 24); return c.out()
def run(f, n): return [f(i) for i in range(n)] + [np.zeros_like(f(0))]
SLAM_MS = [100, 50, 50]
def slam_trail():                                                                              # 지금 궤적(몸 여섯 장) + 앞 겹: 0.20초에 닿음 → 제 시계
    o = [pad(np.array(Image.open(f'{V}demon_awake_slam_se/f{k:02d}.png').convert('RGBA')), 400, 230, 200 - 170, 206 - 190) for k in range(6)]; z = np.zeros((230, 400, 4), np.uint8)
    return [z] + [over(o[3] if i < 2 else o[4] if i < 4 else z, slam_front(i)) for i in range(10)] + [z]
SP = {'demon_cast': (lambda: run(cast2, 27), 50, (150, 198), False), 'demon_charge_stop': (lambda: run(charge_stop2, 17), 50, (130, 214), False),
      'demon_bolt': (lambda: [bolt(i) for i in range(8)], 50, (104, 32), True), 'demon_bolt_hit': (lambda: run(bolt_hit, 13), 40, (100, 80), False), 'demon_bolt_wall': (lambda: run(bolt_wall, 13), 40, (106, 80), False), 'demon_bolt_floor': (lambda: run(bolt_floor, 15), 40, (110, 105), False), 'demon_bolt_fizzle': (lambda: run(bolt_fizzle, 9), 40, (44, 32), False),
      'demon_awake_axe_se': (axe_frames, [700] + [50] * 14 + [67], (150, 204), False), 'demon_awake_slam_se': (slam_trail, [200] + [50] * 10 + [50], (158, 204), False), 'demon_axe_impact': (lambda: run(slam, 20), 50, (200, 198), False),
      'demon_charge_fire': (lambda: [charge(i) for i in range(8)], 50, (250, 206), True), 'fire_track': (lambda: run(track2, 13), 50, (55, 60), False), 'demon_pillar': (lambda: run(pillar, 17), 50, (95, 218), False), 'demon_pillar_front': (lambda: run(pillar_front, 14), 50, (60, 72), False)}
if __name__ == '__main__':
    W = sys.argv[1:] or list(SP)
    for n in W: f, ms, o, lp = SP[n]; F = f(); save(n, F, ms if isinstance(ms, list) else [ms] * len(F), o, lp, note=n)
    im = lambda p: Image.open(p).convert('RGBA'); E_ = E
    B = {'demon_cast': ('ranged/f07', (6, 12, 14, 16, 19), 1), 'demon_charge_stop': ('idle/f00', (0, 2, 4, 6, 9), 0), 'demon_bolt': (None, (0, 2, 4, 6, 7), 1), 'demon_bolt_hit': (None, (0, 1, 3, 5, 8), 1), 'demon_bolt_wall': (None, (0, 1, 3, 5, 8), 1), 'demon_bolt_floor': (None, (0, 1, 3, 5, 9), 1), 'demon_bolt_fizzle': (None, (0, 1, 3, 5, 7), 1), 'demon_awake_axe_se': ('attack/f05', (1, 2, 3, 5, 8), 1), 'demon_awake_slam_se': ('slam/f04', (1, 2, 3, 5, 7), 1), 'demon_axe_impact': ('slam/f04', (0, 1, 3, 6, 10), 0), 'demon_charge_fire': ('charge/f02', (0, 2, 4, 6, 7), 0), 'fire_track': (None, (0, 2, 5, 8, 10), 1), 'demon_pillar': (None, (0, 2, 5, 8, 11), 1), 'demon_pillar_front': (None, (0, 2, 5, 8, 11), 1)}
    CW, CH = 400, 240; S = Image.new('RGB', (5 * (CW + 2), len(W) * (CH + 2)))
    for r, n in enumerate(W):
        b, K, front = B[n]; o = SP[n][2]; ox = 42 if n == 'demon_axe_impact' else 0
        for q, k in enumerate(K):
            c = Image.new('RGBA', (CW, CH), (52, 44, 48, 255)); X, Y = (240 if n == 'demon_charge_fire' else 170 if ox or 'slam' in n else 190), (212 if b or n == 'demon_pillar' else 130); f = im(f'{HERE}/fx/{n}/f{k:02d}.png'); L = [(f, o, ox)]
            if b: L.insert(0 if front else 1, (im(f'{E_}{b}.png'), FT, 0))
            for z, a, d in L: s = Image.new('RGBA', c.size); s.paste(z, (X + d - a[0], Y - a[1])); c.alpha_composite(s)
            S.paste(c, (q * (CW + 2), r * (CH + 2)))
    S.save(f'{HERE}/sheet2.png'); print(S.size)
