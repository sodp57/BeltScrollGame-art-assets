"""헬 하운드 등의 불 8장: 새 대기 장과 1:1, 장마다 그 몸의 등 윤곽에 붙음(생성 0). usage: python back_fire.py [move]  (move = 걷기 8장, 더 뒤로 누움)"""
import json, os, sys
import numpy as np
from math import sin, cos, pi
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../review_1230_enemy_fx2/src')
h = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
PAL = [h(c) for c in ('#2a0d18', '#7a1a10', '#c83a10', '#f07a1c', '#ffb840', '#fff0b4')]               # 돌진 불(fx2.py FIRE)과 같은 색
J = json.load(open(HERE + '/frames/idle_new.json', encoding='utf8')); MS = J['ms']; N = 8; W, H = 256, 160
MOVE = 'move' in sys.argv; NAME = 'hound_fire_move_fx' if MOVE else 'hound_fire_idle_fx'; LEAN = .95 if MOVE else .5
if MOVE: MS = [100] * 8
SRC = 'C:/GameDev/BeltScrollGame/art_preview/enemy_v2/hell_hound/move' if MOVE else HERE + '/frames/idle_new'
BODY = [np.array(Image.open(f'{SRC}/f{i:02d}.png').convert('RGBA')) for i in range(N)]
X0, X1 = 83, 137                                                                                      # 꼬리 앞 ~ 목덜미
def back(i):                                                                                          # 가시를 뺀 등살 선(가시 사이의 낮은 곳을 이음)
    on = BODY[i][..., 3] > 0; top = np.array([np.nonzero(on[:, x])[0][0] if on[:, x].any() else 159 for x in range(W)], float)
    low = np.array([top[max(0, x - 4):x + 5].max() if x > 98 else top[x] for x in range(W)]); return np.convolve(np.pad(low, 3, 'edge'), np.ones(7) / 7, 'valid')
def frame(i):
    p = 2 * pi * i / N; b = back(i); g = np.zeros((H, W), int); body = BODY[i]; on = body[..., 3] > 0
    def height(x):                                                                                    # 불길 높이: 목덜미가 높고 꼬리로 갈수록 낮음, 마루가 뒤로 흘러감
        if x < X0 or x > X1: return 0
        e = min(1, (x - X0) / 19) ** 1.1 * min(1, (X1 - x) / 7) ** .6 * (.62 + .38 * (x - X0) / (X1 - X0))
        a = 1 - abs(sin((x * .235 + p) / 1 * .5 + .4)); q = 1 - abs(sin(x * .21 + p * .5 + 1.9))
        return e * (7 + 15 * a ** 1.5 + 9 * q ** 1.6 + 1.6 * sin(p * 2 + x * .5))
    for y in range(40, 112):
        for x in range(30, 145):
            xr = x; v = 0
            for _ in range(3): v = b[min(W - 1, max(0, int(round(xr))))] + 1.5 - y; vv = max(0, v); xr = x + LEAN * vv + .018 * vv * vv + 1.3 * sin(vv / 4.2 - p * 2 + x * .05) * min(1, vv / 6)
            hh = height(xr)
            if v < -1 or hh <= 1.5: continue
            u = max(0, v) / hh
            if u < 1: g[y, x] = 5 if u < .16 and hh > 15 else 4 if u < .42 else 3 if u < .7 else 2 if u < .9 else 1
    Y, X = np.mgrid[0:H, 0:W]
    def disc(x, y, r, c): m = (X - x) ** 2 + (Y - y) ** 2 < r * r; g[m] = np.maximum(g[m], c)
    for k, (x, f) in enumerate(((126, 0), (113, .37), (101, .7), (120, .55))):                        # 끝에서 떨어져 뒤로 날리며 작아지는 불 조각
        t = (i / N + f) % 1; s = b[x] - (14 if MOVE else 17) - (8 if MOVE else 13) * t; xx = x - 13 - (12 if MOVE else 0) - (24 if MOVE else 15) * t - 2 * sin(t * 6 + k); r = 1.9 * (1 - t) ** .8 + .3
        if t < .85:
            for q in np.linspace(0, 1, 9): disc(xx - 8 * q * (1 - t * .6), s - 4.5 * q * (1 - t * .6) + 1.2 * sin(q * 3), max(.7, r * (1 - q) ** .8), (3 if t < .3 else 2 if t < .6 else 1) - (q > .6 and t < .6))
    a = np.zeros((H, W, 4), np.uint8)
    spike = on & (body[..., 0].astype(int) > 85) & (body[..., 2] > 60)                               # 목덜미 큰 가시만 불 앞에 남김(작은 가시는 불에 묻힘)
    spike[:, :129] = False; g[spike] = 0
    for c in range(1, 6): a[g == c] = (*PAL[c], 255)
    f = g > 0; z = np.pad(f, 1); rim = (z[:-2, 1:-1] | z[2:, 1:-1] | z[1:-1, :-2] | z[1:-1, 2:]) & ~f & ~on; a[rim] = (*PAL[0], 255)
    for k in range(6):                                                                                # 불티: 테두리 없는 1~2칸
        t = (i / N + k * .39) % 1; x = int(128 - k * 7 - (44 if MOVE else 26) * t); y = int(b[128 - k * 7] - 14 - (16 if MOVE else 26) * t + 2 * sin(k + t * 7)); c = 4 if t < .4 else 3 if t < .7 else 2
        a[y, x] = (*PAL[c], 255)
        if t < .5: a[y, x + 1] = (*PAL[c], 255)
    return a, b
if __name__ == '__main__':
    F = []; gaps = []; os.makedirs(f'{HERE}/fx/{NAME}', exist_ok=True); TAG = '/walk_fire' if MOVE else '/back_fire'
    for i in range(N):
        a, b = frame(i); F.append(a); Image.fromarray(a).save(f'{HERE}/fx/{NAME}/f{i:02d}.png')
        fire = a[..., 3] > 0; on = BODY[i][..., 3] > 0; cols = [x for x in range(X0 + 4, X1 - 3)]
        gaps.append(sum(not (fire | on)[int(b[x]) - 3:int(b[x]) + 2, x].all() for x in cols))
        print(i, 'fire px', fire.sum(), 'on body', (fire & on).sum(), 'gap cols', gaps[-1], 'bbox', Image.fromarray(a).getbbox())
    json.dump({'animation': NAME, 'fps': 60, 'speed_fps': 60.0, 'loop': True, 'durations': [round(m * .06, 2) for m in MS], 'duration_ms': sum(MS), 'frame_size': [W, H], 'origin': 'feet', 'origin_in_frame': [128, 148], 'recipe': 'back_fire.py', 'note': 'one frame per body frame; idle_fx_offset (0,0)'}, open(f'{HERE}/fx/{NAME}/timing.json', 'w', encoding='utf8'), indent=1)
    B = 'C:/GameDev/BeltScrollGame/art_preview/'; box = (50, 28, 176, 156); ft = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 20)
    bg = Image.open(B + 'maps/stage6/s6_den_bg.png').convert('RGBA'); bg = bg.crop((60, bg.height - 128 - 4, 186, bg.height - 4))
    def comp(*L):
        im = bg.copy()
        for l in L: im.alpha_composite(l.crop(box))
        return im.resize((378, 384), 0)
    I = Image.fromarray; new = [comp(I(BODY[i]), I(F[i])) for i in range(N)]
    of = [Image.open(f'{B}vfx/hound_fire_idle_fx/f{i:02d}.png').convert('RGBA') for i in range(8)]
    import glob; ob = [Image.open(p).convert('RGBA') for p in sorted(glob.glob(B + 'enemy_v2/hell_hound/idle/f*.png'))]; print('old idle', len(ob))
    S = Image.new('RGB', (378 * 4, 384 * 2))
    for i, m in enumerate(new): S.paste(m.convert('RGB'), (378 * (i % 4), 384 * (i // 4)))
    S.save(HERE + TAG + '_sheet.png')
    if MOVE: ob = [I(b) for b in BODY]; of = [Image.new('RGBA', (W, H))] * 8                         # 지금은 걸을 때 불이 없음
    G = []; e = np.cumsum(MS)                                                                         # 왼쪽 지금 / 오른쪽 새것, 장당 0.05초
    for t in range(0, 2 * sum(MS), 50):
        k = int(np.searchsorted(e, t % sum(MS), 'right')); q = Image.new('RGB', (776, 420), (24, 22, 28)); d = ImageDraw.Draw(q)
        q.paste(comp(ob[t * (10 if MOVE else 6) // 1000 % len(ob)], of[t // 100 % 8]).convert('RGB'), (0, 36)); q.paste(new[k].convert('RGB'), (398, 36)); d.text((8, 4), '지금', font=ft, fill='white'); d.text((406, 4), '걷기 + 새 불' if MOVE else '새 대기 + 새 불', font=ft, fill='white'); G.append(q)
    G[0].save(HERE + TAG + '_compare.gif', save_all=True, append_images=G[1:], duration=50, loop=0)
