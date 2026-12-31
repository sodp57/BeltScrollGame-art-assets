"""심연 이펙트 강화 시안 4차(생성 0): 2페이즈 내려치기의 지면파. usage: python power4.py → ../fx/demon_ground_fire, ../sheet4.png
판정(GroundWave): 중심에서 앞뒤 40px·위아래 22px = 그림 ±13·±7칸, 420px/초로 560px = 80틱. 한 번 재생이 꼭 80틱: 솟음 → 달림 → 잦아듦(지금 그림은 반복이라 끝에서 뚝 사라짐)"""
import sys; sys.dont_write_bytecode = True
from power2 import *
HW, STEP = 40 / 3, 420 / 60 / 3 * 3                                                            # 판정 반폭, 한 장(3틱)에 가는 거리(그림 px)
N4 = 27; OW = (104, 64)
def wave(i):
    c = C2(140, 84); x, y = OW
    k = (.55, .85, 1.12, 1.08)[i] if i < 4 else 1 if i < 23 else (.86, .7, .5, .32)[i - 23]; hot = 6 if i < 2 else 5 if i < 24 else 4 if i < 26 else 3; bk = min(1, (i + 1) / 5) * (1 if i < 23 else k)
    for s in np.arange(-78 * bk, -6, .8): e = 1 + s / 80; c.disc(x + s, y + 1.2 * sin((s - i * STEP) * .28), 2.6 * e + .5, 3 if s > -34 else 2 if s > -58 else 1, 1.2 * e + .5)       # 지나온 자리: 식는 금(바닥에 붙어 있게 이동만큼 밀림)
    wall(c, x - 62 * bk, x - 3, y + 2, 40 * k * (.94 + .06 * sin(i * 2.1)), 3, i * .55 + 1, -.35, .3, .6, lambda s: .2 + .95 * s, 3)                                              # 뒤로 눕는 식은 불(판정 밖)
    rx = HW - .5; q = ((c.X - x) / rx) ** 2 + ((c.Y - y - 1) / (6 * min(1, k))) ** 2; paint(c, q < 1, 1 - q, max(2, hot - 2), (0, .12, .4, .75))                                    # 밑동: 위아래 판정
    for n, (dx, hh, r) in enumerate(((-7, 27, 4.6), (7.5, 31, 4.4), (0, 45, 6.2))):               # 앞머리: 판정 폭 안의 불길 셋, 저마다 조금씩 출렁임
        H = hh * k * (1 + .13 * sin(i * 1.15 + n * 2.1)); v = y + 3 - c.Y; u = np.clip(v / H, 0, 1); cx = x + dx + 5 * u * u + 2.2 * np.sin(u * 5 - i * .9 + n) * u
        hw = r * (1 - u) ** .75 * (1 + .55 * np.sin(np.minimum(1, u * 2.2) * pi)) + .3; e = (1 - np.abs(c.X - cx) / hw) * (1.12 - u * .8); paint(c, (v > -3) & (v < H) & (np.abs(c.X - cx) < hw), e, hot, (-1, .22, .5, .8))
    f = c.X > x - HW - 1; c.g[f & (c.Y > y + 1 + 6 * np.sqrt(np.clip(1 - ((c.X - x) / (HW + .5)) ** 2, 0, 1)))] = 0                                                             # 밑선을 둥글게
    R = np.random.default_rng(5)
    for n in range(16):                                                                        # 튀어 뒤로 처지는 돌과 불똥(바닥 기준으로 거의 제자리)
        b, v, L, r = R.uniform(-2, 23), R.uniform(5, 10), R.uniform(5, 8), R.uniform(1.1, 2.3); t = i - b; x0, dx = x + R.uniform(-6, 10), R.uniform(3, 6)
        if not 0 < t < L: continue
        X, Y = x0 - (STEP - dx) * t, y - v * t + 2.5 * t * t / 2
        if Y > y + 4: continue
        if n % 2: C2.disc(c.rk, X, Y, r * 1.2, 1); C2.disc(c.rk, X - .5, Y - .6, r * .8, 2)
        else: c.disc(X, Y, r * .7, 3); c.disc(X - 2, Y + 1, r * .45, 2)
    cool(c, x - HW, x + HW); return c.out()
if __name__ == '__main__':
    F = [wave(i) for i in range(N4)]; ms = [50] * (N4 - 1) + [2000 / 60]; save('demon_ground_fire', F, ms, OW, False, '지면파 shockwave_fx, 바닥, 80틱 한 번')
    hot3 = [tuple(p) for p in PAL[4:]]; lo, hi, top = [], [], []
    for i, a in enumerate(F):
        m = np.zeros(a.shape[:2], bool)
        for p in hot3: m |= (a[..., :3] == p).all(-1) & (a[..., 3] > 0)
        xs = np.where(m.sum(0) >= 8)[0]; ys = np.where((a[:, 91:118, 3] > 0).any(1))[0]; top.append(OW[1] - ys[0]); len(xs) and (lo.append(xs[0] - OW[0]), hi.append(xs[-1] - OW[0]))
        e = a[..., 3] > 0; assert not (e[0].any() or e[-1].any() or e[:, 0].any() or e[:, -1].any()), i
    print('밝은 폭', min(lo), max(hi), '판정 ±%.1f' % HW, '높이', top)
    S = Image.new('RGB', (7 * 282, 170 * 1), (52, 44, 48))
    for q, k in enumerate((0, 1, 3, 8, 14, 24, 26)): z = Image.fromarray(F[k]).resize((280, 168), 0); S.paste(z, (q * 282, 0), z)
    S.save(f'{HERE}/sheet4.png')
