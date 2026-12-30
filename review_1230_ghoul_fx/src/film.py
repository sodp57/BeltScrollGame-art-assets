"""합성 미리보기(게임 아님): 4스테이지 배경 위, 그림자 포함. 실제 속도 2번 → 4배 느리게"""
import json, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
A = 'C:/GameDev/BeltScrollGame-art-assets/'; B = 'C:/GameDev/BeltScrollGame/art_preview/'; HERE = os.path.dirname(os.path.abspath(__file__)) + '/..'; ft = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 20)
bg = Image.open(B + 'maps/stage4/s4_corridor_open_bg.png').convert('RGBA'); print('배경', bg.size)
G = A + 'review_1229_ghoul_moves/frames/'
def seq(d, n, ticks): F = [Image.open(f'{d}/f{k:02d}.png').convert('RGBA') for k in range(n)]; return [F[k] for k, t in enumerate(ticks) for _ in range(t)]
def tk(ms): c = np.rint(np.cumsum([0] + ms) * .06).astype(int); return list(np.diff(c))
def fx(d): t = json.load(open(d + '/timing.json')); return seq(d, len(t['durations']), [round(q * 60 / t['fps']) for q in t['durations']])
import sys; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ghoul_v2_fx import CLAW, SLAM, WR
idle = seq(G + 'idle', 6, [8] * 6); hero = Image.open(B + 'hero_v2/idle_se/f00.png').convert('RGBA') if os.path.exists(B + 'hero_v2/idle_se/f00.png') else None
def panel(body, trail, i, lunge, alpha=1., rest=None):
    im = bg.crop((200, 150, 392, 300)) if bg.width >= 392 else bg.crop((0, 0, 192, 150)); d = ImageDraw.Draw(im)
    x = 0
    d.ellipse([84, 128, 112, 134], fill=(16, 14, 20, 255))
    b = (body + rest * 9)[i] if i < len(body) + len(rest) * 9 else rest[0]
    if alpha < 1: a = np.array(b); a[..., 3] = (a[..., 3] * alpha).astype('uint8'); b = Image.fromarray(a)
    im.alpha_composite(b.crop((0, 17, 192, 160)), (0, 0))
    if i < len(trail): im.alpha_composite(trail[i].crop((0, 17, 192, 160)), (0, 0))
    return im.resize((576, 450), 0).convert('RGB')
def film(name, P, total):
    fr = []
    for i in range(total):
        o = Image.new('RGB', (len(P) * 580 - 4, 480), (14, 12, 16)); d = ImageDraw.Draw(o)
        for c, (lab, body, tr, al, rest) in enumerate(P): o.paste(panel(body, tr, i, 0, al, rest), (c * 580, 30)); d.text((c * 580 + 8, 2), lab, font=ft, fill=(240, 236, 230))
        fr.append(o)
    q = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{fr[0].width}x480', '-r', '60', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', f'{HERE}/{name}.mp4'], stdin=subprocess.PIPE)
    for f, n in [(f, 1) for f in fr] * 2 + [(f, 4) for f in fr]: [q.stdin.write(f.tobytes()) for _ in range(n)]
    q.stdin.close(); q.wait(); return fr
V = B + 'vfx/'
c = film('ghoul_claw', [('뼈색(추천)', seq(G + 'claw', 8, tk(CLAW)), fx(f'{HERE}/bone/ghoul_claw_se'), 1., idle), ('오수색', seq(G + 'claw', 8, tk(CLAW)), fx(f'{HERE}/sewage/ghoul_claw_se'), 1., idle)], 80)
s = film('ghoul_slam', [('지금 궤적을 새 몸에 그대로', seq(G + 'slam', 12, tk(SLAM)), fx(V + 'ghoul_slam_se'), 1., idle), ('새 궤적', seq(G + 'slam', 12, tk(SLAM)), fx(f'{HERE}/bone/ghoul_slam_se'), 1., idle)], 100)
wi = seq(A + 'review_1229_wraith/frames/idle', 8, [8] * 8); wb = seq(A + 'review_1229_wraith/frames/attack', 13, WR)
w = film('wraith_claw', [('옛 궤적 + 새 몸', wb, fx(V + 'wraith_claw_se'), .75, wi), ('다시 맞춘 궤적 + 새 몸', wb, fx(f'{HERE}/bone/wraith_claw_se'), .75, wi)], 64)
o = Image.new('RGB', (1156 * 2, 480 * 3))
for j, (F, ks) in enumerate(((c, (35, 42)), (s, (38, 44)), (w, (28, 36)))):
    for i, k in enumerate(ks): o.paste(F[k], (i * 1156, j * 480))
o.save(f'{HERE}/check.png')
