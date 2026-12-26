"""슈퍼 피니셔 설치 재료(12/27, 미설치): 회색 원본 + 색표. usage: python sf_build.py <출력>
sfwave_<종류>_<등급>[_wind](+_back) 몸통, sfspark_<속성>_<등급>(+_back) 장식(종류 공용), sfswing_<종류>_<등급>[_wind] 기 모으기 + 베는 궤적"""
import sys; sys.dont_write_bytecode = True
import os
from multiprocessing import Pool
import wave_fx as F
M = F.RAMPS['none0']; EL = ['fire', 'ice', 'lightning', 'holy', 'poison', 'blood', 'none']
def job(a):
    f, *x = a; getattr(F, f)(*x[:5], **x[5])
if __name__ == '__main__':
    O = sys.argv[1]; J = []
    for c in ('long', 'short', 'axe'):
        for t in range(3):
            for e, suf in (('fire', ''), ('none', '_wind')):
                n = f"{c}_{'nrl'[t]}{suf}"; J += [('wave', c, t, e, 'sfwave_' + n, O, dict(part='body', R=M)), ('swing', c, t, e, 'sfswing_' + n, O, dict(R=M))]
    J += [('wave', 'long', t, e, f"sfspark_{e}_{'nrl'[t]}", O, dict(part='spark', R=M)) for e in EL for t in range(3) if t or e == 'none']
    with Pool(6) as p: p.map(job, J, 1)
    print(len(J), '작업')
