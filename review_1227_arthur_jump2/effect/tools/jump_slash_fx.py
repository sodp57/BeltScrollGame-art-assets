"""아서 공중 공격 내려 베기 궤적 gs_jump_slash_se 시안(12/27): 머리 위 -> 앞 -> 45도 아래. 192x160, 발 (96,148), 몸(점프 높이 포함)과 같이 움직임.
무기 길이 셋(long, short, axe). usage: python jump_slash_fx.py <출력>"""
import sys, os, json, math
import numpy as np
from PIL import Image
W, H, FX, FY = 192, 160, 96, 148
MS = [65, 20, 15, 30, 30, 35, 35, 50]              # c0·c1 빈 장 65 | c2 | c3 | c4(타격 0.1초) 30+30 | c5 35+35 | 빈 장
RIM, GREY, CREAM, WHITE = (109, 114, 122), (158, 163, 170), (220, 223, 227), (255, 255, 255)
KEY = [((111.5, 79), 111), ((121.5, 89), 51), ((126.5, 100), 3), ((124, 114), -47)]      # c1..c4 가까운 주먹, 칼 각도(review_1227_arthur_jump2/table.md)
REACH = {"long": 45, "short": 30.2, "axe": 36}
WIN = [None, (0, .36), (.06, .7), (.12, 1), (.34, 1), (.58, 1), (.8, 1), None]            # 장마다 보이는 구간(0 = 머리 위, 1 = 아래)
TH = [0, .3, .42, .5, .42, .28, .14, 0]
def at(u, L):
    q = u * 3; i = min(2, int(q)); t = q - i; (h0, a0), (h1, a1) = KEY[i], KEY[i + 1]; a = math.radians(a0 + (a1 - a0) * t); hx, hy = h0[0] + (h1[0] - h0[0]) * t, h0[1] + (h1[1] - h0[1]) * t
    return np.array([hx, hy]), np.array([hx + L * math.cos(a), hy - L * math.sin(a)])
def frame(kind, k):
    a = np.zeros((H, W, 4), np.uint8)
    if not WIN[k]: return a
    L = REACH[kind]; u0, u1 = WIN[k]; th = TH[k] * (1.18 if kind == "axe" else 1)
    for v in np.linspace(0, 1, 420):
        h, p = at(u0 + (u1 - u0) * v, L); w = th * math.sin(math.pi / 2 * v) ** .8 * (1 if v < .93 else 1 - (v - .93) * 6)
        for r in np.linspace(1, 0, 46):
            c = WHITE if r < .28 and v > .3 else CREAM if r < .6 and v > .12 else GREY; x, y = p + (h - p) * r * w; x, y = int(round(x)), int(round(y))
            if 0 <= x < W and 0 <= y < H: a[y, x] = c + (255,)
    m = a[..., 3] > 0; g = m.copy()
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): g |= np.roll(np.roll(m, dy, 0), dx, 1)
    a[g & ~m] = RIM + (255,)
    h, p = at(1 if k > 2 else (.333, .667)[k - 1], L); d = (p - h) / L; yy, xx = np.mgrid[:H, :W]; X, Y = xx - h[0], yy - h[1]; al = X * d[0] + Y * d[1]
    a[(abs(-X * d[1] + Y * d[0]) < 2.6) & (al > -6) & (al < L - 1)] = 0        # 그려진 칼 자리
    return a
if __name__ == "__main__":
    for kind in REACH:
        d = os.path.join(sys.argv[1], kind); os.makedirs(d, exist_ok=True); px = []
        for k in range(len(MS)): f = frame(kind, k); Image.fromarray(f).save(f"{d}/f{k:02d}.png"); px.append(int((f[..., 3] > 0).sum()))
        json.dump(dict(animation="gs_jump_slash_se", weapon_length=kind, fps=20, speed_fps=20.0, loop=False, durations=[m / 50 for m in MS], duration_ms=sum(MS), frame_size=[W, H], origin="feet", origin_in_frame=[FX, FY], opaque_px=px, scale=3), open(d + "/timing.json", "w"), indent=1); print(kind, px)
