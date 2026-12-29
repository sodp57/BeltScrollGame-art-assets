"""1스테이지 안뜰: 지금 그림을 층으로 나눠 움직이는 배경 시안(생성 0). frame(t) = 384x216, t = 60fps 틱"""
import numpy as np,math
from PIL import Image
from scipy import ndimage as N
P='C:/GameDev/BeltScrollGame/art_preview/maps/'
a=np.array(Image.open(P+'courtyard/courtyard_bg.png').convert('RGB')).astype(int); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W]
LAD=np.array([(11,30,66),(14,39,82),(21,52,105),(31,67,130),(55,98,173),(91,144,226),(148,194,248)])
lv=np.full((H,W),-1)
for i,c in enumerate(LAD): lv[(a==c).all(2)]=i
E8=np.ones((3,3))
# ---- 하늘
s=(lv>=0)&(yy<62)&(xx<291); s=N.binary_closing(np.pad(s,3),E8)[3:-3,3:-3]&(yy<62)&(xx<291); l,k=N.label(s); SKY=np.isin(l,[v for v in np.unique(l[0,:285]) if v]); wall=~SKY&(yy<62); l,k=N.label(wall,E8); z=N.sum(wall,l,range(1,k+1)); SKY|=np.isin(l,1+np.nonzero(z<30)[0])&(yy<40)
SKY=N.binary_opening(SKY,np.ones((2,2)))|((yy<14)&(xx<289))
SKY&=~((lv>=4)&N.binary_dilation(~SKY&(yy<62),E8)&(yy>27))                              # 담 윗선의 밝은 테두리는 담에 남김
MX,MY,MR=143,17.6,14.6; md=np.hypot(xx-MX,yy-MY)
star=SKY&(lv>=3)&(N.uniform_filter((lv<=1).astype(float),5)>.8)
HR=np.where(md<17.5,3,np.where(md<22,2,np.where(md<28.5,1,0)))
OKS=SKY&(lv>=0)&~star&~((md<28.5)&(lv<=HR))&(md>15.5)
def cut(x0,x1,y0,y1,l_,r_,seed,pol=None):
    """원래 하늘에서 구름 하나: 밝기 2 이상 + 둘레 2px의 1. 옆 끝은 줄마다 들쭉날쭉하게 풂"""
    L=np.where(OKS,np.clip(lv,0,4),0); L[~SKY]=-1; v=L[y0:y1,x0:x1].copy(); h,w=v.shape
    hid=(v<0); v[hid]=0; big=v>=2; l,k=N.label(big,E8); z=N.sum(big,l,range(1,k+1)); big=np.isin(l,1+np.nonzero(z>=14)[0]); v=np.where(big,v,np.where((v>=1)&N.binary_dilation(big,np.ones((3,5)),1),1,0))
    q=np.random.default_rng(seed); K=np.arange(0,h+3,3); f=lambda n:np.rint(np.interp(np.arange(h),K,q.uniform(0,n,len(K)))+q.integers(0,3,h)).astype(int); A_,B_=f(l_),f(r_)
    for y in range(h):
        if l_: v[y,:A_[y]]=0
        if r_: v[y,w-B_[y]:]=0
    return v
def put(P_,v,x,y):
    for r in range(v.shape[0]):
        if 0<=y+r<P_.shape[0]: xs=(x+np.arange(v.shape[1]))%P_.shape[1]; P_[y+r,xs]=np.maximum(P_[y+r,xs],v[r])
def billow(P_,base,amp,r0,r1,n,seed):
    q=np.random.default_rng(seed); top=np.full(P_,float(base+amp)); X=np.arange(P_)
    for _ in range(n):
        cx=q.uniform(0,P_); rr=q.uniform(r0,r1); cy=base+amp*q.random()+rr*.5; d=(X-cx+P_/2)%P_-P_/2; k=np.abs(d)<rr; top[k]=np.minimum(top[k],cy-np.sqrt(rr*rr-d[k]**2)*.7)
    return np.rint(top).astype(int)
PS=560; Y6=np.arange(62)[:,None]
C1=cut(79,122,18,42,4,6,1); C2=cut(158,214,24,50,9,10,2); C3=cut(226,290,4,34,12,6,3); C4=cut(50,124,0,20,8,6,4); C5=cut(0,50,8,26,4,8,5); C6=cut(34,66,24,40,3,2,6)
LOW=np.zeros((62,PS),int); tp=billow(PS,37,8,7,17,34,11); tq=billow(PS,48,8,5,12,26,12); LOW[(Y6>=tp-3)]=1; LOW[Y6>=tp]=2; LOW[Y6>=tq]=3; q=np.random.default_rng(2); rim=(Y6==tq)&(q.random((1,PS))<.0+.55*(N.uniform_filter1d(q.random(PS),15,mode='wrap')>.5)); LOW[rim]=4
ST_=(lambda q:N.gaussian_filter1d(N.gaussian_filter1d(q,5,axis=1,mode='wrap'),1.0,axis=0))(np.random.default_rng(21).random((62,PS))); ST_=np.stack([np.roll(r_,int(-1.6*i)) for i,r_ in enumerate(ST_)]); p1,p2,p3=np.percentile(ST_,(34,80,94)); b2=LOW==2; b3=(LOW==3)
LOW[b2&(ST_<p1)]=1; LOW[b2&(ST_>p2)]=3; LOW[b2&(ST_>p3)&(np.roll(ST_,1,0)<=p3)]=4; LOW[b3&(ST_<p1)]=2          # 띠 안의 비스듬한 결
for v,x,y in((C1,76,20),(C6,38,24),(C2,150,22),(C1[:,::-1],250,22),(C2[:,::-1],318,24),(C6,404,25),(C1,440,21),(C2,500,24)): put(LOW,v,x,y)
HI=np.zeros((62,PS),int); nz=(lambda q:N.gaussian_filter1d(N.gaussian_filter1d(q,16,axis=1,mode='wrap'),1.6,axis=0))(np.random.default_rng(8).random((62,PS))); HI[nz>np.percentile(nz,72)]=1
for v,x,y in((C4,48,0),(C5,-6,9),(C3,222,4),(C4[:,::-1],320,4),(C5[:,::-1],410,14),(C3[:,::-1],470,2),(C5,180,13)): put(HI,v,x,y)
def sky(t):
    s=t/60; return np.maximum(LOW[:,(xx[0]+int(s*6))%PS],HI[:,(xx[0]+int(s*4))%PS])
HAL=np.where(md<17.5,3,np.where(md<22,2,np.where(md<27.5,1,0)))
MOON=a.copy(); disc=md<MR; bad=disc&(lv<5); i=N.distance_transform_edt(~(disc&(lv>=5)),return_distances=False,return_indices=True); MOON[bad]=a[tuple(i)][bad]
STAR=[(y,x,int(lv[y,x])) for y,x in zip(*np.nonzero(star))]
# ---- 아치 너머
ARCH=np.zeros((H,W),bool)
for x0,x1,y0,y1 in((86,108,70,122),(137,163,69,119),(164,193,72,122),(219,247,68,120)):
    m=np.zeros((H,W),bool); m[y0:y1,x0:x1]=((lv>=0)&(lv<=3))[y0:y1,x0:x1]; m=N.binary_closing(m,E8); l,k=N.label(m); z=N.sum(m,l,range(1,k+1)); ARCH|=np.isin(l,1+np.nonzero(z>=40)[0])
ls=N.median_filter(np.clip(lv,0,3),3); CAS=ARCH&(ls<=0)|(ARCH&(ls<=1)&(yy>84)); l,k=N.label(CAS,E8); z=N.sum(CAS,l,range(1,k+1)); CAS=np.isin(l,1+np.nonzero(z>=25)[0])
def noise(P_,h,sx,sy,seed):                                                                # 옆으로 이어지는 부드러운 얼룩
    q=np.random.default_rng(seed).random((h,P_)); q=N.gaussian_filter1d(N.gaussian_filter1d(q,sx,axis=1,mode='wrap'),sy,axis=0,mode='nearest'); q-=q.min(); return q/q.max()
NA=noise(420,60,7,2.2,1); NM=noise(360,60,9,2.0,4); NM2=noise(300,60,6,1.6,9)
# ---- 담쟁이
IV=[(24,39,48),(37,46,48),(46,57,62),(63,71,74)]; g=np.zeros((H,W),bool)
for c in IV: g|=(a==c).all(2)
IVY=(N.uniform_filter(g.astype(float),7)>.34)&(yy<158)&~SKY&~ARCH&~((xx>160)&(xx<192)&(yy>74)&(yy<142)); l,k=N.label(IVY); z=N.sum(IVY,l,range(1,k+1)); IVY=np.isin(l,1+np.nonzero(z>=60)[0])
CL=noise(W,H,2.2,2.2,3)*6.28*3                                                              # 덩어리마다 다른 박자
# ---- 물
blue=lv>=2; FLO=(blue&(yy>158))&(((xx>112)&(xx<172))|((xx>296)&(xx<352))|(xx>366)); POOL=(((xx-174)/57.)**2+((yy-141)/6.2)**2<1)&(lv>=0)&~((xx>158)&(xx<194)&(yy<141))
RP=np.random.default_rng(7).random((H,W))*6.28
DR=[(150,143,0,170),(205,141,90,230),(188,144,150,200),(134,141,40,260)]                    # 물방울(자리, 시작, 주기)
q=np.random.default_rng(5); LEAF=[(q.uniform(0,W),q.uniform(0,170),q.uniform(8,17),q.uniform(6,11),q.uniform(0,6.28),int(q.integers(0,3))) for _ in range(13)]
def cover(t):
    return float((sky(t)[disc[:62]]>=2).mean())
def frame(t):
    s=t/60; o=a.copy()
    # 하늘
    L_=np.zeros((H,W),int); L_[:62]=sky(t); f=np.maximum(L_,HAL); im=LAD[f]
    c=MOON.copy(); thin=L_>=2; c[thin]=LAD[4]; c[L_>=3]=LAD[3]; im[disc]=c[disc]; o[SKY]=im[SKY]
    for y,x,v in STAR:
        if L_[y,x]<=1 and SKY[y,x]: o[y,x]=LAD[max(2,v-(1 if math.sin(s*2.3+x)>.3 else 0))]
    # 아치: 하늘 얼룩이 흐르고, 성 앞으로 안개
    A=(yy-68).clip(0,59); n=NA[A,(xx+int(s*6))%420]; u=np.where(n+(yy-80)*.006>.55,3,np.where(n+(yy-80)*.012<.3,1,2)); o[ARCH&~CAS]=LAD[u][ARCH&~CAS]; o[CAS]=LAD[0]
    n=NM[A,(xx-int(s*5))%360]+(yy-112)*.022; m=ARCH&(n>.42); o[m]=LAD[1][None]; n2=NM2[A,(xx+int(s*8))%300]+(yy-117)*.03; o[ARCH&(n2>.5)]=LAD[2]
    # 담쟁이: 바람이 왼쪽에서 오른쪽으로 지나감
    w=np.sin(s*1.9-xx/38.+CL*.35)+.35*np.sin(s*3.7+CL); d=np.where(w>.55,1,np.where(w<-.75,-1,0)); sx=np.clip(xx-d,0,W-1); k=IVY&IVY[yy,sx]; o[k]=a[yy,sx][k]
    # 빛 웅덩이: 줄마다 1px 흔들림 + 반짝임. 구름이 달을 가리면 한 단계 어두워짐
    dim=cover(t)>.12+RP*.018
    d=np.rint(1.1*np.sin(s*2.4-yy*.8)).astype(int); sx=np.clip(xx-d,0,W-1); L2=np.where(FLO[yy,sx],lv[yy,sx],-1); near=FLO|(L2>=2); L2=np.where((L2<2)&FLO,2,L2); tw=np.sin(s*3+RP); L2=L2+(tw>.8)-(tw<-.72); L2-=((xx<200)&dim); k=near&(yy>158)&(L2>=1); o[k]=LAD[np.clip(L2,1,6)][k]
    d=np.rint(1.3*np.sin(s*1.7+yy*1.3)).astype(int); sx=np.clip(xx-d,0,W-1); L3=np.where(POOL[yy,sx],lv[yy,sx],lv); tw=np.sin(s*2.2+RP+xx*.25); L3=L3+(tw>.86)*2-(tw<-.8); o[POOL]=LAD[np.clip(L3,0,6)][POOL]
    for x,y,p,T_ in DR:                                                                     # 분수에 떨어지는 물방울과 고리
        v=(t+p)%T_
        if v<16: o[y-18+int(18*(v/16)**2),x]=LAD[5]
        elif v<44:
            r=(v-16)/28*8+1; e=np.abs(np.hypot((xx-x),(yy-y)*3)-r)<.7; o[e&POOL]=LAD[4 if v<30 else 3]
    for x,y,vx,vy,p,c in LEAF:
        X=int(x+vx*s+4*math.sin(s*1.6+p))%W; Y=int((y+vy*s)%176); col=[(63,71,74),(46,57,62),(59,80,126)][c]; o[Y,X]=col
        if math.sin(s*5+p)>0: o[Y,(X+1)%W]=col
    return o.astype(np.uint8)
def chand():
    """샹들리에: 촛불만 네 모양으로(불꽃 자리의 색만 옮김)"""
    c=np.array(Image.open(P+'props/chandelier.png').convert('RGBA')); r_,g_,b_=[c[...,i].astype(int) for i in range(3)]; f=(c[...,3]>0)&(r_>150)&(r_-b_>30); l,k=N.label(f,E8); R=[]
    for v in range(4):
        o=c.copy()
        for i in range(1,k+1):
            m=l==i; ys,xs=np.nonzero(m); u=(v+i*3)%4; y0=ys.min()
            if u==0: continue
            for y in((y0,) if u<3 else (y0,)):                                                          # 끝 세 줄만: 왼쪽 / 오른쪽 / 낮게
                c_=xs[ys==y]; 
                if u==3:
                    if y<y0+1: o[y,c_]=0
                elif len(c_)<=2:
                    o[y,c_]=0; o[y,c_+(-1 if u==1 else 1)]=c[y,c_]
        R.append(Image.fromarray(o))
    return R
if __name__=='__main__':
    import sys,os
    if len(sys.argv)>1:
        k,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('fr',exist_ok=True)
        for i in range(k,150,n): Image.fromarray(frame(i*4)).save(f'fr/{i:03d}.png')
    else:
        v=a.copy(); v[SKY]=(200,60,60); v[ARCH]=(60,200,60); v[CAS]=(20,110,20); v[IVY]=(230,200,40); v[FLO]=(255,0,255); v[POOL]=(0,255,255)
        Image.fromarray(np.concatenate([np.concatenate([v.astype(np.uint8),frame(0)],1),np.concatenate([frame(240),frame(560)],1)])).resize((1536,864),0).save('sc.png')
        c=Image.open(P+'props/chandelier.png').convert('RGBA'); R=chand(); b=Image.new('RGBA',(42*4,55),(60,70,90,255)); [(b.alpha_composite(m,(42*i,0)),m.save(f'ch{i}.png')) for i,m in enumerate(R)]; b.crop((0,30,168,55)).resize((168*9,225),0).save('ch.png'); print([round(cover(t),2) for t in range(0,601,60)])
