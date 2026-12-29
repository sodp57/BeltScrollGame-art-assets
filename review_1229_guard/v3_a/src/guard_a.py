"""막기 다섯 단계: python guard.py  -> frames_a/<무기>/<단계>_fNN.png, body_a/, table_a.json"""
from fit import *
import json,math
def sh(m,dx,s):
    a=np.array(m);b=a.copy()
    if s: b[s:136]=a[0:136-s]; b[:s]=0
    return Image.fromarray(np.roll(b,dx,1))
MC=('mega_crush',7,(116.5,110.5));LO=('attack_1',9,(129,118));CR=('attack_1',10,(113,114));ST=('smash',10,(103,113));S9=('smash',9,(114,109))
# (몸, 무기 각도, 옆, 낮춤, ms)
MV=dict(
 raise_=[(ST,18,0,0,50),(CR,48,0,0,50),(MC,78,0,0,50)],
 hold=[(MC,66,0,0,220),(MC,66,0,1,180),(MC,66,0,1,220),(MC,66,0,0,180)],
 light=[(CR,56,5,5,50),(MC,74,-1,2,50),(MC,69,0,1,60)],
 heavy=[(LO,70,-5,2,60),(CR,84,-9,3,100),(CR,80,-10,4,90),(CR,62,-4,2,80),(MC,68,0,1,70)],
 lower=[(CR,40,0,0,50),(ST,12,0,0,60)])
CT=14   # 주먹에서 무기를 따라 부딪히는 거리
W=['long_c1','axe_a1','short_a1']
FACE={}
def body(r):
    (d,i,h),wa,dx,s,ms=r
    m=cand.body(d,i)
    return sh(m,dx,s)
def clean(m): return m
def hand(r): return r[0][2][0]+r[2],r[0][2][1]+r[3]
def frame(r,w): return J.layer(body(r),hand(r),r[1],False,w)
def contact(r):
    h=hand(r);a=math.radians(r[1]);return round(h[0]+.5+CT*math.cos(a)-96,1),round(h[1]+.5-CT*math.sin(a)-148,1)
if __name__=='__main__':
    T={}
    os.makedirs("body_a",exist_ok=True)
    for k,R in MV.items():
        T[k]=[dict(body='%s f%02d'%r[0][:2],deg=r[1],dx=r[2],sink=r[3],ms=r[4],hand=hand(r),contact=contact(r)) for r in R]
        for i,r in enumerate(R):
            body(r).save(f'body_a/{k}{i}.png')
            for w in W:
                os.makedirs('frames_a/'+w,exist_ok=True);frame(r,w).save(f'frames_a/{w}/{k.strip("_")}_f{i:02d}.png')
    json.dump(T,open('table_a.json','w'),indent=1)
    for k in T: print(k,sum(x['ms'] for x in T[k]),[x['contact'] for x in T[k]])
