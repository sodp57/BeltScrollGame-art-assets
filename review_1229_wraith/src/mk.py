"""유령 v2 시안(생성 0): 있는 장을 줄 단위로 휘어 꼬리·소매 물결, 공격 사이 장, 피격 젖힘, 안개 사망"""
import os,json,shutil,math
import numpy as np
from PIL import Image
from scipy import ndimage as N
SRC='C:/GameDev/BeltScrollGame/art_preview/enemy_v2/wraith/'; OUT='C:/temp/wraith/out/'
YY,XX=np.mgrid[0:160,0:192].astype(float)
def ld(a,f):
    m=np.array(Image.open(f'{SRC}{a}/f{f:02d}.png').convert('RGBA')); m[m[...,3]==0]=0; return m
def ss(v,a,b): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def warp(m,dx,dy=0):                                 # dx,dy = 그 자리로 옮겨 온 양(역방향, 정수로)
    dx=np.floor(np.broadcast_to(dx,XX.shape)+.5).astype(int); dy=int(math.floor(dy+.5)); LOG.append((m.copy(),dx)); sx=XX.astype(int)-dx; sy=YY.astype(int)-dy;   # 양을 먼저 정수로(x.5에서 열마다 갈리지 않게)
    ok=(sx>=0)&(sx<192)&(sy>=0)&(sy<160)
    o=np.zeros_like(m); o[ok]=m[sy[ok],sx[ok]]; return o
def clean(m,n=5):
    l,k=N.label(m[...,3]>0,np.ones((3,3)))
    if k:
        s=N.sum(m[...,3]>0,l,range(1,k+1))
        for i,v in enumerate(s,1):
            if v<n: m[l==i]=0
    return m
def wave(ph,amp,y0=104,y1=146,L=44): return amp*ss(YY,y0,y1)*np.sin(ph-2*math.pi*(YY-y0)/L)
def sleeve(ph,amp,x1=88,y0=96,y1=124): return amp*ss(YY,y0,y1)*(1-ss(XX,x1-8,x1))*np.sin(ph)
R={}; LOG=[]
def add(a,m,t): R.setdefault(a,[]).append((clean(m),t))
I=ld('idle',0); T=2*math.pi
# 대기 8장: 몸 오르내림 + 꼬리 물결이 아래로 흐름 + 소매는 반 박자 늦게
for i in range(8):
    p=T*i/8; add('idle',warp(I,wave(p,3.2)+sleeve(p-1.2,1.6),round(-1.5*math.sin(p)-0.5)),8)
# 이동 8장: 앞으로 기울고 꼬리·소매가 뒤로 끌림
for i in range(8):
    p=T*i/8; lean=3*(1-ss(YY,70,110)); drag=-9*ss(YY,104,148)**1.3; add('move',warp(I,lean+drag+wave(p,3.0)+sleeve(p-1.2,1.4)-2.5*ss(YY,100,124)*(1-ss(XX,80,88)),round(-1.2*math.sin(p)-1)),6)
# 공격: 예고 27틱(지금과 같음) → 판정 장 → 회수 25틱
A=[ld('attack',i) for i in range(8)]
g=A[7]; grey=((g[...,:3]==(114,124,139)).all(2)|(g[...,:3]==(70,76,100)).all(2)); print('f07 회색',grey.sum(),'다른 장',[int(((a[...,:3]==(114,124,139)).all(2)|(a[...,:3]==(70,76,100)).all(2)).sum()) for a in A]); g[grey]=0
for a,t in((A[0],3),(A[1],3),(A[2],3)): add('attack',a.copy(),t)
for k,(b,t) in enumerate(((0,5),(1.5,5),(3,5),(5,3))): add('attack',warp(A[3],-b*(1-ss(YY,70,125))+wave(k*1.1,2.2,100,137),-(k==3)),t)   # 뒤로 젖히며 힘 모음
add('attack',A[4].copy(),3)
body=1-ss(XX,118,126)
add('attack',warp(A[4],2.0+(-3*ss(YY,112,141))*body,0),4)                # 몸이 더 나가고 꼬리가 늦음
add('attack',warp(A[4],1.0+(wave(1.6,2.4,112,141,40))*body,0),4)
add('attack',warp(A[6],2*(1-ss(YY,74,120))+wave(0.6,1.5,112,146),0),4)
add('attack',warp(A[6],wave(2.2,2.0,112,146),0),5)
add('attack',A[7].copy(),5)
# 피격 24틱: 가슴이 먼저 밀리고 머리·꼬리가 늦음
def hit(c,h,tail,ph=0,am=0): 
    d=np.rint(-h+(h-c)*ss(YY,78,88))+(c+tail)*ss(YY,107,146); return warp(I,d+wave(ph,am,108),0)   # 손 높이(88~107)는 한 덩어리
H=[(9,5,4,0,0,3),(13,11,7,.5,1,3),(11,12,5,1.0,1.5,5),(6,8,2,1.8,2.2,6),(2,2,0,2.8,2.5,7)]
for c,h,tl,ph,am,t in H: add('hurt',hit(c,h,tl,ph,am),t)
# 사망 72틱: 젖혀진 몸이 아래부터 안개로 풀려 위로 빨려 올라감. 눈빛이 마지막
D0=hit(13,11,7,.5,1); D1=hit(6,8,2,1.8,2.2)
rng=np.random.default_rng(7); nz=N.gaussian_filter(rng.random((160,192)),(3.4,1.7)); nz=(nz-nz.min())/(nz.max()-nz.min())

l_,k_=N.label((D1[...,:3].min(2)>100)&(D1[...,3]>0),np.ones((3,3)))
EY=np.zeros((160,192),bool)
for i_ in range(1,k_+1):
    q_=l_==i_
    if q_.sum()<=5 and D1[N.binary_dilation(q_,np.ones((3,3)),2)&~q_][:,:3].max(1).mean()<70 and YY[q_].mean()<90: EY|=q_; print('눈',XX[q_],YY[q_])
RIM=np.array((105,130,161,255)); RIM2=np.array((61,77,117,255))
add('dead',D0,5); add('dead',D1.copy(),6)
n=11
for i in range(1,n+1):
    u=i/n; y=YY; low=np.clip((y-66)/82,0,1); q=low*0.95+0.55*nz; th=1.22-1.02*u      # q > th 이면 풀림
    keep=(D1[...,3]>0)&(q<th); near=(D1[...,3]>0)&(q>=th)&(q<th+0.13)&(nz>0.42)
    m=np.zeros_like(D1); m[keep]=D1[keep]
    er=keep&~N.binary_erosion(keep)&(q>th-0.10); m[er]=RIM2
    wisp=np.zeros_like(D1); wisp[near]=np.where((D1[near][:,:3].sum(1)>330)[:,None],RIM,RIM2)
    rise=6+10*u
    w=warp(wisp,3*np.sin(YY/6+i*0.9),-rise); s=warp(m,(1.5+2.5*u)*np.sin(YY/9-i*0.8)*ss(YY,60,110),-round(5*u))
    o=w.copy(); o[s[...,3]>0]=s[s[...,3]>0]; o=clean(o,6)
    if 0.5<u<1:                                                       # 눈빛 두 점이 마지막까지
        e=np.zeros_like(D1); e[EY]=(156,173,197,255); e=warp(e,0,-round(5*u)); o[e[...,3]>0]=e[e[...,3]>0]
    R['dead'].append((o,5 if i<n else 12))
if __name__=='__main__':
    shutil.rmtree(OUT,ignore_errors=True)
    for a,fr in R.items():
        os.makedirs(OUT+a)
        for i,(m,t) in enumerate(fr): Image.fromarray(m).save(f'{OUT}{a}/f{i:02d}.png')
        print(a,len(fr),sum(t for _,t in fr),[t for _,t in fr],[int((m[...,3]>0).sum()) for m,_ in fr])
    json.dump({a:[t for _,t in fr] for a,fr in R.items()},open('C:/temp/wraith/ticks.json','w'))
    W=max(len(f) for f in R.values()); S=Image.new('RGB',(W*230,len(R)*250),(50,54,72))
    for j,(a,fr) in enumerate(R.items()):
        for i,(m,_) in enumerate(fr):
            c=Image.fromarray(m).crop((58,56,173,151)).resize((230,190),0); S.paste(c,(i*230,j*250+30),c)
    S.save('C:/temp/wraith/sheet.png')
