"""2스테이지 입구: 지금 그림을 층으로 나눠 움직이는 배경 시안(생성 0). frame(t) = 원본 888x216 한 장(t = 60fps 틱)"""
from near import *
import math
moon&=(yy_:=np.arange(H)[:,None])<48; AIR|=moon; SOL=~AIR; l_,k_=N.label(SOL,np.ones((3,3))); s0=N.sum(SOL,l_,range(1,k_+1)); near_moon=np.hypot(np.arange(W)[None,:]-632,yy_-24)<27; SOL&=~(np.isin(l_,1+np.nonzero(s0<40)[0])&near_moon); AIR=~SOL
A8=a.astype(np.uint8); rng=np.random.default_rng(5); XB=474        # XB = 왼쪽/오른쪽 그림이 이어진 자리(큰 나무 줄기 뒤)
xx=np.arange(W); yy=np.arange(H)[:,None]
LR=lambda l,r_:np.where((xx<XB)[None,:,None],np.array(l),np.array(r_))
SKY=LR((18,18,26),(31,24,31)); 
CLD=LR((32,24,33),(42,32,43)); FD=LR((58,52,59),(58,52,59)); FM=LR((92,79,83),(99,87,91)); FL=LR((120,98,101),(139,123,123)); FB_=LR((110,90,92),(120,98,101))
RIMC=LR((42,32,43),(83,64,67))
def billow(P,base,amp,rmin,rmax,n,seed):                    # 뭉게 윗선(주기 P): 큰 원 위에 작은 원
    q=np.random.default_rng(seed); top=np.full(P,float(base+amp)); X=np.arange(P)
    for i in range(n):
        cx=q.uniform(0,P); rr=q.uniform(rmin,rmax); cy=base+amp*q.uniform(0,1)+rr*.55
        d=(X-cx+P/2)%P-P/2; k=np.abs(d)<rr; top[k]=np.minimum(top[k],cy-np.sqrt(rr*rr-d[k]**2)*.72)
    return np.rint(top).astype(int)
def bank(top,off,y1=140): return (yy>=top[(xx+int(off))%len(top)][None,:])&(yy<y1)
def puffs(P,items,seed):                                      # 떠 있는 납작 구름(주기 P): 아래가 평평
    m=np.zeros((H,P),bool); q=np.random.default_rng(seed); X=np.arange(P)[None,:]
    for cx,cy,w,h in items:
        for j in range(max(4,int(w//9))):
            u=q.uniform(-.82,.82); rr=h*(1-abs(u)**1.7)*q.uniform(.75,1.15)+1; x0=cx+u*w/2; d=(X-x0+P/2)%P-P/2
            m|=((d/(rr*2.1))**2+((yy-cy)/rr)**2<1)&(yy<=cy+1+rr*.22)
        d=(X-cx+P/2)%P-P/2; m|=(np.abs(d)<w/2*.95)&(np.abs(yy-cy)<=np.where(np.abs(d)<w*.32,1,0))
    return m
T_CLD=billow(700,38,16,14,30,26,3); T_FD=billow(620,56,14,12,26,30,8); T_FM=billow(540,70,16,11,24,34,2); T_FL=billow(480,112,10,8,18,40,4); T_F2=billow(420,121,6,6,13,46,9)
# 원래 그림에서 오린 구름(cut.py): 색 번호 그대로 띠 하나에 늘어놓음. 옆 끝은 들쭉날쭉한 줄로 풀어 줌
def ragged(v,l,r_,seed):
    q=np.random.default_rng(seed); v=v.copy(); h,w=v.shape
    def ins(n): return np.rint(np.interp(np.arange(h),np.arange(0,h+4,4),q.uniform(0,n,len(np.arange(0,h+4,4))))+q.integers(0,3,h)).astype(int)
    a_,b_=ins(l),ins(r_)
    for y in range(h):
        if l: v[y,:a_[y]]=0
        if r_: v[y,w-b_[y]:]=0
    return v
PS=640; P_SKY=np.zeros((H,PS),int)
def put_(P,v,x,y):
    h,w=v.shape; xs=(x+np.arange(w))%P.shape[1]
    for k in range(h):
        if 0<=y+k<P.shape[0]: m=v[k]>0; P[y+k,xs[m]]=v[k][m]
cA,cB,cC=[np.load('cl/%s.npy'%k) for k in 'ABC']; cA=ragged(cA,26,0,1); cB=ragged(cB,0,34,2); cC=ragged(cC,14,8,3)
def body(v):                                                  # 달 앞을 지날 때 속이 비쳐 보이지 않게: 몸 안의 어두운 자리도 구름으로
    p=np.pad(v>0,12); b=N.binary_fill_holes(N.binary_closing(p,((np.mgrid[-4:5,-7:8][0]/4)**2+(np.mgrid[-4:5,-7:8][1]/7)**2)<=1)); b=N.binary_opening(b,((np.mgrid[-3:4,-5:6][0]/3)**2+(np.mgrid[-3:4,-5:6][1]/5)**2)<=1)[12:-12,12:-12]|(v>0); o=v.copy(); o[b&(v==0)]=6; l,k=N.label(o>0,np.ones((3,3))); z=N.sum(o>0,l,range(1,k+1)); o[~np.isin(l,1+np.nonzero(z>=12)[0])]=0; return o
cA,cB,cC=map(body,(cA,cB,cC))
for v,x,y in((cC,60,30),(cA,150,8),(cB,228,0),(cC[:,::-1],352,38),(cB[:,::-1],410,-6),(cA[:,::-1],512,6)): put_(P_SKY,v,x,y)
CC=np.array([(0,0,0),(42,32,43),(51,37,49),(37,27,36),(83,64,67),(65,48,46),(34,26,33)]); CC_L=np.array([(0,0,0),(32,24,33),(37,27,36),(26,21,30),(52,41,50),(42,32,43),(24,20,29)])
# 원래 안개 가닥: 이어진 덩어리만 골라 끝을 뾰족하게 풂
def wisp(n,i,tl,tr):
    v=np.load('cl/%s.npy'%n)[:22]; l,k=N.label(v,np.ones((3,3))); z=N.sum(v,l,range(1,k+1)); m=l==1+np.argsort(-z)[i]; ys,xs=np.nonzero(m); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1].copy(); w=m.shape[1]
    q=np.random.default_rng(len(n)+w)
    for side,n_ in((0,tl),(1,tr)):
        for d in range(n_):
            x=d if side==0 else w-1-d; c=np.nonzero(m[:,x])[0]
            if len(c):
                mid=c.mean()+1.2; keep=max(.5,(c[-1]-c[0]+1)/2*(d/n_)**1.3)
                m[:,x]&=np.abs(np.arange(m.shape[0])-mid)<=keep+(.8 if q.random()<.35 else 0)
    l,k=N.label(m,np.ones((3,3))); z=N.sum(m,l,range(1,k+1)); return np.isin(l,1+np.nonzero(z>=3)[0]).astype(int)
def wsp(items):
    P=np.zeros((H,520),int)
    for v,x,y in items: put_(P,v,x,y)
    return P>0
W1,W2,W3=wisp('F',0,0,16),wisp('H',0,0,16),wisp('G',0,14,0)
P_WSP=wsp([(W1,20,97),(W3,120,103),(W2[:,::-1],236,96),(W3[:,::-1],330,106),(W1[:,::-1],430,100)])
P_WS2=wsp([(W3,60,111),(W2,190,108),(W1[:,::-1],300,112),(W2[:,::-1],420,109)])
# 달 채우기
md=np.hypot(xx[None,:]-632,yy-24); MOON=np.where((md<14.8)[...,None],np.array((147,37,43)),0); HAL=(md<23)&(md>=14.8); HAL2=(md<18.5)&(md>=14.8)
# 앞쪽(안개보다 앞) = 가까운 나무·땅·덤불. y 95 아래만 손으로 자리 지정
def near_mask():
    n=SOL.copy(); w=np.zeros((H,W),bool)
    for y in range(H):
        f=max(0,(y-112)/26)**2
        for x0,x1,l_,r_ in((31,54,20,30),(308,322,28,14),(436,494,40,16),(541,553,18,22),(741,762,24,10)): w[y,int(x0-l_*f):int(x1+r_*f)]=1
        if y>=134: w[y]=1
        w[y,762+int(max(0,(118-y))*.35):]=1
    w[:95]=1; l,k=N.label(n&w,np.ones((3,3))); return n&w
NEAR=near_mask()
# 깃발
FB=[(55,52),(265,52),(393,32),(560,52),(712,52)]; TOPY=[13,10,9,13,9]; FLAG=[]; solid=A8.copy(); S2=SOL.copy()
fc=(g<=24)&(r>=28)&(r-g>=14)|((r>=95)&(g<=26))
for (x,y),ty in zip(FB,TOPY):
    m=np.zeros((H,W),bool); m[y+ty:y+58,x+6:x+33]=fc[y+ty:y+58,x+6:x+33]; m=N.binary_closing(m,np.ones((3,3)),2)&(yy>=y+ty)
    m|=N.binary_dilation(m,np.ones((3,3)))&(r+g+b<105)&(r-g>=6)&(r-b>=4)&(yy>y+ty+3)&(yy<y+58); l,k=N.label(m,np.ones((3,3))); s=N.sum(m,l,range(1,k+1)); m=np.isin(l,1+np.nonzero(s>=3)[0]); FLAG.append((m,y+ty,A8.copy()))
    for yq,xq in zip(*np.nonzero(m)):                         # 깃발 뒤: 좌우 가장 가까운 그림에서(나무면 나무, 하늘이면 비움)
        for d in range(1,40):
            c=[xq+e for e in(d,-d) if 0<=xq+e<W and not m[yq,xq+e] and not fc[yq,xq+e]]
            if c: solid[yq,xq]=A8[yq,c[0]]; S2[yq,xq]=SOL[yq,c[0]]; break
l,k=N.label(S2,np.ones((3,3))); s_=N.sum(S2,l,range(1,k+1)); S2&=~np.isin(l,1+np.nonzero(s_<16)[0])
NEAR2=NEAR&S2; FAR2=S2&~NEAR2
# 먼 나무 밑동을 땅까지 늘림(안개에 가려짐)
EXT=[(0,9),(51,61),(75,88),(100,114),(178,192),(206,221),(245,253),(258,272),(296,304),(351,366),(388,397),(418,431),(493,506),(552,561),(574,588),(602,613),(675,686),(701,713),(737,745)]
for x in[i for u,v in EXT for i in range(u,v)]:
    c=np.nonzero(FAR2[:138,x])[0]
    if len(c) and c[-1]>98 and FAR2[max(0,c[-1]-5):c[-1]+1,x].all():
        FAR2[c[-1]:138,x]=~NEAR2[c[-1]:138,x]; solid[c[-1]:138,x][FAR2[c[-1]:138,x]]=solid[c[-1]-1,x]
FAR2[96:]=N.binary_closing(FAR2,np.ones((9,1)))[96:]&~NEAR2[96:]
hol=FAR2&~SOL; hy,hx=np.nonzero(hol)
for y,x in zip(hy,hx):
    if AIR[y,x] and not (solid[y,x]!=A8[y,x]).any(): solid[y,x]=(54,28,31)
GR=np.zeros((H,W),bool); GR[131:139]=(NEAR2&(solid.sum(2)<170))[131:139]
LEAF=[(rng.uniform(0,W),rng.uniform(0,150),rng.uniform(9,20),rng.uniform(5,10),rng.uniform(0,6.28),int(rng.integers(0,3))) for _ in range(34)]
EYES=[(484,92,0),(222,96,130),(655,101,250),(838,112,70),(118,99,310)]
BAT=[np.array(Image.open(p).convert('RGBA')) for p in sorted(__import__('glob').glob('C:/GameDev/BeltScrollGame/art_preview/vfx/bat_fly/f*.png'))]
def frame(t):
    s=t/60; o=SKY.copy().astype(int)*np.ones((H,1,1),int); 
    pul=.5+.5*math.sin(s*1.05); o[HAL]=(64,24,32) if pul<.75 else (72,26,34); o[HAL2]=(88,30,38) if pul>.25 else (78,27,35); o[md<14.8]=(147,37,43)
    def lay(m,c): c=np.broadcast_to(c,(H,W,3)); o[m]=c[m]
    lay(bank(T_CLD,s*3),CLD)
    ps=P_SKY[:,(xx-420+int(s*6))%PS]; lay(ps>0,np.where((xx<XB)[None,:,None],CC_L[ps],CC[ps]))
    fd=bank(T_FD,-s*3.5); lay(fd,FD); fm=bank(T_FM,s*5); lay(fm,FM)
    o[FAR2]=solid[FAR2]
    lay(P_WSP[:,(xx-int(s*7))%520],FL); lay(P_WS2[:,(xx+int(s*10))%520],FL)
    lay(bank(T_FL,-s*8),FB_); lay(bank(T_F2,s*13),FL)
    o[NEAR2]=solid[NEAR2]
    # 풀 끝: 1px 흔들림
    sway=np.rint(.9*np.sin(s*2.6-xx/13.)).astype(int); 
    for y in range(131,136):
        src=(xx-sway)%W; k=GR[y][src]; o[y][k]=solid[y][src][k]
    for i,(m,y0,im) in enumerate(FLAG):                       # 깃발: 아래로 갈수록 크게
        for y in range(y0,min(H,y0+50)):
            c=np.nonzero(m[y])[0]
            if not len(c): continue
            f=(y-y0)/40; gust=1+.6*math.sin(s*.9+i); d=int(math.floor((2.8*f**1.2*math.sin(s*3.1-f*2.2+i*1.7)+1.0*f)*gust+.5)); o[y,np.clip(c+d,0,W-1)]=im[y,c]
    for x,y,ph in EYES:                                       # 어둠 속 눈: 잠깐 떴다 깜빡
        u=(t+ph)%400
        if u<150 and not 60<=u<66: o[y,x]=o[y,x+4]=(200,54,50); 
        if u<150 and not 60<=u<66: o[y,x+1]=o[y,x+3]=(102,21,31)
    for x,y,vx,vy,ph,c in LEAF:                               # 날리는 잎·재
        X=int(x+vx*s+3*math.sin(s*1.7+ph))%W; Y=int((y+vy*s)%150)
        col=[(147,37,43),(102,21,31),(120,98,101)][c]; o[Y,X]=col
        if c<2 and math.sin(s*5+ph)>0: o[Y,(X+1)%W]=col
    for j,(dl,yb) in enumerate(((0,40),(16,48),(34,34))):
        X=int(-20+(t-40-dl)*1.05*1.0) ; Y=int(yb+3*math.sin(s*3+j)); b=BAT[(t//5+j)%len(BAT)]; h,w_=b.shape[:2]
        for off in(0,504):
            x0=X+off
            if x0<0 or x0+w_>=W or X>384: continue
            k=b[...,3]>127; o[Y:Y+h,x0:x0+w_][k]=b[...,:3][k]
    return o.astype(np.uint8)
if __name__=='__main__':
    import sys,os,time
    if len(sys.argv)>1:
        k,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('fr',exist_ok=True)
        for i in range(k,150,n): Image.fromarray(frame(i*4)).save(f'fr/{i:03d}.png')
    else:
        t0=time.time(); F=[frame(t) for t in(0,60,180)]; print('장당',(time.time()-t0)/3)
        Image.fromarray(np.concatenate([F[0][:150,:444],F[1][:150,:444],F[0][:150,444:],F[2][:150,444:]])).resize((444*4,2400),0).save('sc.png')
