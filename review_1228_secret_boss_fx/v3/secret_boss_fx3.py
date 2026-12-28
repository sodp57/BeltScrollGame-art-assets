"""12/28 3차: 번쩍 두 안(sboss_eye_flash_a·_b), 큰 참격 3번(sboss_slash_1·2·3), 거합(sboss_iai·sboss_iai_sheath). 일섬·평소 안광은 secret_boss_fx.py(통과, 바꾸지 않음).
usage: python secret_boss_fx3.py <출력 폴더(BSG 밖)>"""
import sys,math,random
import numpy as np
from secret_boss_fx import *
def multi(a,L,cols):
    """L=[(p0,p1,반폭,pk)]. 테두리부터 겹쳐 그려 여러 줄이 한 덩어리로 갈라져 보임"""
    for k in range(len(cols)-1,-1,-1):
        for p0,p1,w,pk in L:
            if w>0: cut(a,p0,p1,w,[cols[k]],pk=pk)
# ---------- 번쩍: 20틱 = 모임 6 → 터짐 6 → 잔광 8
def ray(a,o,an,l,w,cols,back=1.0,pk=.5):
    c,s=math.cos(math.radians(an)),math.sin(math.radians(an)); cut(a,(o[0]-l*back*c,o[1]-l*back*s),(o[0]+l*c,o[1]+l*s),w,cols,pk=back/(1+back))
def gather(a,o,r,l,col,angs):
    for an in angs:
        t=math.radians(an); shard(a,o[0]+r*math.cos(t),o[1]+r*.7*math.sin(t),l,math.atan2(.7*math.sin(t),math.cos(t)),col)
def drip(a,o,q,k=1.0):                          # 잔광: 눈에서 뺨을 타고 뒤로 흘러내림(굵은 한 줄 + 가는 한 줄), q 0→1
    for x0,ln,dl,th in((-4,13,.2,0),(0,22,0,1.3)):
        u=max(0,q-dl); n=ln*min(1,u*2.4)*k; top=ln*max(0,u-.5)*1.5*k
        for i2 in range(int(top)*2,int(n)*2+1):
            i=i2/2; s=i/ln; t=th*(1-s)**.6*(1 if q<.9 else .5); x=o[0]+x0-9*s**1.6
            for j in np.arange(-t,t+.01,.5): put(a,x+j,o[1]+i,(WH if s<.12 and q<.5 else PK) if s<.4 and q<.7 and abs(j)<=.6 else CR if s<.8 and q<1 else DK)
    if q<.95: put(a,*o,WH); put(a,o[0]+1,o[1],PK)


def flash(out):
    W,H,o=129,89,(64,44)
    for tag in 'ab':
        F=[];D=[]
        for r,l,c,d in((22,9,DK,2),(13,7,CR,2)):
            a=new(W,H); gather(a,o,r,l,c,(-160,-115,-65,-20,25,70,115,160)); put(a,*o,PK); put(a,o[0]+1,o[1],CR); F.append(a);D.append(d)
        a=new(W,H); put(a,*o,WH); F.append(a); D.append(2)                                   # 한 점으로 꺼짐
        if tag=='a':                                                                          # 비스듬한 긴 빛줄기
            for l,w,d in((58,4.2,2),(52,2.8,2),(40,1.6,2)):
                a=new(W,H); ray(a,o,62,l*.38,w*.6,[(.4,WH),(1,CR)],.8); ray(a,o,-24,l,w,HOT(),.8)
                if w>2: ray(a,o,-24,l*.5,w*.62,[(1,WH)],.7); gather(a,o,l*.36,5,CR,(-70,-5,110,175))
                F.append(a);D.append(d)
        else:                                                                                 # 눈이 검게 갈라지고 빛이 앞으로 달림
            for l,w,g,d in((50,4.6,-.5,2),(56,3.4,.25,2),(50,1.8,.9,2)):
                a=new(W,H); ray(a,o,-7,l+3,w+1.3,[(1,CR)]); ray(a,o,-7,l,w,[(1,BK)]); x,y=o[0]+l*g*math.cos(math.radians(7)),o[1]-l*g*math.sin(math.radians(7))
                ray(a,(x,y),-7,15,2.2,[(.6,WH),(1,PK)]); ray(a,(x,y),83,9 if w>2 else 5,1.2,[(.5,WH),(1,PK)]); put(a,*o,WH); F.append(a);D.append(d)
        for q in(.3,.6,.85,1.05):
            a=new(W,H)
            if tag=='a':
                if q<.5: ray(a,o,-24,26,.8,[(1,CR)],.6)
                drip(a,o,q)
            else:                                                                             # 잔광이 뒤로 길게 날리며 흘러내림
                n=30*(1-q*.35)
                for i in range(int(20*max(0,q-.5)),int(n)):
                    s=i/n; y=o[1]+8*q*s*s+1.4*math.sin(q*5-s*6)*s
                    for j in range(-1 if s<.5 and q<.7 else 0,1): put(a,o[0]-i,y+j,PK if s<.2 and q<.5 else CR if s<.65 and q<.9 else DK)
                drip(a,o,q*.8,.7)
            F.append(a);D.append(2)
        save(out,'sboss_eye_flash_'+tag,F,D,o,False,'발도 직전 번쩍 '+tag.upper()+'안: 모임 6틱(마지막 2틱 한 점) → 터짐 6 → 잔광 8. 기준 = 눈')
# ---------- 큰 참격 3번: 사선 ↘, 반대 사선 ↗, 가로 마무리
SL={1:dict(p=((26,14),(236,142)),w=11,seed=11,nb=4),2:dict(p=((22,146),(238,20)),w=11,seed=4,nb=4),3:dict(p=((-4,92),(284,80)),w=12.5,seed=23,nb=6)}
def slashes(out):
    W,H,o=280,176,(22,132)
    for n,S in SL.items():
        R=random.Random(S['seed']); (x0,y0),(x1,y1)=S['p']; L=math.hypot(x1-x0,y1-y0); c,s=(x1-x0)/L,(y1-y0)/L; an=math.atan2(s,c); br=[]
        for i in range(S['nb']):                                                              # 갈라진 틈에서 뻗는 가지
            u=min(.88,max(.12,R.gauss(.55,.17))); sd=1 if i%2 else -1; t=an+sd*math.radians(R.uniform(18,62)); l=R.choice((12,20,34,44))*(1.2 if n==3 else 1)*R.uniform(.85,1.1)
            br.append((u,t,l,sd,-sd*math.radians(R.uniform(25,55))))
        P=[(R.uniform(.05,.95),R.choice((-1,1)),R.uniform(.5,1.3),R.randint(4,9)) for _ in range(26 if n<3 else 40)]
        F=[];D=[]; w0=S['w']
        T=((.14,HOT(),1,0,.5),(.16,HOT(),1,0,1),(.8,HOT(),2,.6,1),(1,OPEN(),3,1,1),(.72,OPEN(),3,1,1),(.36,COLD(),3,.8,1),(.15,COLD(),3,.4,1))
        for i,(k,cols,d,bk,u1) in enumerate(T):
            a=new(W,H)
            if i<2: cut(a,*S['p'],max(1.1,w0*k),cols,0,u1)
            else:
                q=[((x0,y0),(x1,y1),w0*k,.6)]
                for u,t,l,sd,kk in br:                                                        # 두 마디로 꺾인 균열
                    bx,by=x0+(x1-x0)*u,y0+(y1-y0)*u; g=l*bk*.6; mx,my=bx+g*math.cos(t),by+g*math.sin(t); wb=w0*k*.3
                    q.append(((bx-6*math.cos(t),by-6*math.sin(t)),(mx+2*math.cos(t),my+2*math.sin(t)),wb,.35)); q.append(((mx-3*math.cos(t+kk),my-3*math.sin(t+kk)),(mx+g*.8*math.cos(t+kk),my+g*.8*math.sin(t+kk)),wb*.6,.25))
                multi(a,q,cols)
                for u,sd,v,l in P:
                    z=w0*k*.8+(i-1)*v*7; shard(a,x0+(x1-x0)*u-sd*s*z,y0+(y1-y0)*u+sd*c*z,max(1,l-i),an+sd*math.radians(70),(WH,WH,PK,CR,CR,DK,DK)[i])
            F.append(a);D.append(d)
        F.append(new(W,H));D.append(1); save(out,f'sboss_slash_{n}',F,D,o,False,f'난무 {n}번째 참격(판정 = f02). 기준 = 보스 발')
# ---------- 거합: 크게 휘어 나가는 참격 하나
def crescent(a,C,rx,ry,a0,a1,T,cols,u0=0,u1=1):
    h,w=a.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(float); dx,dy=(X-C[0])/rx,(Y-C[1])/ry; r=np.hypot(dx,dy); t=np.degrees(np.arctan2(dy,dx)); s=(t-a0)/(a1-a0)
    q=np.clip((s-u0)/(u1-u0),0,1); th=T*np.where(q<.62,np.sin(q/.62*math.pi/2),np.sin((1-q)/.38*math.pi/2))**.85; dist=(1-r)*np.sqrt(rx*ry)
    v=np.abs(dist-th/2)/np.maximum(th/2,.5); on=(s>=u0)&(s<=u1)&(dist>=-.3)&(dist<=np.maximum(th,1))
    for f,c in reversed(cols): a[on&(v<=max(f,.01))]=(*c,255)
def iai(out):
    W,H,o=152,136,(30,116); C=(40,78); F=[];D=[]; R=random.Random(9); P=[(R.uniform(-68,46),R.uniform(.6,1.3),R.randint(4,8)) for _ in range(20)]
    for i,(rx,ry,T,cols,d,u1) in enumerate(((84,58,9,HOT(),1,.55),(88,61,17,HOT(),2,1),(92,64,19,OPEN(),3,1),(96,67,12,OPEN(),3,1),(99,69,6,COLD(),3,1),(101,71,2.2,COLD(),3,1))):
        a=new(W,H); crescent(a,C,rx,ry,58,-78,T,cols,0 if i<4 else .12*(i-3),u1 if i<4 else 1-.1*(i-3))
        if i:
            for t,v,l in P: q=math.radians(t); z=1.03+.05*v*i; shard(a,C[0]+rx*z*math.cos(q),C[1]+ry*z*math.sin(q),max(1,l-i),math.atan2(math.sin(q),math.cos(q)),(WH,WH,PK,CR,DK,DK)[i])
        F.append(a);D.append(d)
    F.append(new(W,H));D.append(1); save(out,'sboss_iai',F,D,o,False,'거합: 아래에서 위로 크게 휘는 참격 하나(판정 = f01). 기준 = 보스 발')
    W,H,o=33,25,(16,12);F=[];D=[]
    for l,v,d in((3,2,2),(12,6,3),(8,4,3),(4,2,3)):
        a=new(W,H); ray(a,o,-90,v,1,[(.5,WH),(1,CR)]); ray(a,o,0,l,1.5,[(.4,WH),(.7,PK),(1,CR)]); F.append(a);D.append(d)
    F.append(new(W,H));D.append(1); save(out,'sboss_iai_sheath',F,D,o,False,'거합 납도의 작은 여운. 기준 = 칼집 입구')
if __name__=='__main__':
    out=sys.argv[1]; assert 'GameDev/BeltScrollGame/' not in out.replace('\\','/')+'/','BSG 밖에만'
    flash(out); slashes(out); iai(out)
