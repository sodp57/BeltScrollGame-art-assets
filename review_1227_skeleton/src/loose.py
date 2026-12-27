"""떨어진 부위 그림(온전한 두개골·빈 투구·온전한 칼) + 도트 회전(3배 Scale2x 세 번 → 돌림 → 외곽선 다시)"""
import math,functools
from parts import *
A=dict(K=K,a=(68,55,51,255),b=(96,77,66,255),c=(124,103,85,255),d=(143,127,108,255),e=(169,150,122,255),f=(191,176,146,255),g=(216,204,172,255),h=(243,237,205,255),w=(237,244,240,255),i=(37,31,36,255),s=(78,85,101,255),t=(127,137,149,255),u=(194,212,215,255),E=(83,204,204,255),F=(194,250,244,255))
SK="""
....KKKKKK.....
..KKfghhgfKK...
.KfghhhhhggfK..
.KghhhhhhhggfK.
KfghhhhhhhhggK.
KfghhhhhhhhggK.
KefghhhhhhhgfgK
KefgKKKhhhKKKgK
KdfKK1KKhKK1KfK
.KefKKKghgKKKgK
.KdegghhKKhhggK
..KdfghhKKhhgK.
...KdefhhhhhgK.
...KKwKwKwKwK..
...KdKwKwKwKwK.
...KdeKKKKKKK..
....KdfgggfK...
.....KKKKKK....""".strip('\n').split('\n')
def ascii_(t,ox,oy): return {(ox+x,oy+y):A[c] for y,r in enumerate(t) for x,c in enumerate(r) if c in A}
def sword():
    o={}
    def r(x0,x1,y0,y1,c):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1): o[x,y]=A[c]
    r(0,3,-2,1,'c'); r(1,2,-2,-1,'e'); r(4,13,-1,0,'b'); r(4,13,-1,-1,'d')
    for x in(6,9,12): o[x,-1]=o[x,0]=A['a']
    r(14,16,-5,4,'c'); r(14,14,-5,4,'e'); r(16,16,-4,4,'b')
    for x in range(17,57):
        for y,c in zip(range(-3,2),'wuust'):
            if x>=53 and (y+3<(x-52)*.6 or 1-y<(x-53)*.2): continue
            o[x,y]=A[c]
    return o
def merge(*n): 
    o={}
    for k in n: o.update(PT[k])
    return o
def strip(o):
    """바깥 외곽선(검정)을 벗김"""
    out={k for k in o if o[k]==K and any((k[0]+a,k[1]+b) not in o for a,b in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)))}
    return {k:c for k,c in o.items() if k not in out}
helm=dict(PT['helmet'])
for y in range(86,93):
    for x in range(94,107):
        if (x,y) not in helm and not(y>=90 and x<96): helm[x,y]=A['i'] if y<91 else A['a']
fh=merge('farm'); fh.update({k:c for k,c in PT['hand'].items() if k[0]>=76 and not(k[0]>=82)})
RAW=dict(far_low=merge('far_shin','far_foot'),far_thigh=PT['far_thigh'],far_arm={k:c for k,c in PT['far_arm'].items() if k!=(110,123)},near_leg=PT['near_leg'],hip={k:c for k,c in PT['hip'].items() if c!=A['w']},
  torso={k:c for k,c in PT['torso'].items() if k[0]<=104},uarm=PT['uarm'],farm=fh,helmet=helm,helmo=PT['helmet'],sword=sword())
for e,c in(('',"K"),('1','E'),('2','F')): RAW['skull'+e]=ascii_([r.replace('1',c) for r in SK],93,79)
L={n:strip(o) for n,o in RAW.items()}
def cen(o): xs=[k[0] for k in o]; ys=[k[1] for k in o]; return (min(xs)+max(xs)+1)/2,(min(ys)+max(ys)+1)/2
C={n:cen(o) for n,o in L.items()}
C['helmo']=C['helmet']
HOME={n:C[n]+(0,) for n in L}; HOME['sword']=(97.5,130.5,22)      # 칼은 눕혀 그려 두었으니 손에 쥔 자리·각도
def s2(o):
    n={}
    for (x,y),c in o.items():
        for i in(0,1):
            for j in(0,1): n[2*x+i,2*y+j]=c
    for (x,y) in list(set(o)|{(x+a,y+b) for x,y in o for a,b in((1,0),(-1,0),(0,1),(0,-1))}):
        u,d,l,r=o.get((x,y-1)),o.get((x,y+1)),o.get((x-1,y)),o.get((x+1,y))
        if u!=d and l!=r:
            for (i,j),v,t in(((0,0),l==u,l),((1,0),u==r,r),((0,1),l==d,l),((1,1),d==r,r)):
                if v:
                    if t is None: n.pop((2*x+i,2*y+j),None)
                    else: n[2*x+i,2*y+j]=t
    return n
@functools.lru_cache(None)
def big(n): return s2(s2(s2(L[n])))
@functools.lru_cache(None)
def rot(n,a):
    """a도(시계 방향) 돌린 그림: 중심 기준 {(dx,dy):색}, 외곽선 포함"""
    B=big(n); cx,cy=C[n]; r=int(max(math.hypot(x-cx,y-cy) for x,y in L[n]))+2; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); o={}
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            c=B.get((math.floor((cx+ca*x+sa*y)*8),math.floor((cy-sa*x+ca*y)*8)))
            if c: o[x,y]=c
    for (x,y),c in L[n].items():                                                # 한 점짜리 눈빛은 돌린 뒤 다시 찍음
        if c in(A['E'],A['F']):
            u,v=x+.5-cx,y+.5-cy; o[math.floor(ca*u-sa*v+.5),math.floor(sa*u+ca*v+.5)]=c
    for (x,y) in list(o):
        for q in((x+1,y),(x-1,y),(x,y+1),(x,y-1)): o.setdefault(q,K)
    return o
def bottom(n,a): return max(y for x,y in rot(n,a))
if __name__=='__main__':
    S=Image.new('RGBA',(330,250),(60,64,80,255)); p=S.load()
    for i,n in enumerate(['skull1','helmet','torso','hip','uarm','farm','far_arm','far_thigh','far_low','near_leg','sword']):
        for j,a in enumerate((0,35,80,150)):
            for (x,y),c in rot(n,a).items():
                X,Y=15+i*28+(10 if i==10 else 0)+x,30+j*62+y
                if 0<=X<330 and 0<=Y<250: p[X,Y]=c
    S.resize((1650,1250),0).save('loose.png')
