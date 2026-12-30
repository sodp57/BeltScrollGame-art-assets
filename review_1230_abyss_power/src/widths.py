"""밝은 색(심지 세 단계)이 칠해진 가로 범위 = 판정과 비교용. 발 기준 그림 px. 밝은 칸이 세로로 끊김 없이 8칸 이상인 줄만 셈(바닥 금·불티 제외)"""
import json, os, sys; sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/../fx/'
HOT = {(255, 184, 64), (255, 240, 180), (255, 253, 240), (255, 127, 69), (255, 210, 164), (255, 246, 236)}
def rng(n, a, b, dx=0, need=8):
    t = json.load(open(H + n + '/timing.json')); ox = t['origin_in_frame'][0]; e = np.cumsum(np.array(t['durations']) / 60 * 1000); L, R = 999, -999
    for k in range(len(e)):
        s = e[k - 1] if k else 0
        if e[k] <= a or s >= b: continue
        q = np.array(Image.open(f'{H}{n}/f{k:02d}.png').convert('RGBA')); m = np.zeros(q.shape[:2], bool)
        for c in HOT: m |= (q[..., :3] == c).all(-1) & (q[..., 3] > 0)
        run = np.zeros(m.shape[1], int); best = run.copy()
        for row in m: run = (run + 1) * row; best = np.maximum(best, run)
        x = np.nonzero(best >= need)[0]
        if len(x): L, R = min(L, x[0] - ox + dx), max(R, x[-1] - ox + dx)
    return int(L), int(R)
for n, a, b, dx, hit in (('demon_awake_axe_se', 700, 850, 0, (8, 62)), ('demon_axe_impact', 0, 200, 42, (22, 102)), ('demon_awake_slam_se', 200, 400, 0, (22, 102)), ('demon_charge_fire', 0, 400, 0, (-13, 38)), ('demon_pillar', 80, 380, 0, (-23, 23)), ('demon_pillar_front', 80, 380, 0, (-23, 23)), ('demon_bolt', 0, 400, 0, (-3, 3)),
                         ('abyss1_attack_se', 910, 1130, 0, (19, 65)), ('abyss1_sweep_se', 840, 940, 0, (11, 80)), ('abyss1_leap_impact', 0, 200, 41, (1, 47)), ('abyss1_charge_drag', 0, 280, 0, (-11, 32)), ('abyss1_pillar', 80, 380, 0, (-20, 20))): print(n, '판정', hit, '밝은 그림', rng(n, a, b, dx))
