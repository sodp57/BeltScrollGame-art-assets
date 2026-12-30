"""[지금/A/B] 나란히: 실제 속도 2번 → 1/4 느리게 1번. mp4(30fps) + gif"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)) + '/..'; T = 'C:/temp/lavafx/'; ft = ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf', 24)
box = {'MapLava': (125, 130, 625, 640), 'MapDen': (140, 130, 640, 640)}; still = []
for m, nm in (('MapLava', 'lava'), ('MapDen', 'den')):
    fr = []
    for k in range(42):
        o = Image.new('RGB', (1512, 544), (14, 12, 16)); d = ImageDraw.Draw(o)
        for c, (q, lab) in enumerate((('now', '지금'), ('a', 'A 용암 분수'), ('b', 'B 터지는 분출'))):
            o.paste(Image.open(f'{T}p_{m}/{q}/{k:02d}.png').convert('RGB').crop(box[m]), (c * 506, 34)); d.text((c * 506 + 8, 0), lab, font=ft, fill=(240, 236, 230))
        fr.append(o)
    seq = [(f, 1, '실제 속도') for f in fr] * 2 + [(f, 4, '4배 느리게') for f in fr[12:]]
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1512x544', '-r', '30', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '15', f'{D}/compare_{nm}.mp4'], stdin=subprocess.PIPE)
    for f, n, lab in seq:
        g = f.copy(); ImageDraw.Draw(g).text((1380, 0), lab, font=ft, fill=(255, 200, 90)); [p.stdin.write(g.tobytes()) for _ in range(n)]
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{D}/compare_{nm}.mp4', '-vf', 'fps=15,scale=1008:-1:flags=neighbor,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=none', f'{D}/compare_{nm}.gif'])
    still += [fr[16 + k] for k in ((3, 7, 12) if m == 'MapLava' else ())]
o = Image.new('RGB', (1512, 544 * 3)); [o.paste(s, (0, 544 * i)) for i, s in enumerate(still)]; o.save(f'{D}/compare_lava.png')
# 눈에 보이는 폭과 판정(±16칸). 밑에서 20칸까지, 몸통 = 가운데에서 이어진 불
import numpy as np
for q in 'ab':
    r = []
    for i in range(2, 13):
        a = np.asarray(Image.open(f'{D}/game/{q}/vent_burst/f{i:02d}.png')).astype(int); m = ((a[..., 3] > 0) & (a[..., 0] - a[..., 2] > 60))[94:110].sum(0) >= 8
        l = x = 56
        while m[l - 1]: l -= 1
        while m[x + 1]: x += 1
        r.append((56 - l, x - 56))
    print(q, 'f02~f12 몸통 왼/오른 칸', r)
