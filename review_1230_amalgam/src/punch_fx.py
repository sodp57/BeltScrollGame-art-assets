"""아말감 새 주먹(큰 팔)의 궤적 7장: 몸 공격 장과 1:1(생성 0). usage: python punch_fx.py → ../fx/amalgam_punch_se, ../punch_fx_sheet.png, ../punch_fx_compare.gif"""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)) + '/..'; B = 'C:/GameDev/BeltScrollGame/art_preview/'; MS = [100, 250, 150, 100, 133, 167, 100]; T = [6, 15, 9, 6, 8, 10, 6]
PAL = [(26, 30, 24), (84, 112, 62), (140, 160, 88), (200, 208, 138)]                              # 지금 궤적과 같은 오물색: 테두리, 바깥 → 안
Y, X = np.mgrid[0:160, 0:192]
def arc(g, cx, cy, rx, ry, a0, a1, w, hot):                                                       # a0(가는 꼬리) → a1(손 쪽, 굵음). 각도 0 = 앞, 음수 = 위
    a = np.degrees(np.arctan2((Y - cy) / ry, (X - cx) / rx)); s = (a - a0) / (a1 - a0); d = np.hypot((X - cx) / rx, (Y - cy) / ry)
    e = (1 - d) * (rx + ry) / 2; th = w * np.clip(s, 0, 1) ** .8 * np.sqrt(np.clip((1 - s) / .1, 0, 1)); m = (s > 0) & (s < 1) & (e >= 0) & (e < th); u = e / np.maximum(th, .1)
    for lv, lim in ((1, 1), (2, .72), (3, .42)): g[m & (u < lim)] = np.maximum(g[m & (u < lim)], min(lv, hot))
def drop(g, x, y, r, c): m = (X - x) ** 2 + (Y - y) ** 2 < r * r; g[m] = np.maximum(g[m], c)
def frame(i):
    g = np.zeros((160, 192), int)
    if i == 3:
        arc(g, 100, 100, 64, 50, -128, -9, 13, 3)                                                  # 머리 위를 넘어 손 바로 위까지
        for x, y, r, c in ((92, 45, 1.6, 2), (80, 52, 1.2, 1), (141, 53, 1.7, 2), (152, 63, 1.4, 3)): drop(g, x, y, r, c)
    if i == 4:
        arc(g, 93, 102, 61, 48, -56, 14, 8, 2)                                                   # 끌어내리며 식는 꼬리
        for x, y, r, c in ((143, 58, 1.6, 2), (155, 76, 1.3, 1)): drop(g, x, y, r, c)
    a = np.zeros((160, 192, 4), np.uint8)
    for c in (1, 2, 3): a[g == c] = (*PAL[c], 255)
    on = g > 0; z = np.pad(on, 1); a[(z[:-2, 1:-1] | z[2:, 1:-1] | z[1:-1, :-2] | z[1:-1, 2:]) & ~on] = (*PAL[0], 255); return a
F = [Image.fromarray(frame(i)) for i in range(7)]; body = [Image.open(f'{H}/frames/attack/f{i:02d}.png').convert('RGBA') for i in range(7)]
for i, f in enumerate(F): f.save(f'{H}/fx/amalgam_punch_se/f{i:02d}.png')
t = json.load(open(B + 'vfx/amalgam_punch_se/timing.json', encoding='utf8')); t.update(durations=T, duration_ms=1000.0, biggest_frame=3, opaque_px=[int((np.array(f)[..., 3] > 0).sum()) for f in F], recipe='review_1230_amalgam/src/punch_fx.py'); json.dump(t, open(f'{H}/fx/amalgam_punch_se/timing.json', 'w', encoding='utf8'), indent=1)
bx = F[3].getbbox(), F[4].getbbox(); hand = [np.array(body[k]) for k in (3, 4)]; print('궤적', bx, '앞끝(발 기준)', bx[0][2] - 96, bx[1][2] - 96, '몸 앞끝', [int(np.nonzero(h[..., 3].any(0))[0][-1]) + 1 - 96 for h in hand], '몸을 덮은 칸', [int(((np.array(F[k])[..., 3] > 0) & (np.array(body[k])[..., 3] > 0)).sum()) for k in (3, 4)])
bg = Image.open(B + 'maps/stage4/s4_corridor_open_bg.png').convert('RGBA'); W0 = 200; hero = Image.open(B + 'hero_v2/combat_idle_se/f00.png').convert('RGBA').transpose(0); x0 = bg.width // 2 - 100; bg = bg.crop((x0, bg.height - 150, x0 + W0, bg.height))
def comp(b, f, x=70):
    c = bg.copy(); d = ImageDraw.Draw(c); [d.ellipse([q - r, 131, q + r, 138], fill=(16, 14, 20, 255)) for q, r in ((x, 26), (x + 78, 13))]
    for im, px in ((hero, x + 78), (b, x), (f, x)): s = Image.new('RGBA', c.size); s.paste(im, (px - 96, 135 - 148)); c.alpha_composite(s)
    return c.resize((W0 * 3, 450), 0).convert('RGB')
S = Image.new('RGB', (1800, 900)); [S.paste(comp(body[k], F[k]), (n % 3 * 600, n // 3 * 450)) for n, k in enumerate((1, 2, 3, 4, 5, 6))]; S.save(H + '/punch_fx_sheet.png')
ob = [Image.open(f'{B}enemy_v2/amalgam/attack/f{k:02d}.png').convert('RGBA') for k in range(5)]; of = [Image.open(f'{B}vfx/amalgam_punch_se/f{k:02d}.png').convert('RGBA') for k in range(5)]; oe = np.cumsum([6, 24, 14, 10, 6]); ne = np.cumsum(T); ft = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 20); G = []
for k in range(0, 60, 3):
    q = Image.new('RGB', (1208, 482), (24, 22, 28)); d = ImageDraw.Draw(q); a, b = int(np.searchsorted(oe, k, 'right')), int(np.searchsorted(ne, k, 'right')); q.paste(comp(ob[a], of[a]), (0, 32)); q.paste(comp(body[b], F[b]), (608, 32)); d.text((8, 3), '지금', font=ft, fill='white'); d.text((616, 3), '새 주먹 + 새 궤적', font=ft, fill='white'); G.append(q)
G[0].save(H + '/punch_fx_compare.gif', save_all=True, append_images=G[1:], duration=50, loop=0)
