"""심연 이펙트 강화 시안 1차(생성 0): 2페이즈 빈칸 다섯 + 각성. usage: python power.py [이름...] → ../fx, ../sheet.png"""
import sys; sys.dont_write_bytecode = True
import fx2; from fx2 import *
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'; fx2.HERE = HERE; E = 'C:/GameDev/BeltScrollGame/art_preview/enemy_v2/demon_awake/'; N = 'C:/GameDev/BeltScrollGame-art-assets/review_1230_demon_awake/frames/'
PAL = FIRE + [h('#fffdf0')]; ROCK = [h('#1c1218'), h('#3a2a30'), h('#5c464a'), h('#86706e')]; sin, cos, pi = math.sin, math.cos, math.pi
class C2(Cv):
    def __init__(s, w, hh): super().__init__(w, hh); s.rk = Cv(w, hh)
    def disc(s, x, y, r, c, ry=None):
        ry = ry or r; x0, x1, y0, y1 = max(0, int(x - r) - 1), min(s.w, int(x + r) + 2), max(0, int(y - ry) - 1), min(s.h, int(y + ry) + 2)
        if x0 >= x1 or y0 >= y1: return
        g = s.g[y0:y1, x0:x1]; m = ((s.X[y0:y1, x0:x1] - x) / r) ** 2 + ((s.Y[y0:y1, x0:x1] - y) / ry) ** 2 < 1; g[m] = np.maximum(g[m], c)
    def out(s): return over(s.rk.img(ROCK), s.img(PAL))
def tongue(c, x, y, H, r, hot, lean, ph):                                                     # 불길 하나: 배가 부르고 S자로 휘며 곁가지와 떨어져 나간 끝조각이 있음
    def lick(x, y, H, r, ph, lean, tip):
        for s in np.linspace(0, 1, max(5, int(H / 1.1))):
            sw = H * .11 * sin(s * 4.6 + ph) * s; xx = x + lean * s * s * H + sw; yy = y - s * H; w = r * (1 - s) ** .8 * (1 + .55 * sin(min(1, s * 2.2) * pi)) + .4
            if tip and .74 < s < .82: continue
            if s > .82: w = max(w, r * .22)
            c.disc(xx, yy, w, max(1, hot - 3 if s > .7 else hot - 2)); s < .72 and w > 1 and c.disc(xx, yy + .8, w * .68, max(1, hot - 1)); s < .46 and w > 1.6 and c.disc(xx, yy + 1.2, w * .4, hot)
    lick(x, y, H, r, ph, lean, H > 16)
    if H > 13: lick(x + r * 1.1, y, H * (.42 + .14 * sin(ph * 1.7)), r * .7, ph + 2, lean + .22, False); lick(x - r * 1.1, y, H * (.5 + .14 * cos(ph * 1.3)), r * .7, ph + 4, lean - .2, False)
def ring(c, cx, cy, rx, ry, H, r, hot, i, n, a0=0, a1=2 * pi, gap=0):                         # 바닥에 놓인 불 고리: 이어진 밑동 위로 크고 작은 불길이 섞여 바깥으로 눕음
    if not gap:
        for a in np.arange(a0, a1, 1.6 / max(rx, 8)): w = r * (.62 + .25 * sin(a * 11 + i)); c.disc(cx + rx * cos(a), cy + ry * sin(a), w, max(1, hot - 2), w * .7); c.disc(cx + rx * cos(a), cy + ry * sin(a) + .6, w * .6, max(1, hot - 1), w * .4)
    for k in range(n):
        a = a0 + (a1 - a0) * (k + .5 + .32 * sin(k * 4.3)) / n; j = .34 + .66 * abs(sin(k * 2.1 + i * .5)) ** 1.5
        if gap and sin(k * 1.9 + 2) > 1.25 - gap: continue
        tongue(c, cx + rx * cos(a), cy + ry * sin(a), max(1.5, H * j * (1 + .2 * sin(a))), r * (.6 + .4 * j), hot, cos(a) * .5, k * 1.7 + i * .8)
def cracks(c, cx, cy, L, hot, seed, n=9, grow=1., cool=0., w=1.8):                            # 원근으로 눌린 금: 가지까지
    R = np.random.default_rng(seed)
    def go(x, y, a, l, w, d):
        px, py = x, y; st = int(l / 2)
        for s in range(st):
            u = s / st; a += R.uniform(-.34, .34); px += 2 * cos(a); py += 2 * sin(a) * .34
            if u * (1 if d == 0 else 1.3) > grow: R.random(3) if False else None; continue
            q = hot - int(2.4 * u + cool * 3 * u); 
            if q >= 1: c.disc(px, py, max(.6, w * (1 - u) + .5), max(1, q - 1), max(.55, (w * (1 - u) + .4) * .6)); c.disc(px, py, max(.55, w * .45 * (1 - u)), q, .55)
            if d < 1 and s in (st // 3, 2 * st // 3): go(px, py, a + R.choice((-1, 1)) * R.uniform(.5, .95), l * .42, w * .7, d + 1)
    for k in range(n): go(cx, cy, 2 * pi * k / n + R.uniform(-.25, .25), L * R.uniform(.65, 1), w, 0)
def debris(c, cx, cy, i, n, sp, seed, a0=25, a1=155, g=2.6, rock=.45, life=11, dt=1.):        # 돌과 불똥이 포물선으로
    R = np.random.default_rng(seed)
    for _ in range(n):
        a = math.radians(R.uniform(a0, a1)); v = sp * R.uniform(.5, 1); t = (i + .5) * dt - R.uniform(0, 1.2); r = R.uniform(1.1, 3.2); is_r = R.random() < rock; L = life * R.uniform(.6, 1); x0 = cx + R.uniform(-8, 8)
        if t <= 0 or t > L: continue
        x = x0 + cos(a) * v * t; y = cy - sin(a) * v * t + g * t * t / 2
        if y > cy + 5: continue
        if is_r: q = c.rk; r *= 1.15; C2.disc(q, x, y, r, 1); C2.disc(q, x - .5, y - .6, r * .7, 2); C2.disc(q, x - .8, y - 1, r * .3, 3); t < 5 and c.disc(x + r * .4, y + r * .5, r * .4, 3 if t > 3 else 4)
        else:
            vx, vy = cos(a) * v, -sin(a) * v + g * t; q = math.hypot(vx, vy); H_ = 5 if t < 2 else 4 if t < 4 else 3 if t < 7 else 2
            for s in np.linspace(1, 0, 5): c.disc(x - vx / q * s * r * 2.2, y - vy / q * s * r * 2.2, max(.6, r * .62 * (1 - .6 * s)), max(1, H_ - (s > .4) - (s > .8)))
def flash(c, x, y, r, i):                                                                      # 하얀 심지: 울퉁불퉁한 별이 아니라 덩어리, 0.1초 안
    for k in range(9): a = k * 2 * pi / 9 + i; c.disc(x + cos(a) * r * .55, y + sin(a) * r * .4, r * (.42 + .16 * sin(k * 2.4 + i)), 5)
    c.disc(x, y, r * .72, 6, r * .55)
def motes(c, i, n, seed, x0, x1, y0, y1, up, life=9, hot=4):
    R = np.random.default_rng(seed)
    for _ in range(n):
        t = i - R.uniform(0, 7); L = life * R.uniform(.6, 1); x = R.uniform(x0, x1); y = R.uniform(y0, y1); u = t / L
        if 0 < u < 1: c.disc(x + 3 * sin(t * .6 + x), y - up * t * (.5 + .5 * u), 1.5 * (1 - .6 * u), max(1, hot - int(u * 4)))
FT = (128, 188)
def cast(i):                                                                                   # 원거리: 도끼날(발에서 46,-44)로 불씨가 빨려 들어 커지다 0.70초에 앞으로 터짐
    c = C2(256, 200); x, y = 174, 144; R = np.random.default_rng(4)
    if i < 14:
        u = (i + 1) / 14
        for k in range(26):
            p = (R.random() + i / 14 * 1.6) % 1; a = R.uniform(0, 2 * pi) + p * 2.2; d = 46 * (1 - p) ** 1.2 * (.5 + .5 * u) + 3; q = 4 if p > .5 else 3
            for s in range(4): c.disc(x + cos(a - s * .09) * (d + s * 1.6), y + sin(a - s * .09) * (d + s * 1.6) * .8, max(.6, 1.5 * p + .3 - s * .3), max(1, q - s))
        r = 2.5 + 9 * u ** 1.3 + .8 * sin(i * 2.2)
        for k in range(8): a = k * pi / 4 + i * .5; c.disc(x + cos(a) * r * .62, y + sin(a) * r * .62, r * (.45 + .12 * sin(k * 2 + i)), 2); c.disc(x + cos(a) * r * .45, y + sin(a) * r * .45, r * .42, 3)
        c.disc(x, y, r * .66, 4); c.disc(x, y, r * .44, 5); c.disc(x, y, r * (.18 + .1 * (i % 2)), 6)
    else:
        k = i - 14
        if k < 2: flash(c, x + 4, y, (17, 14)[k], k)
        if k < 6:
            for q, (a, L) in enumerate(((0, 44), (.34, 32), (-.34, 32), (.8, 20), (-.8, 20), (2.6, 16), (-2.6, 16))):          # 앞으로 갈라지는 불 다섯 가닥
                L *= (.7, 1, 1, .9, .7, .5)[k]; s0 = (0, 0, .15, .35, .55, .72)[k]
                for s in np.arange(s0, 1, .03): w = (6.4 - .5 * k) * (1 - s) ** .7 * (1 + .3 * sin(s * 9 + k + q)); px, py = x + 4 + cos(a) * L * s, y + sin(a) * L * s; c.disc(px, py, max(.7, w), 2 if s > .6 or k > 3 else 3); s < .75 and w > 1.4 and c.disc(px, py, w * .6, 4 if k < 4 else 3)
        debris(c, x + 6, y, k, 12, 9, 9, -30, 60, 1.6, 0, 8)
    return c.out()
def summon_body(i):                                                                            # 소환 포효: 날개 양옆으로 불길이 솟고 입에서 불, 몸 가운데는 비움
    c = C2(256, 230); o = 30; t = i * 50; R = np.random.default_rng(2)
    u = min(1, t / 330)
    if t < 1050:
        k = 1 if t < 760 else 1 - (t - 760) / 290
        for sg in (-1, 1):
            for q, (d, m) in enumerate(((88, .42), (77, .7), (66, 1), (55, .72), (46, .4))): tongue(c, 128 + sg * d + 1.5 * sin(i * .8 + q), 189 + o, max(3, (16 + 74 * u ** 2) * m * k * (.8 + .28 * sin(i * .9 + q * 2.3 + sg))), (3 + 4.4 * u * m) * k + .8, 5 if 300 <= t < 650 else 4, sg * -.08, i * .8 + q * 2.1 + sg)
            for x in np.arange(42, 92, 1.5): c.disc(128 + sg * x, 189 + o, 3.4 * k * u * (1 - abs(x - 67) / 32) + .6, 3, 2); c.disc(128 + sg * x, 189.5 + o, 2 * k * u * (1 - abs(x - 67) / 32) + .5, 4, 1)
    if 330 <= t < 620:                                                                         # 입(123,100)에서 터지는 불
        k = (t - 330) / 290; 
        for a in (-.9, -.45, 0, .45): 
            for s in np.arange(.12, 1, .05): c.disc(125 + cos(a - .25) * 22 * s * (1.2 - k), 100 + o + sin(a - .25) * 22 * s, max(.7, 4 * (1 - s) * (1 - k * .5)), 3 if s > .5 else 5)
    motes(c, i, 34, 6, 36, 222, 90 + o, 186 + o, 7, 12, 5); return c.out()
def summon_impact(i):                                                                          # 바닥: 하얀 심지 → 금이 넓게 → 불 고리가 바깥으로 달림
    c = C2(320, 150); x, y = 160, 96; u = min(1, (i + 1) / 7); q = 1 - (1 - u) ** 2
    cracks(c, x, y, 122, max(1, 5 - max(0, i - 4) // 3), 5, 10, min(1, (i + 1.5) / 4), min(1, max(0, i - 7) / 8), 2.4) if i < 18 else None
    if i < 2: flash(c, x, y - 3, (22, 30)[i], i); 
    if i < 9: ring(c, x, y, 24 + 112 * q, 7 + 27 * q, (14, 30, 36, 34, 29, 23, 16, 10, 5)[i], (5, 6, 6, 5.5, 5, 4, 3.2, 2.4, 1.6)[i], (6, 6, 5, 5, 5, 4, 4, 3, 2)[i], i, 34, gap=.0 if i < 5 else .35)
    debris(c, x, y, i, 22, 15, 3, 25, 155, 2.7, .5, 11); return c.out()
def charge_stop(i):                                                                            # 급정거: 발 앞으로 불물결이 밀려 나가 솟고, 돌이 앞으로 튐
    c = C2(300, 130); x, y = 110, 104; k = i
    if i < 13:                                                                                 # 미끄러진 자국
        for s in np.arange(-88, 34, 1.): q = (s + 88) / 122; H_ = 4 - i // 3 - (q < .4); H_ > 0 and [c.disc(x + s, y + d + .8 * sin(s * .5), 1.2 * q + .4, H_, .8) for d in (-3, 3)]
    if i < 10:
        fr = x + 26 + 74 * (1 - (1 - min(1, (i + 1) / 6)) ** 2); H_ = (18, 34, 44, 46, 40, 31, 22, 14, 8, 4)[i]
        for q in range(12): u = q / 11; tongue(c, fr - 58 * u - 3 * sin(q * 2 + i), y + 4 * sin(q * 2.2), max(2, H_ * (1 - u) ** .8 * (.8 + .25 * sin(q * 2.9 + i * 1.4))), (6.6 - 3.4 * u) * (1 if i < 6 else .7), (6, 6, 5, 5, 5, 4, 4, 3, 3, 2)[i] - (u > .6), .42 - .3 * u, q + i)
    if i < 2: flash(c, x + 28, y - 3, (16, 20)[i], i)
    debris(c, x + 34, y, i, 18, 15, 8, 18, 85, 2.5, .6, 11); return c.out()
def knock(i):                                                                                  # 무릎이 꺾임: 무거운 몸이 내려앉으며 바닥이 갈라지고 양옆으로 불똥
    c = C2(280, 110); x, y = 140, 88
    if i < 17: cracks(c, x, y, 92, max(1, 4 - max(0, i - 3) // 3), 12, 8, min(1, (i + 1.5) / 3), min(1, max(0, i - 5) / 8), 2.1)
    if i < 8:
        q = 1 - (1 - min(1, (i + 1) / 6)) ** 2
        for sg in (-1, 1):
            for k in range(8): tongue(c, x + sg * (30 + 62 * q - k * 5), y + 3 * sin(k * 2), max(1.5, (12, 23, 26, 22, 17, 11, 7, 3)[i] * (1 - k / 10) * (.8 + .25 * sin(k * 2.7 + i))), (4.8 - k * .35) * (1 if i < 5 else .65), (5, 5, 5, 4, 4, 3, 3, 2)[i], sg * .4, k + i)
    debris(c, x - 30, y, i, 9, 12, 5, 75, 160, 2.6, .65, 10); debris(c, x + 30, y, i, 9, 12, 6, 20, 105, 2.6, .65, 10); return c.out()
def shock(c, x, y, R, T, hot, k):                                                              # 공중 불 고리: 이어진 띠, 바깥은 불길처럼 갈라지고 안쪽은 구멍이 나며 식음
    dx, dy = c.X - x, (c.Y - y) / .88; d = np.hypot(dx, dy); a = np.arctan2(dy, dx) + (d - R) * .006; up = dy < 26 + 10 * np.sin(a * 5)
    cusp = lambda f, p: 1 - np.abs(np.sin(a * f + p)); out = R + T * (.16 + .62 * cusp(7, k * .16 + .5) ** 1.7 + .34 * cusp(12.5, 1.1 - k * .22) ** 1.5)
    inn = R - T * (.34 + .3 * np.sin(a * 6 + 1 + k * .2) + .2 * np.sin(a * 13 - k * .3)); u = (d - inn) / np.maximum(out - inn, 1)       # 0 안쪽 → 1 바깥 끝
    e = 1 - np.abs(u - .4) / np.where(u > .4, .6, .4); e = e - max(0, k - 3) * .085 * (1 + np.sin(a * 9 + 2) + .7 * np.sin(a * 17 + d * .12))
    for lv, th in ((hot - 3, 0), (hot - 2, .2), (hot - 1, .46), (hot, .74)): m = up & (u > 0) & (u < 1) & (e > th); c.g[m] = np.maximum(c.g[m], max(1, lv))
def awaken(i):                                                                                 # 각성: 0.45초 빨아들임 → 하얗게 터짐 → 불 고리와 불기둥이 화면 끝까지 → 금과 재가 남음
    c = C2(420, 270); x, y = 210, 236; R = np.random.default_rng(1)
    if i < 9:
        u = (i + 1) / 9; cracks(c, x, y, 60 + 40 * u, 2 + int(3 * u), 21, 10, u, 0, 1.6 + u)
        for k in range(70):
            p = (R.random() + u * 1.3) % 1; a = R.uniform(-pi, .12 * pi) if R.random() < .85 else R.uniform(0, pi); d = 200 * (1 - p) ** 1.3 + 14; q = 4 if p > .5 else 2
            for s in range(6): c.disc(x + cos(a + p * .7) * (d + s * 3), y - 60 + sin(a + p * .7) * (d + s * 3) * .72, max(.6, 1.9 * p + .4 - s * .25), max(1, q - s // 2))
        r = 10 + 16 * u; [c.disc(x + cos(k) * r, y - 62 + sin(k) * r * 1.2, r * .6, 2 + (k % 2)) for k in range(7)]; c.disc(x, y - 62, r * .8, 4); c.disc(x, y - 62, r * .5, 5 + (i > 6))
        return c.out()
    k = i - 9; q = 1 - (1 - min(1, (k + 1) / 9)) ** 2
    if k < 22: cracks(c, x, y, 196, max(1, 5 - max(0, k - 7) // 4), 21, 13, min(1, (k + 2) / 5), min(1, max(0, k - 10) / 10), 3.2)
    if k < 2:                                                                                  # 화면을 채우는 하얀 한 방(0.1초)
        flash(c, x, y - 64, (74, 96)[k], k)
    if k < 11:                                                                                 # 바닥 불 고리(앞뒤로 큼) + 공중 불 고리
        ring(c, x, y, 40 + 168 * q, 9 + 22 * q, (40, 58, 62, 58, 50, 42, 34, 25, 17, 10, 5)[k], (8, 9, 8.5, 8, 7, 6, 5, 4, 3.2, 2.4, 1.6)[k], (6, 6, 5, 5, 4, 4, 4, 3, 3, 2, 2)[k], k, 40, gap=0 if k < 6 else .4)
        shock(c, x, y - 50, 58 + 142 * q, (30, 40, 42, 38, 33, 27, 21, 16, 12, 8, 5)[k], (6, 6, 5, 5, 5, 4, 4, 3, 3, 2, 2)[k], k)
    if 1 < k < 14: [tongue(c, x + dx, y, max(4, H_ * (1, 1, 1, .98, .94, .88, .8, .7, .6, .48, .36, .26, .18, .1)[k] * (.86 + .16 * sin(k * 1.8 + dx))), 9 * (1 - k * .05), (6 if k < 3 else 5 if k < 7 else 4), .1 * (1 if dx > 0 else -1), k * .9 + dx) for dx, H_ in ((-122, 60), (-96, 112), (-68, 168), (66, 160), (92, 122), (120, 66))]    # 몸 양옆 불기둥
    debris(c, x, y - 30, k, 44, 26, 17, 10, 170, 3, .45, 16); motes(c, k - 3, 60, 13, 20, 400, 90, 232, 6, 20, 5); return c.out()
SPEC = {'demon_cast': (cast, 22, FT, '원거리 몸 ranged_body_fx, 앞'), 'demon_summon_body': (summon_body, 22, (128, 218), 'summon_body_fx, 앞'), 'demon_summon_impact': (summon_impact, 20, (160, 96), 'summon_impact_fx, 바닥'),
        'demon_charge_stop': (charge_stop, 15, (110, 104), 'charge_stop_fx, 뒤'), 'demon_knock': (knock, 18, (140, 88), 'down_fx, 뒤'), 'demon_awaken_burst': (awaken, 38, (210, 236), 'phase2_fx, 뒤')}
if __name__ == '__main__':
    W = sys.argv[1:] or list(SPEC); im = lambda p: Image.open(p).convert('RGBA')
    for n in W: f, k, o, _ = SPEC[n]; F = [f(i) for i in range(k)]; save(n, F + [np.zeros_like(F[0])], [50] * (k + 1), o, note=n)
    B = {'demon_cast': ('ranged', [67, 75, 83, 75, 67, 67, 100, 83], 0, (4, 9, 13, 14, 16, 18)), 'demon_summon_body': ('summon', [120, 110, 110, 160, 120], 0, (3, 6, 8, 11, 15, 18)), 'demon_summon_impact': ('summon', [120, 110, 110, 160, 120], 340, (0, 1, 3, 5, 8, 13)),
         'demon_charge_stop': ('charge', [9999], 0, (0, 1, 3, 5, 7, 11)), 'demon_knock': ('knockdown', [90, 460], 0, (0, 1, 3, 5, 8, 12)), 'demon_awaken_burst': ('awaken', [150, 150, 150, 200, 300, 300, 200, 150], 0, (8, 9, 11, 13, 16, 19))}
    S = Image.new('RGB', (6 * 422, 6 * 272)); y = 0
    for n in SPEC:
        a, ms, t0, K = B[n]; o = SPEC[n][2]; d = (N if a == 'knockdown' else E) + a
        for q, k in enumerate(K):
            b = im(f'{d}/f{min(int(np.searchsorted(np.cumsum(ms), k * 50 + t0, "right")), len(ms) - 1):02d}.png'); f = im(f'{HERE}/fx/{n}/f{k:02d}.png'); c = Image.new('RGBA', (420, 270), (52, 44, 48, 255)); X, Y = 210, 236; ox = 42 if n == 'demon_summon_impact' else 0
            for z, (ax, ay) in (((b, FT), (f, o)) if SPEC[n][3].endswith('앞') else ((f, (o[0] - 0 * ox, o[1])), (b, FT))): s = Image.new('RGBA', c.size); s.paste(z, (X - ax, Y - ay)); c.alpha_composite(s)
            S.paste(c, (q * 422, y))
        y += 272
    S.save(f'{HERE}/sheet.png')
