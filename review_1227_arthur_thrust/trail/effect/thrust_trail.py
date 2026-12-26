"""찌르기 궤적을 새 칼 자리에 맞춤(finisher_trail.py를 고치지 않고 값만 바꿔 부름). BSG에는 쓰지 않음.
usage: python thrust_trail.py <몸 폴더(command_wave_se, super_finisher_se)> <출력 폴더>"""
import sys; sys.dont_write_bytecode = True
import os, json, math, shutil
import numpy as np
from PIL import Image
sys.path.insert(0, 'C:/GameDev/BeltScrollGame/art_preview/vfx/tools')
import se_trail as S, finisher_trail as F
SRC = F.HERO; BODY, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
# review_1227_arthur_thrust/table.md: 가까운 주먹, 각도, 칼끝(발에서 앞)
T = [((95.5, 108.8), 3, 44), ((122, 107.5), 5, 70), ((135, 107.3), 6, 83), ((134.5, 108.3), 5, 82)]
USE = {'command_wave_se': 3, 'super_finisher_se': 0}          # 찌르기 네 장이 시작하는 장
for m, s in USE.items():
    p = json.load(open(f'{SRC}/{m}/blade_path.json', encoding='utf-8'))
    for i, ((hx, hy), deg, fwd) in enumerate(T):
        a = math.radians(deg); tx = 96 + fwd - 1; ty = hy - math.tan(a) * (tx - hx); f = next(q for q in p if q['frame'] == s + i)
        f.update(deg=float(deg), hand=[hx, hy], tip=[round(tx, 1), round(ty, 1)], guard=[round(tx - 41 * math.cos(a), 1), round(ty + 41 * math.sin(a), 1)])
    json.dump(p, open(f'{BODY}/{m}/blade_path.json', 'w', encoding='utf-8'), indent=1)
F.HERO = S.HERO = BODY; F.VFX = S.VFX = OUT; os.makedirs(OUT + '/_review', exist_ok=True)
old = F.wide_extras
def shear(a, x0, k):                                          # 칼끝을 중심으로 열을 밀어 창·바람을 칼 쪽으로 절반만 기울임(기공파는 수평)(도트가 흐려지지 않음)
    b = np.zeros_like(a)
    for x in range(a.shape[1]):
        d = int(round(-(x - x0) * k)); c = a[:, x]
        if d >= 0: b[d:, x] = c[:len(c) - d]
        else: b[:d, x] = c[-d:]
    return b
def extras(name, path, n):
    OP, TR = old(name, path, n)
    for i, k in enumerate(range(USE[name] + 1, USE[name] + (5 if name == 'command_wave_se' else 4))):
        q = min(k, USE[name] + 3); x0 = path[q]['tip'][0] + F.DXW; t = math.tan(math.radians(path[q]['deg'] * .5)); OP[k] = Image.fromarray(shear(np.array(OP[k]), x0, t)); TR[k] = shear(TR[k], x0, t)
        TR[k][F.widen(np.dstack([F.body_mask(name, k).astype(np.uint8)] * 4))[..., 0] > 0] = 0      # 바람은 몸 뒤로: 얼굴을 지나가지 않게
    return OP, TR
F.wide_extras = extras
sys.argv = ['x', 'command_wave_se', 'super_finisher_se']; F.main()
