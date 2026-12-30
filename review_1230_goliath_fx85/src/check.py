"""배율 1 = 지금 게임과 같은지, 줄인 몸이 발 기준 .85배 자리인지, 85% 이펙트 상자"""
import glob,json
import numpy as np
from PIL import Image
V='C:/GameDev/BeltScrollGame/art_preview/vfx/'; A='C:/GameDev/BeltScrollGame/art_preview/enemy_v2/goliath_v5/'; B='C:/GameDev/BeltScrollGame-art-assets/review_1230_goliath_size/frames_85/'
al=lambda p:np.array(Image.open(p).convert('RGBA'))
def ink(D,n):
    an=json.load(open(D+'/vfx_anchors.json')); w,h,ax,ay=an[n] if n in an else (192,208,96,196); z=np.any([al(p)[...,3]>0 for p in glob.glob(f'{D}/{n}/f*.png')],0); y,x=np.where(z); return x.min()-ax,y.min()-ay,x.max()+1-ax,y.max()+1-ay
for k,ns in dict(b='thrust_se drill_wind drill_spin drill_spin_end slam drill_dust overheat roar_wave quake_blast'.split(),j='jet_ready jet_flame jet_blast'.split(),l=['dive_land']).items():
    for n in ns:
        n='goliath5_'+n; a=sorted(glob.glob(V+n+'/f*.png')); b=sorted(glob.glob(f'C:/temp/gol85/one/{k}/{n}/f*.png')); c=glob.glob(f'C:/temp/gol85/s85/{k}/{n}/f*.png')
        print('%-24s'%n,'1.0=설치본' if len(a)==len(b) and all((al(p).tobytes()==al(q).tobytes()) for p,q in zip(a,b)) else '1.0 다름!',len(a),len(c),*[tuple(map(int,ink(f'C:/temp/gol85/{d}/{k}',n))) for d in ('one','s85')])
m=[]
for p in sorted(glob.glob(A+'*/f*.png')):
    p=p.replace('\\','/'); 
    try: a,b=al(p)[...,3]>0,al(B+p[len(A):])[...,3]>0
    except FileNotFoundError: print('없음',p[len(A):]); continue
    f=lambda z:np.array([*(np.nonzero(z.any(0))[0][[0,-1]]+(0,1)-96),*(np.nonzero(z.any(1))[0][[0,-1]]+(0,1)-196)])
    m.append((float(np.abs(f(a)*.85-f(b)).max()),p[len(A):]))
print('프레임',len(m),'상자 어긋남 최대',max(m))
