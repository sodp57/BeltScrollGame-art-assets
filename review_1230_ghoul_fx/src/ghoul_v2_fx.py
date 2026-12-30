"""구울·유령 새 몸 궤적(QA 54, 생성 0). ghoul_claw_se(claw 8장) / ghoul_slam_se(slam, 제 시계 15장) / wraith_claw_se(attack 13장)
usage: python ghoul_v2_fx.py   → ../bone, ../sewage 에 렌더. 고른 색 폴더를 fx_install.py로 설치"""
import os, json, math
import numpy as np
from PIL import Image
A = 'C:/GameDev/BeltScrollGame-art-assets/'; HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'; W, H, FEET = 192, 160, (96, 148)
RIM, DARK, MID, LIGHT, FOAM = (26, 30, 24), (52, 74, 48), (84, 112, 62), (140, 160, 88), (200, 208, 138)     # 구울 오수 색
PAL = {'bone': ((250, 246, 226), (214, 202, 160), (150, 128, 92), (66, 44, 38)), 'sewage': ((226, 232, 176), (156, 176, 96), (92, 122, 66), (34, 44, 30))}
CLAW = [90, 100, 330, 50, 120, 170, 130, 130]                                   # ms, 아트 README
SLAM = [120, 230, 80, 70, 50, 90, 260, 140, 130, 130, 130, 120]                 # ms, 아트 확정(12/30). f05 시작 = 0.55초 = 판정
WR = json.load(open(A + 'review_1229_wraith/src/ticks.json'))['attack']
body = lambda d, k: np.array(Image.open(f'{A}{d}/f{k:02d}.png').convert('RGBA'))[..., 3] > 0
new = lambda: np.zeros((H, W, 4), np.uint8)
YY, XX = np.mgrid[0:H, 0:W]

def rim(a, col):
    on = a[..., 3] > 0; z = np.pad(on, 1); nb = z[:-2, 1:-1] | z[2:, 1:-1] | z[1:-1, :-2] | z[1:-1, 2:]; a[nb & ~on] = (*col, 255); return a
def despeck(a, n):
    on = a[..., 3] > 0; seen = np.zeros_like(on)
    for y, x in zip(*np.nonzero(on)):
        if seen[y, x]: continue
        st = [(y, x)]; seen[y, x] = 1; c = []
        while st:
            p = st.pop(); c.append(p)
            for q in ((p[0] + i, p[1] + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                if 0 <= q[0] < H and 0 <= q[1] < W and on[q] and not seen[q]: seen[q] = 1; st.append(q)
        if len(c) < n:
            for p in c: a[p] = 0
    return a

# 할퀴기: 어깨를 축으로 손톱 끝이 지난 자리 세 줄. (장) -> 꼬리 각, 앞 각, 두께, 흐려짐
SH = (107, 104)
def claws(a0, a1, th, pal, fade):
    a = new(); ang = np.degrees(np.arctan2(YY - SH[1], XX - SH[0])); r = np.hypot(XX - SH[0], YY - SH[1])
    for R0, lag, k in ((46.5, 0, 1.), (40, 5, .85), (33.5, 11, .7)):                       # 바깥 손톱이 가장 길고 먼저
        b0, b1 = a0 + lag, a1 - lag * .5; s = np.clip((ang - b0) / (b1 - b0), 0, 1); t = th * k * (np.sin(math.pi * s) ** .7 if fade else np.minimum(s ** .8 * 1.15, 1) * np.where(s > .93, .7, 1))
        d = R0 - r; m = (ang >= b0) & (ang <= b1) & (d >= 0) & (d < np.maximum(t, .55 * (s > .12)))
        e = d / np.maximum(t, 1); c = np.where(e < .4, 0, np.where(e < .75, 1, 2)); c = np.where(s < .3, 2, np.where(s < .55, np.maximum(c, 1), c))
        if fade: c = np.maximum(c, np.where((s > .35) & (s < .8), 1, 2))
        for q in range(3): a[m & (c == q)] = (*pal[q], 255)
    return rim(a, pal[3])
def ghoul_claw(pal):
    F = []
    for k in range(8):
        a = new()
        if k == 3: a = claws(-150, -82, 2.2, pal, True)
        if k == 4: a = claws(-84, 17, 5.2, pal, False)
        if k == 5: a = claws(-22, 40, 2.4, pal, True)
        a[body('review_1229_ghoul_moves/frames/claw', k)] = 0; F.append(despeck(a, 7))
    return F

# 박치기: 공중에서 짧은 바람 줄, 배가 닿으면 오수가 튐
# 높이는 엎드린 어깨(바닥에서 22칸) 아래, 큰 것은 x 142 안, 작은 방울만 x 149까지. 몸 위에는 안 그림
G = 3.4
def drop(x0, x1, top, r, dl): vy = math.sqrt(2 * G * top); return (x0, (x1 - x0) / (2 * vy / G), vy, r, dl)
DR = [drop(136, 138, 18, 2.2, .5), drop(131, 131, 18, 1.6, 1.5), drop(141, 144, 14, 1.4, 1.2), drop(143, 148, 8, 1.2, .2),   # 앞: 서로 4px 넘게 띄움(붙으면 덩굴처럼 보임)
      drop(91, 88, 18, 2.0, .6), drop(98, 97, 18, 1.5, 1.6), drop(85, 79, 13, 1.3, 1.0)]
def splash(i, n=10):
    a = new(); g = np.zeros((H, W), int); fy = 148; cy = fy + 2
    grow = 1 - (1 - min(1, (i + 1.4) / 4.5)) ** 2; dry = max(0, i - 5) / (n - 5)
    cx = 111; rx = 16 + 12 * grow; ry = 3 + 2.6 * grow; ang = np.arctan2((YY - cy) * 4.5, XX - cx)
    q = np.hypot((XX - cx) / rx, (YY - cy) / ry) / (1 + .06 * np.sin(ang * 6 + 1) + .05 * np.sin(ang * 11)); q = q + dry * (.55 + .45 * np.sin(XX * .55 + YY * 1.7))
    sheet = q < 1; g[sheet] = 2; g[sheet & (q < .62)] = 1; g[sheet & (q > .78) & ((XX // 4 + i) % 5 < 2)] = 3
    hh = [.45, .85, 1, .8, .5, .2, 0, 0, 0, 0][i]
    if hh:                                                                    # 웅덩이 가장자리를 따라 이어진 둥근 물마루: 가운데는 낮고(몸 아래) 앞 끝이 가장 높음
        for x in range(round(cx - rx), min(round(cx + rx), 140) + 1):
            u = (x - cx) / rx; yb = cy + (ry - 1) * math.sqrt(max(0, 1 - u * u)); top = 5 + (17 * max(0, (u - .5) / .5) ** 1.1 if u > 0 else 8 * max(0, (-u - .55) / .45))
            end = math.sqrt(max(0, 1 - max(0, (abs(u) - .86) / .16) ** 2)); bump = .5 + .5 * abs(math.sin(math.pi * (x + i * 1.2) / 6.5)) ** .8
            h = round(hh * top * bump * end); b0 = round(yb)
            if h < 1: continue
            g[b0 - h:b0 + 1, x] = 2; g[b0 - h, x] = 4
            if h > 2: g[b0 - h + 1, x] = 3
            if h > 8: g[b0 - h // 3:b0 + 1, x] = 1
    for x0, vx, vy, r, dl in DR:
        e = i + .5 - dl
        if e <= 0: continue
        x, y = x0 + vx * e, fy - vy * e + G * e * e / 2
        if y > fy + 1: continue
        m = np.hypot(XX - x, YY - y) < r; g[m] = 2; g[np.hypot(XX - x + .5, YY - y + .6) < r * .5] = 4 if i < 6 else 3
    for q_, c in ((1, DARK), (2, MID), (3, LIGHT), (4, FOAM)): a[g == q_] = (*c, 255)
    return rim(a, RIM)

def ghoul_slam(pal):
    F = [new(), new()]
    for k, L in ((3, ((52, 97, 14, 2), (38, 108, 18, 1), (56, 89, 9, 1))), (4, ((44, 106, 18, 2), (34, 118, 20, 1), (54, 97, 12, 1), (50, 130, 10, 1)))):  # 뒤로 남는 바람 줄
        a = new()
        for x, y, l, th in L:
            for j in range(l):
                yy = y - round(j * .0) ; s = j / l
                for d in range(th if .25 < s < .9 else 1): a[yy + d, x + j] = (*pal[2 if s < .4 else 1], 255)
        a[body('review_1229_ghoul_moves/frames/slam', k)] = 0; F.append(a)
    for i in range(10):
        a = splash(i); b = body('review_1229_ghoul_moves/frames/slam', 5 if i * 50 < SLAM[5] else 6 if i * 50 < SLAM[5] + SLAM[6] else 7); a[b] = 0; F.append(despeck(a, 4))
    return F + [new()]
def slam_ticks():
    c = np.cumsum([0] + SLAM) * 60 / 1000; r = [round(c[2]), round(c[3]) - round(c[2]), round(c[4]) - round(c[3]), round(c[5]) - round(c[4])] + [3] * 10 + [4]; return r

def wraith():
    O = [np.array(Image.open(f'C:/GameDev/BeltScrollGame/art_preview/vfx/wraith_claw_se/f{k:02d}.png').convert('RGBA')) for k in range(8)]
    F = [new() for _ in range(13)]
    for k, (o, dx) in {7: (4, 0), 8: (4, 2), 9: (5, 1), 10: (6, 0), 11: (6, 0)}.items():
        a = np.roll(O[o], dx, 1)
        if k == 11: on = np.pad(a[..., 3] > 0, 1); a[~(on[2:, 1:-1] & on[:-2, 1:-1] & on[1:-1, 2:] & on[1:-1, :-2])] = 0
        if k > 7: a[body('review_1229_wraith/frames/attack', k)] = 0
        F[k] = despeck(a, 4) if k > 7 else a
    print('유령 f07 = 옛 f04:', int((F[7] != O[4]).any(-1).sum()), '화소 다름'); return F

def save(out, n, F, ticks, note):
    d = f'{out}/{n}'; os.makedirs(d, exist_ok=True); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; assert len(F) == len(ticks), (n, len(F), len(ticks))
    px = [int((f[..., 3] > 0).sum()) for f in F]
    for k, f in enumerate(F): Image.fromarray(f).save(f'{d}/f{k:02d}.png')
    json.dump({'animation': n, 'fps': 60, 'speed_fps': 60.0, 'loop': False, 'durations': ticks, 'duration_ms': round(sum(ticks) * 1000 / 60, 1), 'frame_size': [W, H], 'origin': 'feet', 'origin_in_frame': list(FEET),
               'frame_centre_from_origin_east': [0., -68.], 'biggest_frame': int(np.argmax(px)), 'opaque_px': px, 'scale': 3, 'facing': 'east; flip_h with the body', 'layer': 'front', 'recipe': 'tools/ghoul_v2_fx.py', 'note': note}, open(d + '/timing.json', 'w', encoding='utf-8'), indent=1)
    for k, f in enumerate(F):
        if px[k]: y, x = np.nonzero(f[..., 3]); print(' ', n, k, 'x', x.min(), x.max(), 'y', y.min(), y.max(), px[k])
if __name__ == '__main__':
    for p, pal in PAL.items():
        o = f'{HERE}/{p}'; save(o, 'ghoul_claw_se', ghoul_claw(pal), [round(m * .06) for m in CLAW], 'SYNCED to ghoul claw (8 frames)')
        save(o, 'ghoul_slam_se', ghoul_slam(pal), slam_ticks(), 'ghoul body slam: own clock (15 frames, body has 12 -> follow_body stays off); splash starts at 0.55 s')
        save(o, 'wraith_claw_se', wraith(), WR, 'SYNCED to the new wraith attack (13 frames)')
    # 시트
    M = A + 'review_1229_ghoul_moves/frames/'; bg = Image.new('RGB', (1840, 1240), (74, 72, 80))
    def cell(b, f, x, y, box, z=3):
        i = Image.new('RGBA', (W, H), (74, 72, 80, 255)); i.alpha_composite(Image.open(b).convert('RGBA')); i.alpha_composite(Image.fromarray(f)); i = i.crop(box); bg.paste(i.resize((i.width * z, i.height * z), 0).convert('RGB'), (x, y))
    for r, p in enumerate(PAL):
        F = ghoul_claw(PAL[p])
        for j, k in enumerate((3, 4, 5)): cell(f'{M}claw/f{k:02d}.png', F[k], j * 330 + r * 0, r * 330, (56, 50, 164, 158))
    F = ghoul_slam(PAL['bone'])
    for j, (k, b) in enumerate(((2, 3), (3, 4), (4, 5), (5, 5), (6, 6), (7, 6), (8, 6), (10, 6), (12, 6))): cell(f'{M}slam/f{b:02d}.png', F[k], 1000 + (j % 3) * 280, (j // 3) * 210, (56, 90, 194, 156), 2)
    F = wraith()
    for j, k in enumerate((7, 8, 9, 10, 11)): cell(A + f'review_1229_wraith/frames/attack/f{k:02d}.png', F[k], j * 330, 680, (80, 50, 188, 158))
    bg.save('C:/temp/lavafx/gh.png')
