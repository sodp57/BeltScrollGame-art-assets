"""심연 강화 설치본 준비: 시안(fx/) → C:/temp/qa56v/render. 게임에 맞추는 것만 바꿈(그림 내용 그대로).
- 공격 궤적 넷: 몸과 같은 중심(발 = 가운데에서 아래로 88)이 되게 투명 여백만 더함
- demon_bolt: 게임이 탄을 캔버스 가운데에 놓으므로 불덩이 중심이 가운데가 되게 여백
- 길이 0인 장은 뺌(게임에서 안 보이는 장)
- fire_track은 헬 하운드가 옛 그림을 쓰므로 demon_fire_track으로
- demon_bolt_d15/_d30/_d45: 시안의 탄 코드를 기울여 그림"""
import sys, os, json, glob, shutil; sys.dont_write_bytecode = True
import numpy as np; from PIL import Image
S = 'C:/GameDev/BeltScrollGame-art-assets/review_1230_abyss_power'; O = 'C:/temp/qa56v/render'
shutil.rmtree(O, ignore_errors=True); os.makedirs(O)
TRAIL = {'demon_awake_axe_se', 'demon_awake_slam_se', 'abyss1_attack_se', 'abyss1_sweep_se'}
def write(n, F, dur, org, meta):
    d = f'{O}/{n}'; os.makedirs(d); h, w = F[0].shape[:2]
    for i, a in enumerate(F): Image.fromarray(a).save(f'{d}/f{i:02d}.png')
    m = dict(meta, animation=n, durations=dur, duration_ms=round(sum(dur) / .06, 1), frame_size=[w, h], origin_in_frame=list(org)); json.dump(m, open(d + '/timing.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    assert not F[-1][..., 3].any() or m['loop'] or n == 'demon_ground_fire', (n, '마지막 장이 비지 않음'); assert set(np.unique(np.array(F)[..., 3])) <= {0, 255}, (n, '반투명')
    print(n, len(F), (w, h), org, sum(dur))
def recanvas(F, org, w, h, no): dx, dy = no[0] - org[0], no[1] - org[1]; H, W = F[0].shape[:2]; assert dx >= 0 and dy >= 0 and dx + W <= w and dy + H <= h, (dx, dy, W, H, w, h); return [np.pad(a, ((dy, h - H - dy), (dx, w - W - dx), (0, 0))) for a in F]
for d in sorted(glob.glob(S + '/fx/*/')):
    n = os.path.basename(d[:-1]); m = json.load(open(d + 'timing.json', encoding='utf8')); F = [np.array(Image.open(p).convert('RGBA')) for p in sorted(glob.glob(d + 'f*.png'))]; D = m['durations']; assert len(F) == len(D)
    K = [i for i, t in enumerate(D) if t > 0]; F, D = [F[i] for i in K], [D[i] for i in K]; (ox, oy), (h, w) = m['origin_in_frame'], F[0].shape[:2]
    if n in TRAIL: hw = max(ox, w - ox); hh = max(oy - 88, h - oy + 88); F = recanvas(F, (ox, oy), 2 * hw, 2 * hh, (hw, hh + 88)); ox, oy = hw, hh + 88
    if n == 'demon_bolt': hw = max(ox, w - ox); F = recanvas(F, (ox, oy), 2 * hw, h, (hw, h // 2)); ox = hw
    write({'fire_track': 'demon_fire_track'}.get(n, n), F, D, (ox, oy), m)
os.chdir(S + '/src'); sys.path.insert(0, S + '/src'); import power2 as P
from math import pi, sin, cos, radians
def bolt_a(i, deg, n=8):
    W, H = 2 * 104, 2 * int(32 + 78 * sin(radians(deg))); c = P.C2(W, H); x, y = W / 2, H / 2; p = 2 * pi * i / n; T = radians(deg); C, Sn = cos(T), sin(T); r = lambda u, v: (x + u * C - v * Sn, y + u * Sn + v * C)
    for q, (dy, L, w) in enumerate(((0, 84, 15), (-7, 62, 8), (7, 66, 8))): X, Y = r(4, dy); P.jet(c, X, Y, SGN * T + pi + .05 * sin(p + q * 2), L * (1 + .08 * sin(p * 2 + q)), w, 4, -p + q * 2)
    d = np.hypot(c.X - x, c.Y - y); P.paint(c, d < 17.5 + 1.6 * np.sin(np.arctan2(c.Y - y, c.X - x) * 5 - p), 1 - d / 18.5, 5); X, Y = r(3, 0); c.disc(X, Y, 11, 5); X, Y = r(5, -.5); c.disc(X, Y, 6 + .8 * sin(p * 2), 6)
    for k in range(6): t = (i / n + k * .37) % 1; X, Y = r(-30 - 66 * t, (k % 3 - 1) * 13 + 4 * sin(t * 6 + k)); c.disc(X, Y, 1.7 * (1 - t) + .5, 4 if t < .4 else 3 if t < .7 else 2)
    return c.out()
SGN = 1
def tail(a): ys, xs = np.nonzero(a[..., 3]); return ys[xs < a.shape[1] * .3].mean() - a.shape[0] / 2
if tail(bolt_a(0, 30)) > 0: SGN = -1
assert tail(bolt_a(0, 30)) < -10
m = json.load(open(S + '/fx/demon_bolt/timing.json', encoding='utf8'))
z = np.pad(P.bolt(0), ((0, 0), (0, 68), (0, 0))); print('0도 재현 차이 px', int((bolt_a(0, 0) != z).any(-1).sum()))
for g in (15, 30, 45): F = [bolt_a(i, g) for i in range(8)]; assert not any(f[0].any() or f[-1].any() or f[:, 0].any() for f in F), g; write(f'demon_bolt_d{g}', F, [3] * 8, (F[0].shape[1] // 2, F[0].shape[0] // 2), dict(m, note=f'demon_bolt {g}도'))
I = Image.new('RGB', (4 * 420, 500), (52, 44, 48))
for q, n in enumerate(('demon_bolt', 'demon_bolt_d15', 'demon_bolt_d30', 'demon_bolt_d45')): z = Image.open(f'{O}/{n}/f02.png'); z = z.resize((z.width * 2, z.height * 2), 0); I.paste(z, (q * 420, 250 - z.height // 2), z)
I.save('C:/temp/qa56v/bolts.png')
