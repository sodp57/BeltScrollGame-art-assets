"""12/29 가드 이펙트 시안. 종류 = 모양, 세기 = 크기·불꽃 수·길이, 속성 = 색 + 튀는 입자(따로 겹침). usage: python guard_fx.py <출력 폴더(BSG 밖)>
기준점 = 칼과 공격이 닿은 점, 공격은 오른쪽에서 옴(왼쪽 보기는 flip). 1px = 화면 3px, 반투명 없음"""
import sys,os,math,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../v2/src'); import v2_fx as X; import numpy as np
px,new=X.px,X.new; TAU=math.tau
h=lambda *c:[tuple(int(v[i:i+2],16) for i in(0,2,4)) for v in c]
EL={'none':h('ffffff','dcdfe3','9ea3aa','6d727a'),'fire':h('fff4c8','ffc24a','f06a20','8e2412'),'ice':h('ffffff','c4f0ff','66bff0','2f63b8'),'lightning':h('ffffff','fff27a','8fb0ff','4a4ad0'),'poison':h('f4ffc0','b6e84a','5fae2c','2c5a24'),'dark':h('f6e4ff','c98cff','8040d8','381a70')}
ANG=float(os.environ.get('ANG',-20))   # 베기 자국 각도(-=오른쪽 위로). 처음 시안은 -52, 새 막기 자세의 칼(56~70°)과 나란해 눕힘
KIND=('slash','blunt','pierce','shot','magic'); SZ={'s':(.62,5,5),'m':(1.0,9,7),'l':(1.55,16,10)}      # 배율, 불꽃 수, 장 수(2틱씩)
def seg(a,x0,y0,x1,y1,w,c):
    n=int(max(abs(x1-x0),abs(y1-y0))*2)+1
    for i in range(n+1):
        u=i/n; t=w*math.sin(math.pi*min(1,max(0,u)))**.7; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy) or 1
        for j in np.arange(-t,t+.1,.5): px(a,x0+dx*u-dy/L*j,y0+dy*u+dx/L*j,c)
def ring(a,o,rx,ry,w,c,t0=0,t1=TAU):
    n=int(max(rx,ry)*9)+4
    for i in range(n):
        q=t0+(t1-t0)*i/n
        for j in np.arange(0,w,.5): px(a,o[0]+(rx-j)*math.cos(q),o[1]+(ry-j)*math.sin(q),c)
def burst(kind,size,p):
    k,ns,N=SZ[size]; W=H=int(76*k)//2*2+20; o=(W//2,H//2); R=random.Random(KIND.index(kind)*7+ns); F=[]
    cone={'slash':(-2.1,1.1),'blunt':(-math.pi,math.pi),'pierce':(-2.6,-.0),'shot':(-1.25,1.25),'magic':(-1.4,1.4)}[kind]   # 튀는 방향(0=공격이 온 쪽)
    S=[(R.uniform(*cone),R.uniform(.55,1.0),R.uniform(2,6)) for _ in range(ns)]
    for f in range(N):
        a=new(W,H); t=f/(N-1); e=1-(1-t)**2.2; hot=max(0,1-t*2.4)
        if kind=='slash':                                  # 칼날을 긁고 지나간 비스듬한 선
            if t<.6:
                l=22*k; q=math.radians(ANG); s0=-.9+1.2*t; s1=min(1,-.1+3*t+.6)
                for w,c in((2.6,p[2]),(1.7,p[1]),(.8,p[0])): seg(a,o[0]+l*s0*math.cos(q),o[1]+l*s0*math.sin(q),o[0]+l*s1*math.cos(q),o[1]+l*s1*math.sin(q),w*k**.5*(1-t*1.3),c)
        if kind=='blunt':                                  # 둥근 충격 + 굵은 조각
            r=(4+9*e)*k
            if t<.6: ring(a,o,r*.8,r,max(.5,(3.2-4*t)*k**.6),p[1] if t<.35 else p[2]); t<.4 and ring(a,o,r*.8-1.5*k,r-1.5*k,max(.5,1.4*k),p[0])
            if t<.3:
                for w,c in((6.5,p[1]),(4.5,p[0])): seg(a,o[0]-w*k*.5,o[1],o[0]+w*k*.5,o[1],w*k,c)
        if kind=='pierce':                                 # 한 점에 꽂힌 가는 별 + 옆으로 비껴 나간 줄
            if t<.6:
                m=(1-t*1.4)
                for w,c in((2.0,p[2]),(1.2,p[1]),(.5,p[0])): seg(a,o[0]-7*k*m,o[1],o[0]+25*k*m,o[1],w*k**.5*m,c); seg(a,o[0],o[1]-11*k*m,o[0],o[1]+11*k*m,w*.8*k**.5*m,c)
        if kind=='shot':                                   # 부딪혀 납작해진 뒤 깨져 흩어짐
            if t<.3:
                for w,c in((3.4,p[2]),(2.3,p[1]),(1.1,p[0])): seg(a,o[0]+2,o[1]-10*k,o[0]+2,o[1]+10*k,w*k**.7,c)
            for i in range(5):
                q=-1.1+i*.55; r=(4+17*e)*k; z=2.4*k**.6*(1-t)
                if z>.4: [px(a,o[0]+r*math.cos(q)+u,o[1]+r*math.sin(q)+v+5*t*t*k,p[1] if u<=0 and v<=0 else p[2]) for u in np.arange(-z,z,.5) for v in np.arange(-z,z,.5) if abs(u)+abs(v)<=z]
        if kind=='magic':                                  # 몸 앞에 휘어진 막 + 번지는 물결
            for i,(d,c) in enumerate(((0,p[0]),(.16,p[1]),(.32,p[2]))):
                u=t-d
                if 0<=u<.62: r=(9+17*u)*k; ring(a,(o[0]-7*k,o[1]),r,r*1.25,max(.5,(2.2-2.6*u)*k**.5),c,-1.15+u,1.15-u)
        for q,v,l in S:                                    # 불꽃
            r0=(4+26*v*e)*k; l=l*k**.6*(1-t)
            if t<.95 and l>.6:
                y=6*t*t*k
                for i in range(int(l)+1): px(a,o[0]+(r0-i)*math.cos(q),o[1]+(r0-i)*math.sin(q)+y,p[0] if hot>.4 and i==0 else p[1] if i<l*.5 else p[2])
        if f==N-1: a=new(W,H)
        F.append(a)
    return F,[2]*(N-1)+[1],o
def element(el,size):
    """속성 입자: 불씨가 떠오름 / 얼음 조각이 떨어짐 / 번개 가지 / 독 방울이 떨어짐 / 검은 연기가 말려 오름"""
    k,ns,_=SZ[size]; p=EL[el]; N=12; W=H=int(84*k)//2*2+24; o=(W//2,H//2); R=random.Random(ns); F=[]; n=max(4,ns*2//3)
    Q=[(R.uniform(-3,20)*k,R.uniform(-12,9)*k,R.random(),R.uniform(.6,1)) for _ in range(n)]
    for f in range(N):
        a=new(W,H); t=f/(N-1)
        for i,(x,y,s,v) in enumerate(Q):
            u=t*1.15-s*.15
            if not 0<=u<1: continue
            X0,Y0=o[0]+x*(1+.5*u),o[1]+y
            if el=='fire': z=(1-u)*3.6*k**.5; yy=Y0-20*k*u*v; [px(a,X0+1.5*math.sin(u*7+i)+c,yy+d,p[0] if d>0 and u<.35 else p[1] if u<.55 else p[2] if u<.8 else p[3]) for c in np.arange(-z/2,z/2+.1,.5) for d in np.arange(-z,z*.6,.5) if abs(c)<=(z*.6-d*.0)/2+.3 and d>-z+abs(c)*2]
            elif el=='ice': yy=Y0-6*k*u+24*k*u*u; r=(3.4-2.2*u)*k**.5; [px(a,X0+c,yy+d,p[0] if c+d<-r*.3 else p[1] if c<=0 else p[2]) for c in np.arange(-r,r+.1,.5) for d in np.arange(-r*1.6,r*1.6+.1,.5) if abs(c)*1.6+abs(d)<=r*1.6]
            elif el=='poison': yy=Y0-9*k*u+26*k*u*u; r=(2.3-1.2*u)*k**.5; [px(a,X0+c,yy+d,p[1] if c+d<0 else p[2]) for c in np.arange(-r,r+.1,.5) for d in np.arange(-r,r+.1,.5) if c*c+d*d<=r*r+.3]; px(a,X0,yy-r-1,p[3])
            elif el=='dark': yy=Y0-15*k*u*v; r=(.8+1.9*math.sin(u*math.pi))*k**.5; [px(a,X0+3*math.sin(u*5+i*2)+c,yy+d,p[3] if c*c+d*d>r*r*.45 else p[2] if u>.4 else p[1]) for c in np.arange(-r,r+.1,.5) for d in np.arange(-r,r+.1,.5) if c*c+d*d<=r*r]
        if el=='lightning' and f<9 and f%3!=2:
            for i in range({'s':2,'m':3,'l':5}[size]):
                r=random.Random(i*31+f//3*7+ns); q=-1.5+3.0*(i+.5)/{'s':2,'m':3,'l':5}[size]+r.uniform(-.3,.3); x,y=o
                for j in range(4):
                    nx=x+7*k*math.cos(q+r.uniform(-.8,.8)); ny=y+7*k*math.sin(q+r.uniform(-.8,.8)); seg(a,x,y,nx,ny,1.0*k**.4,p[2]); seg(a,x,y,nx,ny,.3,p[0] if f<5 else p[1]); x,y=nx,ny
        if f==N-1: a=new(W,H)
        F.append(a)
    return F,[2]*(N-1)+[1],o
if __name__=='__main__':
    O=sys.argv[1]; assert 'GameDev/BeltScrollGame/' not in O.replace('\\','/')+'/'
    W=sys.argv[2:] or [*KIND,'el']                       # 종류별로 나눠 동시에 돌릴 수 있음
    for kd in W:
        for z in SZ:
            for e in EL:
                if kd!='el': F,D,o=burst(kd,z,EL[e]); X.save(O,f'guard_{kd}_{z}'+('' if e=='none' else '_'+e),F,D,o,False,'가드 모양')
                elif e!='none': F,D,o=element(e,z); X.save(O,f'guard_el_{e}_{z}',F,D,o,False,'속성 입자. 가드 모양 위에 겹침')
