import sys
from g import *
import rig as SK
SK.K=LO.K=K
def strip(o): return {k:c for k,c in o.items() if not(c==K and any((k[0]+a,k[1]+b) not in o for a,b in((1,0),(-1,0),(0,1),(0,-1))))}
D=rim(BODY); PV={}
arm=lambda x,y:(109<=y<=117 and x<=94) or (118<=y<=128 and 83<=x<=91) or (129<=y<=138 and 87<=x<=95)
farm=lambda x,y:109<=y<=136 and x>=(109 if y<126 else 108)
head=lambda x,y:y<=97 or (y<=108 and x>=105)
tail=lambda x,y:122<=y<=140 and x<=81-(y-126)*.45 and not arm(x,y)
nfoot=lambda x,y:y>=140 and x<=92
ffoot=lambda x,y:y>=140 and x>92
nleg=lambda x,y:119<=y<=141 and x<=93 and not tail(x,y)
fleg=lambda x,y:121<=y<=141 and x>=98
def part(n,f,pv,ex=None,fill=()):
    o={k:c for k,c in D.items() if f(*k) and not(ex and ex(*k))}
    for (x0,x1,y0,y1,c) in fill:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                if f(x,y) or ex and ex(x,y): o.setdefault((x,y),RAMP[c])
    LO.RAW['g_'+n]=o; LO.L['g_'+n]=strip(o); LO.C['g_'+n]=pv; PV[n]=pv
part('head',head,(103,105)); part('arm',arm,(91,111)); part('farm',farm,(111,111))
part('tail',tail,(82,127),fill=((79,82,123,130,2),))
part('nfoot',nfoot,(81,141)); part('ffoot',ffoot,(101,141))
part('nleg',nleg,(89,123),ex=arm,fill=((84,84,120,134,2),(85,86,119,134,3),(87,88,119,131,5),(89,90,119,133,4),(91,91,120,134,3),(92,93,121,133,1)))
part('fleg',fleg,(104,124),ex=farm,fill=((107,110,122,132,2),))
body=lambda x,y:98<=y<=133 and x>=88 and x<=112 and not(y>=109 and x<=90 and y>=126) and (y<=121 or 92<=x<=100) or (109<=y<=124 and 88<=x<=108)
part('body',lambda x,y:body(x,y) and not head(x,y),(100,122),ex=lambda x,y:arm(x,y) or farm(x,y) or head(x,y),fill=((89,95,109,123,1),(108,111,109,120,2),(105,108,100,106,2),(92,95,109,118,2)))
R2=SK.R2
def pose(dx=0,dy=0,tilt=0,head=0,arm=0,farm=0,nleg=0,fleg=0,nfoot=0,ffoot=0,tail=0,near=IDLE,farw=None):
    """각도는 모두 절대(시계 방향 +). near/farw=(팔 각, 손가락 셋)"""
    O=PV['body']; base=(O[0]+dx,O[1]+dy)
    at=lambda p,o,B,a:(lambda v:(B[0]+v[0],B[1]+v[1]))(R2((p[0]-o[0],p[1]-o[1]),a))
    J={n:at(PV[n],O,base,tilt) for n in('head','arm','farm','nleg','fleg','tail')}
    J['nfoot']=at(PV['nfoot'],PV['nleg'],J['nleg'],nleg); J['ffoot']=at(PV['ffoot'],PV['fleg'],J['fleg'],fleg); J['body']=base
    A=dict(head=head,arm=arm,farm=farm,nleg=nleg,fleg=fleg,tail=tail,nfoot=nfoot,ffoot=ffoot,body=tilt)
    r=lambda p:at(p,O,base,tilt)
    im=Image.new('RGBA',(W,H)); p=im.load()
    own=set()
    def put(o,g=None):
        new=set()
        for (x,y),c in o.items():
            if not(0<=x<W and 0<=y<H): continue
            if g and c==K and (x,y) in own:     # 몸 안쪽 이음: 팔만 어두운 선, 나머지는 잇댐
                if g=='line': p[x,y]=RAMP[0]
                continue
            p[x,y]=c
            if g and c!=K: new.add((x,y))
        own.update(new)
    farw=farw or near
    put(wing(r(RF),r(AF),1,.5,farw[0],farw[1],1)); put(wing(r(RN),r(AN),-1,.8,near[0],near[1]))
    for n in('tail','ffoot','fleg','farm','nfoot','nleg','body','arm','head'):
        X,Y=round(J[n][0]),round(J[n][1]); put({(X+x,Y+y):c for (x,y),c in LO.rot('g_'+n,round(A[n]/3)*3%360).items()},'line' if n in('arm','farm') else 'in')
    return im
def standing(b=0):
    f=comp(wing(RF,AF,1,.5,80,(-66,-75,-84),1),wing(RN,AN,-1,.8,*IDLE),rim(BODY)); return f
# 날갯짓 8장: 올림 -> 펴서 내려침 -> 접으며 올림
FLAP=[(72,(58,28,0)),(58,(38,8,-24)),(32,(4,-24,-52)),(4,(-34,-56,-76)),(-8,(-50,-70,-88)),(24,(-66,-80,-94)),(54,(-52,-68,-84)),(74,(6,-24,-52))]
BOB=[1,2,0,-3,-5,-4,-2,0]
def fly(i,lift=15,**k):
    i%=8; b=BOB[i]; s=math.sin(i/8*2*math.pi)
    q=dict(dy=-lift+b,dx=0,tilt=15,head=3,arm=-6+3*s,farm=-12+3*s,nleg=33+5*s,fleg=42+5*s,nfoot=62+6*s,ffoot=70+6*s,tail=24+8*s,near=FLAP[i],farw=FLAP[i]); q.update(k); return pose(**q)
DIVE=[dict(dy=-10,dx=-4,tilt=-3,head=-3,arm=-45,farm=-60,nleg=15,fleg=30,nfoot=45,ffoot=60,tail=30,near=(72,(62,34,4)),farw=(72,(62,34,4))),
 dict(dy=-8,dx=2,tilt=39,head=15,arm=-51,farm=-66,nleg=63,fleg=72,nfoot=93,ffoot=102,tail=54,near=(62,(38,24,6)),farw=(62,(38,24,6))),
 dict(dy=-1,dx=6,tilt=24,head=9,arm=-39,farm=-54,nleg=-9,fleg=-24,nfoot=-3,ffoot=-6,tail=30,near=(58,(16,-14,-44)),farw=(58,(16,-14,-44)))]
if __name__=='__main__':
    show([SRC,standing()]+[fly(i) for i in range(8)]+[pose(**d) for d in DIVE],'f.png',4,(6,2,190,154),5)
    show([fly(2),fly(4),pose(**DIVE[1]),pose(**DIVE[2])],'z.png',10,(56,68,144,152),2)
