"""심연 이펙트 강화 시안 3차(생성 0): 1페이즈. 2페이즈보다 한 단계 약하게 = 검붉은 색, 하얀 심지 한 장, 크기 절반쯤, 돌 파편 위주.
지금 궤적(dk5_*)은 그대로 두고 닿는 순간만 더함. usage: python power3.py [이름...] → ../fx, ../sheet3.png"""
import sys; sys.dont_write_bytecode = True
import power2; from power2 import *
CR = [h(c) for c in ('#1a0814', '#5a0f1c', '#9c1c28', '#d93a2a', '#ff7f45', '#ffd2a4', '#fff6ec')]       # 검붉은 색(지금 도끼 궤적·탄과 같은 계열)
def out(c): return over(c.rk.img(ROCK), c.img(CR))
B1 = 'C:/GameDev/BeltScrollGame/art_preview/enemy_v2/boss_tall_v5/'; F1 = (96, 188)
MSB = {'attack': [200, 100, 100, 110, 260, 80, 60, 70, 120, 160, 90, 90, 120], 'sweep': [200, 90, 90, 120, 140, 80, 60, 60, 90, 180, 110, 120, 90, 90, 120], 'leap': [100, 90, 160, 80, 90, 90, 100, 100, 60, 55, 50, 80, 260, 120, 130, 90, 90, 120], 'charge': [160, 70, 70, 70, 70, 120, 100, 100, 120, 90, 90, 120], 'ranged_attack': [100, 90, 80, 100, 110, 130, 70, 80, 200, 110, 120, 90, 90, 120], 'summon': [100, 90, 110, 120, 110, 150, 150, 80, 60, 220, 120, 110, 120, 90, 90, 120]}
def load(n): d = V + n; t = json.load(open(d + '/timing.json', encoding='utf8')); F = [np.array(Image.open(f'{d}/{f}').convert('RGBA')) for f in sorted(os.listdir(d)) if f.endswith('.png')]; return F, [x / t.get('speed_fps', t['fps']) * 1000 for x in t['durations']], t['origin_in_frame']
def merge(name, w, hh, o, fn, t0, n, under=False, step=50):                                    # 지금 이펙트(제 시계) 위에 새 장을 t0ms부터 얹음
    F, ms, oo = load(name); e = np.cumsum(ms); cut = sorted({0, *(round(x) for x in e), *(t0 + step * k for k in range(n + 1))}); G, M = [], []
    for a, b in zip(cut, cut[1:]):
        if b - a < 8: M and M.__setitem__(-1, M[-1] + b - a); continue
        k = int(np.searchsorted(e, a + 1, 'right')); base = pad2(F[k], w, hh, o[0] - oo[0], o[1] - oo[1]) if k < len(F) else np.zeros((hh, w, 4), np.uint8); i = (a - t0) // step
        if 0 <= i < n: N_ = fn(int(i)); base = over(N_, base) if under else over(base, N_)
        G.append(base); M.append(b - a)
    return G + [np.zeros_like(G[0])], M + [50]
def pad2(a, w, hh, ox, oy): o = np.zeros((hh + 400, w + 400, 4), np.uint8); o[oy + 200:oy + 200 + a.shape[0], ox + 200:ox + 200 + a.shape[1]] = a; return o[200:200 + hh, 200:200 + w]
OA = (120, 204)
def hit_ground(i):                                                                             # 공격: 도끼가 바닥에 닿는 장(0.98초). 판정 앞끝 = 발에서 65px, 닿는 곳 = 50px
    c = C2(270, 230); x, y = OA[0] + 48, OA[1] + 1
    if i < 10: cracks(c, x, y, 46, max(1, 4 - i // 3), 14, 8, min(1, (i + 1) / 3), max(0, i - 5) / 6, 1.8); below(c, y - 4)
    if i < 7: wall(c, x - 26, x + 15, y + 2, (20, 38, 42, 34, 23, 13, 6)[i], (6, 5, 4, 4, 3, 3, 2)[i], i * .8, .1, .3, .35, None, 3)
    if i < 1: flash(c, x - 3, y - 5, 12, i)
    slabs(c, x - 2, y + 2, i, 4, 18, 8); debris(c, x, y, i, 20, 13, 11, 25, 150, 2.4, .7, 10); return out(c)
def sweep_sparks(i):                                                                           # 휩쓸기: 날 앞끝(판정 0.84초)에서 불똥과 찢긴 불이 쓸려 나감. 판정 앞끝 = 발에서 80px
    c = C2(270, 230); X = OA[0] + (44, 58, 71, 75, 77, 72, 60)[min(i, 6)]; Y = OA[1] - (51, 44, 37, 32, 28, 20, 12)[min(i, 6)]
    if i < 5: jet(c, X + 4, Y, pi + (.95, .5, .1, -.15, -.3)[i], (30, 40, 38, 28, 18)[i], 5.5, (5, 4, 4, 3, 2)[i], i, (0, 0, .15, .4, .6)[i])
    if i == 2: flash(c, X, Y, 7, i)
    debris(c, X, Y + 4, i - 2, 18, 13, 12, -10, 60, 1.7, .25, 9); debris(c, X, OA[1], i - 3, 8, 9, 15, 20, 80, 2.2, .9, 9); return out(c)
def leap_hit(i):                                                                               # 도약 내려찍기 바닥(몸 뒤). 기준 = 발에서 (41,5). 판정 = 닿은 곳에서 -40~+6
    c = C2(300, 190); x, y = 150, 160
    if i < 16: cracks(c, x, y, 104, max(1, 5 - i // 3), 17, 11, min(1, (i + 1) / 4), max(0, i - 8) / 8, 2.6)
    if i < 9:
        H = (34, 74, 92, 84, 66, 46, 28, 14, 6)[i]; hot = (6, 5, 5, 4, 4, 3, 3, 2, 2)[i]; wall(c, x - 44, x + 9, y, H, hot, i * .75, .03, .2, .35, lambda s: 1.15, 4)
        for sg in (-1, 1): wall(c, x + min(sg * 6, sg * 48), x + max(sg * 6, sg * 48), y + 2, H * .36, max(1, min(3, hot - 2)), i * .8 + sg, sg * .3, .25, .35, None, 3)          # 판정 밖은 식은 낮은 불
    if i < 1: flash(c, x - 12, y - 9, 20, i)
    slabs(c, x, y + 3, i, 8, 46, 12); debris(c, x, y - 3, i, 32, 18, 7, 25, 155, 2.5, .7, 13); cool(c, x - 40, x + 7); return out(c)
def stop1(i):                                                                                  # 돌진 멈춤(몸 뒤): 낮은 불물결과 돌
    c = C2(230, 130); x, y = 90, 106
    if i < 9: cracks(c, x + 26, y, 44, max(1, 4 - i // 3), 31, 7, min(1, (i + 1) / 4), max(0, i - 5) / 5, 1.8); wall(c, x + 4, x + 62, y + 2, (14, 30, 42, 44, 36, 26, 16, 8, 4)[i], (6, 5, 4, 4, 4, 3, 3, 2, 2)[i], i * .85, .12, .24, .3, lambda s: .6 + .6 * s, 4)
    slabs(c, x + 40, y + 3, i, 5, 26, 5); debris(c, x + 32, y, i, 20, 14, 8, 30, 115, 2.4, .8, 11); return out(c)
def drag1(i, n=8):                                                                             # 돌진(몸 뒤 반복): 지금 것 밑에 검붉은 꼬리 세 갈래
    c = C2(260, 170); o = (175, 146); p = 2 * pi * i / n
    for k, (x, y, L, th) in enumerate(((12, -54, 74, 8), (4, -40, 104, 11), (0, -24, 86, 10))): jet(c, o[0] + x, o[1] + y, pi, L * (1 + .06 * sin(p + k)), th, 4, -p * 2 + k * 1.9)
    F, ms, oo = load('dk5_charge_drag'); return over(out(c), pad2(F[i], 260, 170, o[0] - oo[0], o[1] - oo[1]))
def cast1(i):                                                                                  # 원거리: 손에서 쏘는 순간(0.61초)만 크게. 손 = 발에서 (55,-53)
    c = C2(270, 230); x, y = OA[0] + 55, OA[1] - 53
    if i < 7: hot = (6, 5, 4, 4, 3, 2, 1)[i]; g = (.7, 1, 1, .9, .75, .6, .4)[i]; [jet(c, x, y, a, L * g, w * (1 - .08 * i), hot, i + k, (0, 0, .15, .35, .5, .65, .8)[i]) for k, (a, L, w) in enumerate(((0, 56, 9), (.42, 36, 6), (-.42, 36, 6), (pi - .6, 26, 5), (pi + .6, 26, 5)))]
    if i < 1: flash(c, x + 2, y, 13, i)
    debris(c, x, y, i, 12, 10, 9, -35, 70, 1.8, 0, 8); return out(c)
def summon1(i):                                                                                # 소환 주먹(0.94초, 몸 뒤): 금과 낮은 불. 기준 = 발에서 (42,2)
    c = C2(230, 120); x, y = 115, 96
    if i < 13: cracks(c, x, y, 78, max(1, 5 - i // 3), 6, 10, min(1, (i + 1) / 4), max(0, i - 7) / 7, 2.2)
    if i < 8: wall(c, x - 36, x + 36, y + 2, (18, 36, 42, 36, 27, 18, 10, 5)[i], (6, 5, 4, 4, 3, 3, 2, 2)[i], i * .8, 0, .25, .4, lambda s: 1.1 - .6 * np.abs(s - .5), 4)
    if i < 1: flash(c, x, y - 5, 13, i)
    slabs(c, x, y + 2, i, 5, 28, 3); debris(c, x, y, i, 18, 13, 5, 25, 155, 2.4, .7, 11); return out(c)
def pillar1(i):                                                                                # 소환 기둥(뒤 겹): 2페이즈보다 낮고 가늚. 판정 폭 = 140/3.5 = 40px
    c = C2(140, 170); x, y = 70, 150
    if i < 14: cracks(c, x, y, 54, max(1, 4 - i // 4), 27, 8, min(1, (i + 1) / 3), max(0, i - 7) / 7, 1.9)
    if i < 12:
        H = (24, 84, 122, 128, 130, 130, 128, 122, 124, 124, 124, 124)[i]; W_ = (11, 15, 17, 17, 17, 16.5, 16, 14, 10, 7, 4, 2)[i]; hot = (6, 5, 5, 4, 4, 4, 4, 4, 3, 3, 2, 2)[i]; lo = (0,) * 8 + (32, 62, 88, 106); lo = lo[i]; v = y - c.Y
        top = H - 20 * (1 - cusp((c.X - x) * .2 + i * .8) ** 1.3); cx = x + 2 * np.sin(v * .06 - i) * np.clip(v / 50, 0, 1); hw = W_ * (1.15 - .4 * np.clip(v / 130, 0, 1)) + 3 * cusp(v * .09 - i * 1.1 + np.sign(c.X - x)) ** 1.4 - 1
        m = (v > -3) & (v < top) & (v > lo + 9 * cusp(c.X * .2 + i) * (lo > 0) - 3) & (np.abs(c.X - cx) < hw); paint(c, m, (1 - np.abs(c.X - cx) / np.maximum(hw, .5)) * np.clip((top - v) / 24, .15, 1), hot, (-9, .2, .45, .72))
    if i < 1: flash(c, x, y - 5, 13, i)
    slabs(c, x, y + 3, i, 4, 24, 3); debris(c, x, y - 4, i, 16, 15, 4, 50, 130, 2.3, .6, 12); cool(c, x - 20, x + 20); return out(c)
def pillar1f(i):
    c = C2(100, 70); x, y = 50, 56
    if i < 9: wall(c, x - 19, x + 19, y - 2 + 5 * np.sqrt(np.clip(1 - ((c.X - x) / 20) ** 2, 0, 1)), (6, 11, 13, 12, 11, 10, 8, 5, 3)[i], (5, 5, 4, 4, 4, 3, 3, 2, 2)[i], i * .9, 0, .34, .45, None, 2)
    debris(c, x, y, i, 8, 8, 24, 25, 155, 1.8, .7, 9); return out(c)
S3 = {'abyss1_attack_se': (lambda: merge('dk5_attack_se_tall', 270, 230, OA, hit_ground, 980, 12), OA), 'abyss1_sweep_se': (lambda: merge('dk5_sweep_se_tall', 270, 230, OA, sweep_sparks, 740, 12), OA),
      'abyss1_leap_impact': (lambda: (run(leap_hit, 17), [50] * 18), (150, 160)), 'abyss1_charge_drag': (lambda: ([drag1(i) for i in range(8)], [35] * 8), (175, 146)), 'abyss1_charge_stop': (lambda: merge('dk5_charge_stop', 230, 130, (90, 106), stop1, 0, 12, True), (90, 106)),
      'abyss1_cast_se': (lambda: merge('dk5_cast_se', 270, 230, OA, cast1, 610, 9), OA), 'abyss1_summon_impact': (lambda: (run(summon1, 14), [50] * 15), (115, 96)), 'abyss1_pillar': (lambda: (run(pillar1, 15), [50] * 16), (70, 150)), 'abyss1_pillar_front': (lambda: (run(pillar1f, 11), [50] * 12), (50, 56))}
if __name__ == '__main__':
    W = sys.argv[1:] or list(S3); im = lambda p: Image.open(p).convert('RGBA'); CW, CH = 300, 230; S = Image.new('RGB', (6 * (CW + 2), len(W) * (CH + 2)))
    A = {'abyss1_attack_se': ('attack', 0, (0, 0), 1, (930, 985, 1040, 1090, 1190, 1340)), 'abyss1_sweep_se': ('sweep', 0, (0, 0), 1, (700, 730, 780, 830, 880, 980)), 'abyss1_leap_impact': ('leap', 975, (41, 5), 0, (980, 1030, 1080, 1130, 1230, 1430)), 'abyss1_charge_drag': ('charge', 0, (0, 0), 0, (170, 205, 240, 275, 310, 345)), 'abyss1_charge_stop': ('charge', 440, (0, 0), 0, (445, 495, 545, 645, 745, 845)),
         'abyss1_cast_se': ('ranged_attack', 0, (0, 0), 1, (500, 615, 665, 715, 765, 865)), 'abyss1_summon_impact': ('summon', 940, (42, 2), 0, (945, 995, 1045, 1095, 1245, 1445)), 'abyss1_pillar': (None, 0, (0, 0), 1, (5, 55, 155, 255, 405, 505)), 'abyss1_pillar_front': (None, 0, (0, 0), 1, (5, 55, 155, 255, 355, 455))}
    for r, n in enumerate(W):
        f, o = S3[n]; F, ms = f(); save(n, F, ms, o, n == 'abyss1_charge_drag', note=n); b, t0, off, fr, T = A[n]; e = np.cumsum(ms)
        for q, t in enumerate(T):
            c = Image.new('RGBA', (CW, CH), (60, 52, 58, 255)); k = int(np.searchsorted(e, (t - t0) % e[-1] if n == 'abyss1_charge_drag' else t - t0, 'right')); L = [(Image.fromarray(F[min(k, len(F) - 1)]), o, off)]
            if b: L.insert(0 if fr else 1, (im(f'{B1}{b}/f{int(np.searchsorted(np.cumsum(MSB[b]), t, "right")):02d}.png'), F1, (0, 0)))
            for z, a, d in L: s = Image.new('RGBA', c.size); s.paste(z, (150 + d[0] - a[0], 208 + d[1] - a[1])); c.alpha_composite(s)
            S.paste(c, (q * (CW + 2), r * (CH + 2)))
    S.save(f'{HERE}/sheet3.png'); print(S.size)
