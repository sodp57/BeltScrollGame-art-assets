"""90px 점프용 먼지(12/27): dust_jump(박차고 오를 때, 뒤로 낮게), dust_land_high(착지, 좌우로 퍼짐). 80x24, 바닥 기준 (40,20), 색 = dust_land. usage: python jump_dust_fx.py <출력>"""
import sys, os, json, math, glob, collections
import numpy as np
from PIL import Image
V = "C:/GameDev/BeltScrollGame/art_preview/vfx/dust_land"; W, H, FX, FY = 80, 24, 40, 20
cnt = collections.Counter(tuple(p[:3]) for f in glob.glob(V + "/f*.png") for p in np.array(Image.open(f).convert("RGBA")).reshape(-1, 4) if p[3])
PAL = sorted([tuple(map(int, c)) for c, _ in cnt.most_common(4)], key=sum)          # 어두움 → 밝음
def blob(a, x, y, r, t):
    yy, xx = np.mgrid[:H, :W]; d = np.hypot((xx - x), (yy - y) * 1.15); n = len(PAL)
    if r < .6: return
    a[d <= r] = PAL[0] + (255,); a[np.hypot(xx - x + r * .15, (yy - y + r * .25) * 1.15) <= r * .82] = PAL[min(n - 1, n // 2)] + (255,)
    if t < .6: a[np.hypot(xx - x + r * .3, (yy - y + r * .4) * 1.15) <= r * .45] = PAL[-1] + (255,)
def make(name, n, ms, puffs, out):
    d = f"{out}/{name}"; os.makedirs(d, exist_ok=True); px = []
    for k in range(n + 1):
        a = np.zeros((H, W, 4), np.uint8); t = (k + .5) / n
        if k < n:
            for x0, vx, r0, up, dl in puffs:
                u = (t - dl) / (1 - dl)
                if 0 < u < 1: r = r0 * min(1, .5 + u * 2.2) * (1 - max(0, u - .35) / .65) ** .8; blob(a, FX + x0 + vx * u ** .55, FY - r * .72 - up * u, r, u)
            a[FY + 2:] = 0
        Image.fromarray(a).save(f"{d}/f{k:02d}.png"); px.append(int((a[..., 3] > 0).sum()))
    json.dump(dict(animation=name, fps=20, speed_fps=20.0, loop=False, durations=[ms / 50] * (n + 1), duration_ms=ms * (n + 1), frame_size=[W, H], origin="feet", origin_in_frame=[FX, FY], opaque_px=px, scale=3), open(d + "/timing.json", "w"), indent=1); print(name, px, PAL)
if __name__ == "__main__":
    o = sys.argv[1]
    make("dust_land_high", 8, 40, [(-10, -17, 8.2, 1, 0), (-15, -19, 5.2, 1, .05), (-6, -10, 5.6, 6, .04), (11, 15, 7, 1, 0), (17, 17, 4.2, 1, .07), (6, 9, 6, 5, .05), (-20, -17, 2.6, 0, .12), (23, 14, 2.2, 0, .1)], o)
    make("dust_jump", 6, 40, [(-8, -13, 6.4, 1, 0), (-13, -17, 4, 1, .06), (-3, -7, 4.6, 5, .04), (5, 5, 4.2, 1, 0), (10, 8, 2.6, 0, .08)], o)
