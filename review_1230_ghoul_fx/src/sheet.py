"""박치기 느린 화면 시트: 0.55초부터 50ms마다 10장, 게임 크기(3배)"""
import os, sys; sys.dont_write_bytecode = True
from film import *
b = seq(G + 'slam', 12, tk(SLAM)); t = fx(f'{HERE}/bone/ghoul_slam_se'); o = Image.new('RGB', (5 * 460, 2 * 300), (14, 12, 16)); d = ImageDraw.Draw(o)
for k in range(10):
    i = 33 + k * 3 + 1; o.paste(panel(b, t, i, 0, 1., idle).crop((90, 180, 546, 450)), (k % 5 * 460, k // 5 * 300 + 26)); d.text((k % 5 * 460 + 6, k // 5 * 300), f'{.55 + k * .05:.2f}초', font=ft, fill=(240, 236, 230))
o.save(f'{HERE}/ghoul_slam_sheet.png')
