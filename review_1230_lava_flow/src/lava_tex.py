"""흐르는 용암 재료 만들기(생성 0). 출력 = C:/temp/lavafx/tex (Godot 미리보기와 render_check.py가 같이 읽음)
용암 바닥을 원근으로 펼친 뒤 줄마다 화면 px로 구워 둔다. 줄 y의 한 바퀴 길이 L(y)만 다르고 도는 시간은 같다 → 먼 쪽이 느리고 이음새 없음.
flow.png  R=녹은 결 A, G=녹은 결 B, B=껍질(0=없음, 아니면 색 번호*12)   rows.png = 줄별 L   pal.png = 색"""
import numpy as np, json
from PIL import Image
from scipy.ndimage import label
O='C:/temp/lavafx/tex/'; N='C:/GameDev/BeltScrollGame-art-assets/review_1230_stage6_art/native/'
import sys
WIDE='wide' in sys.argv      # 768칸보다 넓은 맵: 지평선을 멀리 → 양 끝 껍질이 덜 누움
Y0,Y1,HZ,NEAR=213,329,(0 if WIDE else 100),2000
PAL=['1c1010','311411','3f1813','4e1c14','552319','622215','752313','8d2610','a1280d','b22f0d','c3380f','cb3d10','d54311','db4512','e05415','e76219','f08a24','ffc04a']
pal=np.array([[int(h[i:i+2],16) for i in(0,2,4)] for h in PAL],np.uint8)
ys=np.arange(Y0,Y1); s=(ys-HZ)/(Y1-1-HZ); L=np.round(NEAR*s).astype(int)
P=32.0                                  # 한 바퀴의 가로 길이(판 단위)
def rnd(ix,iz,k): 
    v=np.sin(ix*127.1+iz*311.7+k*74.7)*43758.5453; return v-np.floor(v)
def noise(X,Z,px,k):                    # X 주기 px(정수)
    i=np.floor(X);j=np.floor(Z);f=X-i;g=Z-j;f=f*f*(3-2*f);g=g*g*(3-2*g)
    a=lambda di,dj:rnd((i+di)%px,j+dj,k)
    return (a(0,0)*(1-f)+a(1,0)*f)*(1-g)+(a(0,1)*(1-f)+a(1,1)*f)*g
def fbm(U,Z,px,fz,k): return sum(noise(U*px*2**o,Z*fz*2**o,px*2**o,k+o)*w for o,w in((0,.5),(1,.3),(2,.2)))
def build():
    W=L.max(); x=np.arange(W)[None,:].repeat(len(ys),0); U=(x+.5)/L[:,None]; S=s[:,None].repeat(W,1); Z=(12.93 if WIDE else 9.0)/S; Yv=ys[:,None].repeat(W,1)
    # 녹은 용암: 가로로 긴 결 둘(속도가 달라 겹치며 일렁임)
    A=fbm(U,Yv/1.0,46,.30,1); B=fbm(U,Yv/1.0,60,.42,9)
    # 껍질: 보로노이 판 + 금
    wx=(fbm(U,Z,40,1.6,20)-.5)*.9; wz=(fbm(U,Z,40,1.6,30)-.5)*.8
    X=U*P+wx; Zz=Z*1.05+wz; ci=np.floor(X);cj=np.floor(Zz); F1=np.full(X.shape,9.);F2=F1.copy();ID=np.zeros(X.shape)
    for di in(-1,0,1):
        for dj in(-1,0,1):
            a=(ci+di)%P;b=cj+dj; d=np.hypot(ci+di+.15+.7*rnd(a,b,41)-X,b+.15+.7*rnd(a,b,42)-Zz)
            m=d<F1; F2=np.where(m,F1,np.minimum(F2,d)); ID=np.where(m,rnd(a,b,43),ID); F1=np.where(m,d,F1)
    e=F2-F1; cover=fbm(U,Z,14,.9,50); g=fbm(U,Yv,90,.5,60)
    near=np.clip((Yv-272)/40,0,1)                                  # 가까운 쪽일수록 껍질이 많음(바탕 그림과 같은 구성)
    want=.26+.80*near; on=(ID*.55+cover*.75)<want
    c=np.zeros(X.shape,int); lim=.055+.03*near
    body=on&(e>lim); shade=5.6+5*(ID-.5)+(g-.5)*7-3.2*near
    c=np.where(body,np.clip(np.round(shade),1,8),0)
    c=np.where(body&(e<lim+.09),np.clip(c+2,5,9),c)                 # 판 테두리는 달아오른 색
    c=np.where(on&~body&(e<lim)&(near>.25),np.where(e<lim*.5,15,13),c)  # 판 사이 금
    # 먼 쪽: 납작한 검은 조각만 드문드문
    far=Yv<272+(ID-.5)*34; sk=fbm(U,Yv,30,.22,70); fl=far&(sk>.66)&(Yv>222); c=np.where(far,0,c); c=np.where(fl,np.where(sk>.72,4,np.where(sk>.69,6,8)),c)
    # 끊어진 1~3칸 부스러기는 지움
    for v in(c>0,):
        lb,n=label(v); sz=np.bincount(lb.ravel()); c=np.where((sz[lb]<5)&v,0,c)
    q=lambda f:np.clip((f-f.min())/(f.max()-f.min())*255,0,255)
    out=np.stack([q(A),q(B),c*12],-1).astype(np.uint8); out[x>=L[:,None]]=0
    return out
def lava_mask(n):
    a=np.array(Image.open(N+n+'.png').convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=np.zeros(r.shape,bool)
    if n=='lava':
        top=np.array([next(y for y in range(210,240) if r[y,x]>150 and r[y,x]-g[y,x]>95) for x in range(a.shape[1])]); 
        for x,t in enumerate(top): m[t:,x]=1
    else:
        h=(r>125)&(r-g>75)&(np.arange(329)[:,None]>298); 
        for x in range(230,545):
            q=np.where(h[:,x])[0]
            if len(q): m[q[0]:,x]=1
        lb,k=label(m); m=lb==np.argmax(np.bincount(lb.ravel())[1:])+1
    return m
if __name__=='__main__':
    sfx='_wide' if WIDE else ''; Image.fromarray(build()).save(O+f'flow{sfx}.png'); Image.fromarray(pal[None]).save(O+'pal.png')
    r=np.zeros((len(L),1,3),np.uint8); r[:,0,0]=L//256; r[:,0,1]=L%256; Image.fromarray(r).save(O+f'rows{sfx}.png')
    for n in('lava','bridge'):
        m=lava_mask(n); d=np.where(m,np.clip(np.arange(329)[:,None]-m.argmax(0),0,255),0); Image.fromarray(np.stack([m*255,d,m*0],-1).astype(np.uint8)).save(O+n+'_mask.png'); w=np.where(m.any(0))[0]; print(n,m.sum(),'x',w.min(),w.max(),'top',m.argmax(0)[w].min(),m.argmax(0)[w].max())
    print('L',L.min(),L.max())
