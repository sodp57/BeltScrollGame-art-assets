"""분출구 분출(vent_burst) 다시 그림: 기둥 f00~f05는 그대로, 연기와 꺼지는 끝만 새로. 48x120, 30fps, 20장, 기준점 (24,112)."""
import sys, os, math, json, random
import numpy as np
from PIL import Image, ImageFilter
B = 'C:/GameDev/BeltScrollGame/art_preview/vfx/'; sys.dont_write_bytecode = True
sys.path.insert(0, B + 'tools')
import stage6_fx as S
L, LAVA = S.L, S.LAVA; W, H, N, OX, OY = 48, 120, 20, 24, 112
OUT = os.path.join(os.path.dirname(__file__), '..', 'game/vfx/vent_burst')
RAMP = np.array([(34, 26, 32), (58, 48, 52), (92, 80, 84), (130, 118, 120)])

rng = np.random.default_rng(5)
def noise(cell):
    g = rng.random((H * 2 // cell + 2, W // cell + 2))
    im = Image.fromarray((g * 255).astype('uint8')).resize((W + cell, H * 2 + cell), Image.BICUBIC)
    return np.asarray(im)[:H * 2, :W] / 255
NZ = noise(7) * .65 + noise(4) * .35
YY, XX = np.mgrid[0:H, 0:W]
_r = random.Random(4)
# 작은 송이 여럿: (태어나는 장, x, y, 최대 반지름, 옆으로, 위로/장). 기둥이 내려앉은 자리를 따라 위에서 아래로 피어 한 덩어리로 이어진다
PUFF = []
for k in range(26):
    f = k / 25; y = 24 + 66 * f
    PUFF.append((6.2 + 6.3 * f, (-1, 0, 1, 0)[k % 4] * _r.uniform(4, 7.5) * (1 - .45 * f), y, _r.uniform(5.6, 8.2) * (1 - .4 * f), _r.uniform(-.25, .25) + .12, 1.0 + 1.1 * f))

def smoke(t):
    """송이들을 뒤에서 앞으로 겹침: 송이마다 밝은 윗면 + 어두운 아랫면은 얇게, 안쪽은 한 톤 → 뭉게구름"""
    out = np.zeros((H, W, 4), 'uint8'); idx = np.zeros((H, W), int); keep = np.zeros((H, W), bool); dens = np.zeros((H, W))
    for b, x, y, r, vx, vy in PUFF:
        s = t - b
        if s < 0: continue
        rr = r * (1 - math.exp(-(s + .5) * .6)) * (1 - max(0, t - 14) * .075)
        cx = OX + x * (1 + s * .035) + vx * s + math.sin(y * .11 + t * .25) * 1.6; cy = max(y - vy * s, 9 + rr * .3)
        d = np.hypot(XX - cx, (YY - cy) * 1.08); m = d < rr
        if not m.any(): continue
        dens = np.maximum(dens, 1 - d / rr)
        hi = np.hypot(XX - cx + rr * .22, YY - cy + rr * .34) < rr * .62      # 윗면 밝은 쪽
        lo = np.hypot(XX - cx + rr * .12, YY - cy + rr * .22) > rr * .98      # 아래 가장자리 얇은 그늘
        idx[m] = 2; idx[m & lo] = 1; idx[m & hi] = 3; keep |= m
    if not keep.any(): return out
    age = max(0, (t - 12.5) / 6.5); nz = NZ[(YY + int(t * 1.5)) % (H * 2), XX]
    keep &= (nz * .75 + dens * .5) > age * .82 + .12 * (age > 0)          # 얇은 곳부터 구멍이 나며 흩어짐
    lab = lone(keep, 6)
    if t >= 14: idx = np.maximum(idx - (nz < .5), 1)                    # 식으며 어두워짐
    e = np.pad(lab, 1); inner = lab & e[2:, 1:-1] & e[1:-1, :-2] & e[1:-1, 2:]; idx[lab & ~inner] = np.minimum(idx[lab & ~inner], 1)
    ramp = RAMP
    out[..., :3] = ramp[idx]
    if t <= 13:                                                          # 기둥 꼭대기 가까운 아래쪽은 불빛을 받음
        near = lab & (idx <= 1) & (np.hypot(XX - OX, YY - (OY - HGT[t])) < 15); out[near, :3] = (92, 42, 32)
    out[..., 3] = lab * 255; out[~lab] = 0
    return out

def lone(m, least):
    """작은 부스러기 지우기"""
    m = m.copy(); seen = np.zeros_like(m)
    for y, x in zip(*np.nonzero(m)):
        if seen[y, x]: continue
        st, comp = [(y, x)], []; seen[y, x] = True
        while st:
            a, b = st.pop(); comp.append((a, b))
            for p, q in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= p < H and 0 <= q < W and m[p, q] and not seen[p, q]: seen[p, q] = True; st.append((p, q))
        if len(comp) < least:
            for p in comp: m[p] = False
    return m

HGT = [10, 40, 80, 100, 104, 104, 102, 100, 96, 90, 80, 66, 50, 34, 20, 10, 5, 0, 0, 0]
WID = [4, 7, 9, 10, 10, 10, 9, 9, 8, 7, 6, 5, 4, 3.4, 3, 2.6, 2.2, 0, 0, 0]
POOL = [1] * 13 + [.95, .85, .72, .56, .38, 0, 0]
def fire(t):
    c = L.C(W, H); hgt, wid = HGT[t], WID[t]; p = POOL[t]
    if p: c.ell(OX, OY, 15 * p, 4.5 * p, LAVA[1]); c.ell(OX, OY, 10 * p, 3 * p, LAVA[3 if t < 10 else 2])
    for k in range(0, hgt, 3):
        y = OY - k; f = k / max(hgt, 1); w = wid * (1 - .45 * f) + math.sin(k * .5 + t * 1.7) * (1.2 if t < 13 else .5)
        if w < 1: continue
        x = OX + math.sin(k * .21 + t * .9) * 2 * f
        c.ell(x, y, w, 2.5, LAVA[2]); c.ell(x, y, w * .72, 2.2, LAVA[3]); c.ell(x, y, w * .45, 2, LAVA[4])
        if t <= 8 and f < .75: c.ell(x, y, max(w * .22, .8), 2, LAVA[6] if t <= 4 else LAVA[5])
    if 2 <= t <= 9: S.flame(c, OX, OY - hgt + 6, 5 + (t < 6) * 2, math.sin(t) * 2, -10)
    rnd = random.Random(11)
    for k in range(10):
        a = math.radians(rnd.uniform(230, 310)); v = rnd.uniform(1.5, 3); tt = t - 2 - k % 4
        x = OX + math.cos(a) * v * tt * 1.2; y = OY - 90 + math.sin(a) * v * tt * 2 + .35 * tt * tt
        if 0 <= tt < 12 and 0 <= y < OY: c.px(x, y, LAVA[5] if tt < 6 else LAVA[3])
    return c.array()

def frames():
    r = []
    for t in range(N):
        if t == N - 1: r.append(Image.new('RGBA', (W, H))); continue
        im = Image.fromarray(smoke(t)); im.alpha_composite(Image.fromarray(fire(t))); r.append(im)
    return r

if __name__ == '__main__':
    F = frames(); old = [Image.open(B + f'vent_burst/f{i:02d}.png').convert('RGBA') for i in range(N)]
    for i, f in enumerate(F): f.save(f'{OUT}/f{i:02d}.png')
    m = json.load(open(B + 'vent_burst/timing.json', encoding='utf8')); m['recipe'] = 'art-assets review_1230_vent_bridge/src/vent.py'
    m['opaque_px'] = [int((np.asarray(f)[..., 3] > 0).sum()) for f in F]; json.dump(m, open(OUT + '/timing.json', 'w', encoding='utf8'), indent=1)
    print('같은 장', [i for i in range(N) if np.array_equal(np.asarray(F[i]), np.asarray(old[i]))], '반투명', sum(int(((np.asarray(f)[..., 3] % 255) > 0).sum()) for f in F))
    # 판정이 있는 f02~f12에서 기둥 색(불) 화소가 옛 것과 같은지
    hot = lambda a: (a[..., 0].astype(int) - a[..., 2] > 100) & (a[..., 3] > 0)
    print('불 화소 옛/새', [(int(hot(np.asarray(o)).sum()), int(hot(np.asarray(n)).sum())) for o, n in zip(old, F)][2:14])
    o = Image.new('RGB', (12 * 100 + 4, 2 * 364), (70, 60, 55)); 
    for j, A in enumerate((old, F)):
        for i, f in enumerate(A[7:19]): q = f.resize((96, 240), 0); o.paste(q, (4 + i * 100, 4 + j * 244), q)
    o.crop((0, 0, 1204, 492)).resize((1204, 492)).save('C:/temp/lavafx/vent2.png')
