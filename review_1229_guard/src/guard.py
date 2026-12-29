"""막기 다섯 단계: python guard.py  -> frames/<무기>/<단계>_fNN.png, body/, table.json"""
from fit import *
import json,math
def sh(m,dx,s):
    a=np.array(m);b=a.copy()
    if s: b[s:136]=a[0:136-s]; b[:s]=0
    return Image.fromarray(np.roll(b,dx,1))
G0=('guard',0,(111,101));G1=('guard',1,(112,97));G2=('guard',2,(112,97));L2=('launcher',2,(114.5,102))
# (몸, 각도, 옆, 낮춤, ms)
MV=dict(
 raise_=[(G0,24,0,0,50),(G1,58,0,0,50),(G1,82,0,0,50)],
 hold=[(G2,72,0,0,220),(G2,72,0,1,180),(G2,72,0,1,220),(G2,72,0,0,180)],
 light=[(G2,88,-1,0,50),(G2,64,0,0,50),(G2,76,0,0,60)],
 heavy=[(L2,86,-4,0,60),(L2,82,-10,1,100),(L2,76,-10,1,90),(G2,64,-4,2,80),(G2,76,0,1,70)],
 lower=[(G1,52,0,0,50),(G0,20,0,0,60)])
CT=14   # 주먹에서 무기를 따라 부딪히는 거리
W=['long_c1','axe_a1','short_a1']
FACE={}
def body(r):
    (d,i,h),wa,dx,s,ms=r
    m=cand.body(d,i)
    if d=='launcher': m=clean(m)
    return sh(m,dx,s)
def clean(m): return m
def hand(r): return r[0][2][0]+r[2],r[0][2][1]+r[3]
def frame(r,w): return J.layer(body(r),hand(r),r[1],False,w)
def contact(r):
    h=hand(r);a=math.radians(r[1]);return round(h[0]+.5+CT*math.cos(a)-96,1),round(h[1]+.5-CT*math.sin(a)-148,1)
if __name__=='__main__':
    T={}
    os.makedirs('body',exist_ok=True)
    for k,R in MV.items():
        T[k]=[dict(body='%s f%02d'%r[0][:2],deg=r[1],dx=r[2],sink=r[3],ms=r[4],hand=hand(r),contact=contact(r)) for r in R]
        for i,r in enumerate(R):
            body(r).save(f'body/{k}{i}.png')
            for w in W:
                os.makedirs('frames/'+w,exist_ok=True);frame(r,w).save(f'frames/{w}/{k.strip("_")}_f{i:02d}.png')
    json.dump(T,open('table.json','w'),indent=1)
    for k in T: print(k,sum(x['ms'] for x in T[k]),[x['contact'] for x in T[k]])
