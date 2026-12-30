"""심연 2페이즈 사망 재(demon_death를 대신함, 생성 0): 몸 그림에서 다음 장에 사라진 화소 자리에서 재 조각이 떨어져 나와 위로 날림
usage: python ash.py [abyss|hound] → ../fx/<이름>, ../sheet[_hound].png, ../<누구>_death.mp4"""
import sys, subprocess; sys.dont_write_bytecode = True
import fx2; from fx2 import *
from PIL import ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'; fx2.HERE = HERE
WHO = sys.argv[1] if len(sys.argv) > 1 else 'abyss'
NAME, SRC, H, FY, CFR, KL, KU, KR, NS, BGF, SH_ = {'abyss': ('demon_death', 'review_1230_demon_awake', 200, 188, 8, 1, 1, 1, 7, 's6_throne_bg', ''),
    'hound': ('hound_death', 'review_1230_hell_hound', 160, 148, 5, .66, .8, .85, 4, 's6_den_bg', '_hound')}[WHO]       # 하운드는 더 작고 짧게
A = f'C:/GameDev/BeltScrollGame-art-assets/{SRC}/frames/'; q = json.load(open(A + 'timing.json'))['dead']; MS = q if isinstance(q, list) else (q.get('ms') or q.get('durations_ms') or q.get('frame_ms'))
B = [np.array(Image.open(f'{A}dead/f{k:02d}.png').convert('RGBA')) for k in range(len(MS))]; T = np.cumsum([0] + list(MS)); N0 = next(k for k in range(3, len(B)) if (B[k - 1][..., 3] > 0).sum() - (B[k][..., 3] > 0).sum() > 300); print('시간', MS, '흩어짐 시작 장', N0, T[N0])
EMB = [h(c) for c in ('#ffb450', '#f07820', '#c03c16', '#742014', '#3a1a20')]; ASH = [h(c) for c in ('#5a3034', '#7c6a6c', '#5e5058', '#3c3038')]
P = []; R = np.random.default_rng(7)
for k in range(N0, len(B)):
    gone = (B[k - 1][..., 3] > 0) & ~(B[k][..., 3] > 0); ys, xs = np.nonzero(gone); cell = {}
    last = k == len(B) - 1; span = 180 if last else T[k + 1] - T[k]
    for y, x in zip(ys, xs): cell.setdefault((y // 7, x // 7), []).append((x, y))
    for (cy, cx), pt in sorted(cell.items()):                                                 # 사라진 7칸 묶음마다 조각 한둘: 고른 점무늬가 안 되게 크기·시각을 흩음
        for _ in range(1 + (len(pt) > 30 and R.random() < .55)):
            if len(pt) < 6 or R.random() < .12: continue
            x, y = pt[R.integers(len(pt))]; big = R.random() < .3
            fall = last and R.random() < .45; P.append(dict(fall=fall, t0=T[k] + R.uniform(0, .75) ** 1.3 * span, x=x, y=y, r=(R.uniform(2.1, 3.4) if big else R.uniform(.8, 1.7)) * KR, vx=R.uniform(4, 22), up=R.uniform(20, 48) * (.8 if big else 1) * KU, life=(R.uniform(480, 780) if last else R.uniform(650, 1250)) * KL, hot=(not big) and R.random() < .3, sh=R.random(4), s=R.uniform(0, 6.3)))
C0 = CFR                                                                                         # 용암빛이 식는 장(f08~f11): 금 사이에서 김과 작은 불씨
S = []
for k in range(C0, N0):
    b = B[k - 1].astype(int); glow = (b[..., 3] > 0) & (b[..., 0] > 190) & (b[..., 1] > 70) & (b[..., 2] < 90); ys, xs = np.nonzero(glow); print('빛나는 화소', k, len(ys))
    if len(ys) < 5: ys, xs = np.nonzero((b[..., 3] > 0) & (np.mgrid[0:H, 0:256][0] < FY - 28))
    for _ in range(NS): j_ = R.integers(len(ys)); P.append(dict(fall=False, t0=T[k] + R.uniform(0, MS[k]), x=xs[j_], y=ys[j_], r=.9, vx=R.uniform(1, 8), up=R.uniform(24, 42), life=R.uniform(450, 850), hot=True, sh=R.random(4), s=R.uniform(0, 6)))
    for _ in range(4): j_ = R.integers(len(ys)); S.append((T[k] + R.uniform(0, MS[k]), xs[j_], ys[j_], R.uniform(700, 1100), R.uniform(0, 6.3), R.uniform(2.2, 3.6)))
print('조각', len(P), '끝', max(p['t0'] + p['life'] for p in P), '몸 끝', T[-1])
W = 256
def draw(t):
    a = np.zeros((H, W, 4), np.uint8); Y, X = np.mgrid[0:H, 0:W]
    for t0_, x0, y0, L, ph, r0 in S:                                                          # 김: 가늘게 피어올라 풀리는 회색 줄기(진한 테두리 없음)
        u = (t - t0_) / L
        if not 0 <= u < 1: continue
        for q_ in np.linspace(0, 1, 9):
            w = u - q_ * .22
            if w < 0: continue
            x = x0 + 5 * math.sin(w * 5 + ph) * w + 4 * w; y = y0 - 34 * w ** .85; r = r0 * (.45 + .8 * w) * (1 - u) ** .6 * (1 - .5 * q_)
            if r > .6: m = (X - x) ** 2 + (Y - y) ** 2 < r * r; a[m] = (*(ASH[2] if q_ > .4 or u > .5 else ASH[1]), 255)
    for p in sorted(P, key=lambda p: -p['r']):
        e = t - p['t0']; u = e / p['life']
        if not 0 <= u < 1: continue
        s = e / 1000; x = p['x'] + p['vx'] * s * (1 + s) + 3.2 * math.sin(s * 5 + p['s']) * min(1, s * 3); y = p['y'] - p['up'] * s * (.35 + .9 * s) if not p['fall'] else min(FY - p['sh'][0] * 3, p['y'] - 9 * math.sin(min(1, s * 2.2) * 1.57) + 26 * s * s); r = (min(p['r'], 1.25) if p['hot'] else p['r']) * (1 - .7 * u)
        c = EMB[min(4, int(u * 5.2))] if p['hot'] else ASH[min(3, int(u * 3.2 + p['sh'][3] * 1.2))]
        if r < .75: xi, yi = round(x), round(y); (0 <= xi < W and 0 <= yi < H) and a.__setitem__((yi, xi), (*c, 255)); continue
        an = p['s'] + s * 4; dx, dy = X - x, Y - y; v = dx * math.cos(an) + dy * math.sin(an); w = -dx * math.sin(an) + dy * math.cos(an)
        m = (abs(v) < r * 1.25) & (abs(w) < r * (.5 + .35 * p['sh'][0])) & (v + w * (p['sh'][1] - .5) * 2 < r * .95); a[m] = (*c, 255)          # 모서리가 잘린 얇은 조각
        if not p['hot'] and u < .4 and p['sh'][2] < .5:
            m2 = m & (v < -r * .45); a[m2] = (*EMB[min(4, 1 + int(u * 9))], 255)                                                         # 뜯긴 가장자리에 남은 불씨
    return a
t0 = int(T[C0]); end = max(p['t0'] + p['life'] for p in P); n = int(math.ceil((end - t0) / 50)) + 1; z = np.zeros((H, W, 4), np.uint8)
save(NAME, [z] + [draw(t0 + i * 50 + 10) for i in range(n)], [t0] + [50] * n, (128, FY), note=f'install together with {SRC} dead {len(B)} f (12/30); does not fit the old death')
FX = f'{HERE}/fx/{NAME}'; im = lambda p: Image.open(p).convert('RGBA'); O = f'C:/GameDev/BeltScrollGame/art_preview/vfx/{NAME}'
bg = im(f'C:/GameDev/BeltScrollGame/art_preview/maps/stage6/{BGF}.png'); bg = bg.crop((64, bg.height - 210, 320, bg.height)); OY = 190 - FY; ft = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 20)
def clock(d): t = json.load(open(d + '/timing.json', encoding='utf8')); return [im(f'{d}/f{k:02d}.png') for k in range(len(t['durations']))], np.cumsum([x / t['speed_fps'] * 1000 for x in t['durations']])
C = {'old': clock(O), 'new': clock(FX)}; body = [Image.fromarray(b) for b in B]
def pan(t, w):
    c = bg.copy(); d = ImageDraw.Draw(c); k = min(int(np.searchsorted(T[1:], t, 'right')), len(body) - 1)
    if k < len(body) - 1: d.ellipse([88, 184, 164, 194], fill=(16, 14, 20, 255))
    c.alpha_composite(body[k], (0, OY)); F, ce = C[w]; j = int(np.searchsorted(ce, t, 'right')); j < len(F) and c.alpha_composite(F[j], (0, OY)); return c.convert('RGB')
o = Image.new('RGB', (258 * 4, 212 * 2)); s0 = T[N0]
for i, t in enumerate((s0 - (s0 - T[C0]) * .67, s0 - (s0 - T[C0]) * .25, s0 + 120, s0 + 350, *[s0 + q_ * (1 if WHO == 'abyss' else .8) for q_ in (650, 950, 1250, 1600)])): o.paste(pan(t, 'new'), (i % 4 * 258, i // 4 * 212))
o.resize((o.width * 2, o.height * 2), 0).save(f'{HERE}/sheet{SH_}.png')
fr = []
for i in range(int((end + 300) * .06)):
    f = Image.new('RGB', (1028, 450), (14, 12, 16)); d = ImageDraw.Draw(f)
    for c, (l, w) in enumerate((('지금 이펙트 + 새 몸', 'old'), ('새 재 가루 + 새 몸', 'new'))): f.paste(pan(i / .06, w).resize((512, 420), 0), (c * 516, 30)); d.text((c * 516 + 8, 2), l, font=ft, fill='white')
    fr.append(f)
q = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1028x450', '-r', '60', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', f'{HERE}/{WHO}_death.mp4'], stdin=subprocess.PIPE)
for f, m in [(f, 1) for f in fr] * 2 + [(f, 2) for f in fr[int((T[C0] - 200) * .06):]]: [q.stdin.write(f.tobytes()) for _ in range(m)]
q.stdin.close(); print('ffmpeg', q.wait())
