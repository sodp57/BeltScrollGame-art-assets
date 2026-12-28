"""12/28 시크릿 보스 "이름 없는 검객"(가칭) 이펙트 시안. 몸 자세가 없어 모양·색부터. usage: python secret_boss_fx.py <출력 폴더(BSG 밖)>
색: 아서 = 흰·회색의 휘는 검기. 이쪽 = 곧은 선 + 검은 틈 + 진홍 테두리. 원본 1px = 화면 3px, 반투명 없음."""
import sys,os,json,math,random
import numpy as np
from PIL import Image
WH,PK,CR,DK,BK=(255,244,238),(255,120,104),(214,24,40),(104,8,28),(14,6,14)
def new(w,h): return np.zeros((h,w,4),np.uint8)
def put(a,x,y,c):
    x,y=int(round(x)),int(round(y))
    if 0<=y<a.shape[0] and 0<=x<a.shape[1]: a[y,x]=(*c,255)
def cut(a,p0,p1,w,cols,u0=0.0,u1=1.0,pk=.5):
    """곧은 렌즈 모양 참격. w=가장 두꺼운 반폭, cols=[(반폭 비율, 색)] 안쪽부터. u0~u1만 보임. pk=가장 두꺼운 자리"""
    h,W=a.shape[:2]; Y,X=np.mgrid[0:h,0:W].astype(float); dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L=math.hypot(dx,dy)
    u=((X-p0[0])*dx+(Y-p0[1])*dy)/L/L; v=np.abs((X-p0[0])*dy-(Y-p0[1])*dx)/L
    s=np.clip((u-u0)/max(u1-u0,1e-6),0,1); prof=np.where(s<pk,s/pk,(1-s)/(1-pk)); prof=np.sin(prof*math.pi/2)**.8
    on=(u>=u0)&(u<=u1)
    for f,c in reversed(cols):
        t=np.maximum(w*f*prof,.5 if f==cols[0][0] else 0); a[on&(v<=t)]=(*c,255)
HOT=lambda:[(.3,WH),(.55,PK),(.85,CR),(1.0,DK)]          # 번쩍
OPEN=lambda:[(.62,BK),(.78,PK),(.95,CR),(1.0,DK)]         # 검은 틈이 벌어짐
COLD=lambda:[(.5,CR),(1.0,DK)]                             # 식음
def shard(a,x,y,l,ang,c):
    for i in range(int(l)): put(a,x+i*math.cos(ang),y+i*math.sin(ang),c)
def save(out,n,F,D,org,loop,note):
    d=f'{out}/{n}'; os.makedirs(d,exist_ok=True); [os.remove(f'{d}/{q}') for q in os.listdir(d) if q.endswith('.png')]; h,w=F[0].shape[:2]
    for i,f in enumerate(F): Image.fromarray(f,'RGBA').save(f'{d}/f{i:02d}.png')
    json.dump({'animation':n,'fps':60,'speed_fps':60.0,'loop':loop,'durations':D,'duration_ms':round(sum(D)*1000/60,1),'frame_size':[w,h],'origin_in_frame':list(org),'opaque_px':[int((f[...,3]>0).sum()) for f in F],'scale':3,'facing':'east','recipe':'secret_boss_fx.py','note':note},open(d+'/timing.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
    print(n,len(F),'장',round(sum(D)/60,2),'초',(w,h),'기준',org)
# --- 안광: 오른쪽을 볼 때, 불꽃은 뒤(왼쪽) 위로 흐름. 기준점 = 눈
def flame(a,ox,oy,L,rise,th,ph,wob=1.2):
    n=int(L*2)
    for c,f,k in((DK,1.0,1.0),(CR,.72,.82),(PK,.36,.5),(WH,.0,.16)):
        for i in range(int(n*k)):
            s=i/n; x=ox-L*s; y=oy-rise*s**1.3+wob*s*math.sin(ph-s*7); t=th*(1-s)**.8*f
            for j in np.arange(-t,t+.01,.5): put(a,x,y+j,c)
def eye(out):
    for tag,k in(('',1.0),('_p2',1.75)):
        W,H,o=int(26*k)+10,int(16*k)+10,None; o=(W-7,H-8); F=[]
        for i in range(8):
            a=new(W,H); p=i*math.tau/8; flame(a,*o,(9+1.5*math.sin(p))*k,(6+math.sin(p+1))*k,1.7*k**.8,p)
            if k>1: flame(a,o[0]-1,o[1]-1,(8+2*math.sin(p+2))*k*.7,(9+2*math.sin(p*2))*k*.8,1.6,p+2)
            if k>1: e=(i%4)/4; put(a,o[0]-14-9*e,o[1]-9-8*e,CR if e<.5 else DK); e=((i+2)%4)/4; put(a,o[0]-8-8*e,o[1]-8-9*e,PK if e<.3 else CR)
            put(a,*o,WH); put(a,o[0]+1,o[1],WH); put(a,o[0]+2,o[1],PK); F.append(a)
        save(out,'sboss_eye'+tag,F,[5]*8,o,True,'평소 안광. 눈 자리에 붙임')
        W,H=int(46*k)+8,int(12*k)+10; o=(W-6,H//2+2); F=[]
        for i in range(6):
            a=new(W,H); p=i*math.tau/6; flame(a,*o,(38+3*math.sin(p))*k,3*k,1.6*k**.8,p,2.2*k); put(a,*o,WH); put(a,o[0]+1,o[1],WH); put(a,o[0]+2,o[1],PK); F.append(a)
        save(out,'sboss_eye_trail'+tag,F,[4]*6,o,True,'움직일 때 꼬리')
    W,H,o=97,57,(48,28); F=[]; D=[]
    for l,v,r,d in((5,3,1,2),(22,9,2,2),(46,20,3,3),(46,24,3,3),(38,16,2,3),(26,8,1,3),(12,3,0,3)):
        a=new(W,H)
        cut(a,(o[0]-l,o[1]),(o[0]+l,o[1]),max(1.6,r+.8),[(.35,WH),(.7,PK),(1.0,CR)]); 
        b=new(W,H); cut(b,(o[0],o[1]-v),(o[0],o[1]+v),max(1.2,r*.7),[(.4,WH),(1.0,CR)]); m=(b[...,3]>0)&((a[...,3]==0)|(b[...,0]==WH[0])&(b[...,1]==WH[1])); a[m]=b[m]
        if r>=3:
            for q in range(4): t=math.radians(45+90*q); shard(a,o[0]+6*math.cos(t),o[1]+5*math.sin(t),6,t,CR)
        for y in range(-r,r+1):
            for x in range(-r,r+1):
                if x*x+y*y<=r*r+.5: put(a,o[0]+x,o[1]+y,WH)
        F.append(a); D.append(d)
    F.append(new(W,H)); D.append(1); save(out,'sboss_eye_flash',F,D,o,False,'발도 직전 번쩍 = 회피 신호')
# --- 일섬
LW=384
def issen(out):
    H,o=9,(0,4); F=[]; D=[]
    for x0,x1,w,c,d in((0,.55,1.6,HOT(),1),(0,1,2.2,HOT(),2),(0,1,1.4,[(.4,WH),(1,CR)],2)):
        a=new(LW,H); cut(a,(-20,4),(LW+20,4),w,c,x0,x1,.5); F.append(a); D.append(d)
    for i in range(4):                                     # 납도까지 남는 실선(끝 4장 반복용)
        a=new(LW,H)
        for x in range(LW):
            g=(x-i*24)%96; put(a,x,3,CR); put(a,x,5,CR); put(a,x,4,WH if g<60 else PK)   # 끊기지 않는 3px: 이 줄에 있으면 맞는다는 표시
        F.append(a); D.append(5)
    save(out,'sboss_issen_line',F,D,o,False,'발도: f00~f02 한 번, f03~f06은 납도까지 반복. 기준 = 칼 높이의 왼쪽 끝')
    H=81; o=(0,40); F=[]; D=[]; R=random.Random(7); S=[(R.uniform(10,LW-10),R.choice((-1,1)),R.uniform(.5,1.3),R.randint(4,11)) for _ in range(46)]
    side=[(R.uniform(20,LW-90),R.uniform(-9,9),R.uniform(50,100),R.uniform(-.16,.16)) for _ in range(9)]
    for i,(w,c,d) in enumerate(((2.5,HOT(),1),(8,HOT(),2),(11,OPEN(),3),(9,OPEN(),3),(6,OPEN(),3),(3.4,COLD(),3),(1.6,COLD(),3),(0,None,3))):
        a=new(LW,H)
        if 1<=i<=5:
            for x,y,l,an in side: cut(a,(x,40+y*(1+i*.3)-l*an/2),(x+l,40+y*(1+i*.3)+l*an/2),(2.6,2.6,2,1.4,1)[i-1],HOT() if i<3 else COLD())
        if c: cut(a,(-6,40),(LW+6,40),w,c,pk=.62)
        for x,s,v,l in S:
            q=i*v*7
            if 1<=i and q<38: shard(a,x+i*2,40+s*(w*.7+q*.8),max(1,l-i),s*(1.1 if v>.9 else 1.5),(WH,PK,CR,CR,DK,DK,DK)[min(6,i-1)])
        F.append(a); D.append(d)
    F.append(new(LW,H)); D.append(1); save(out,'sboss_issen_burst',F,D,o,False,'납도 순간의 참격(판정은 f01). 기준 = 선의 왼쪽 끝')
# --- 난무
def flurry(out):
    W,H,o=208,132,(20,112); C=(108,62); R=random.Random(3); n=9; L=[]
    for i in range(n):
        an=math.radians((i*67+R.uniform(-9,9))%180-90); l=R.uniform(66,96); cx,cy=C[0]+(-34,26,-8,36,-24,12,-40,30,2)[i],C[1]+(-10,14,-18,-6,16,4,8,-16,20)[i]
        dx,dy=math.cos(an)*l,math.sin(an)*l*.5; s=1 if i%2 else -1; L.append(((cx-dx*s,cy-dy*s),(cx+dx*s,cy+dy*s)))
    F=[]; D=[]; step=2
    for f in range(n+1):                                   # 2틱마다 한 줄, 지난 줄은 가는 진홍 선으로 남음
        a=new(W,H)
        for i in range(f+1):
            if i>=n: continue
            g=f-i
            if g>=2: cut(a,*L[i],1.0,[(.5,CR if g<5 else DK)])
        for i in(f-1,f):
            if 0<=i<n: cut(a,*L[i],(3.6 if i==f else 2.4),HOT(),0,.8 if i==f else 1)
        F.append(a); D.append(step)
    a=new(W,H); [cut(a,*l,1.0,[(.5,PK)]) for l in L]; F.append(a); D.append(5)       # 한 박자 멈춤
    P=[(R.uniform(0,math.tau),R.uniform(14,40),R.uniform(5,11)) for _ in range(34)]
    for i,(w,c,d) in enumerate(((3.6,HOT,2),(3.4,OPEN,2),(2.6,OPEN,2),(1.8,COLD,2),(1.2,COLD,3),(.8,COLD,3))):
        a=new(W,H)
        for l in L: cut(a,*l,w,[c()[-1]])                                             # 테두리 먼저 → 겹친 자리가 한 덩어리로
        for k in range(len(c())-2,-1,-1):
            for l in L: cut(a,*l,w,[c()[k]])
        for t,r,q in P:
            z=r+q*(i+1)*1.5; shard(a,C[0]+z*1.5*math.cos(t),C[1]+z*.85*math.sin(t),max(1,9-i*1.6),math.atan2(.6*math.sin(t),math.cos(t)),(WH,PK,CR,CR,DK,DK)[i])
        F.append(a); D.append(d)
    F.append(new(W,H)); D.append(1); save(out,'sboss_flurry',F,D,o,False,f'난무: f00~f{n} 한 줄씩, f{n+1} 멈춤, f{n+2} 한꺼번에 터짐. 기준 = 보스 발')
if __name__=='__main__':
    out=sys.argv[1]; assert 'GameDev/BeltScrollGame/' not in out.replace('\\','/')+'/','BSG 밖에만'
    eye(out); issen(out); flurry(out)
