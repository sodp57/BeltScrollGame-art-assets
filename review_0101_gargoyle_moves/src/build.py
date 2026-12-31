from PIL import Image,ImageDraw
import numpy as np,json,os,shutil,math,random
from scipy import ndimage as nd
from pal import fix,PAL,RED
PAW=0
W,H,F=192,160,150
OFF={'walk':(48,60),'idle':(48,60),'claw':(32,60),'claw2':(32,60),'claw3':(32,60),'sit':(32,60),'hurt':(32,60),'fall':(32,60),'up':(32,60),'fly':(24,32),'dive':(16,24),'land':(8,10)}
OPEN=('fly','dive','land')
hx=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
S4=np.ones((3,3))
def load(n,i):
    im=Image.open(f'raw/{n}/{i:02d}.png').convert('RGBA'); a=np.array(im); c=a[...,:3].astype(int); m=a[...,3]>127
    # 흰 베기 궤적: 밝은 무채색 덩어리와 거기에 붙은 끝 조각
    y,x=np.mgrid[:a.shape[0],:a.shape[1]]; cut=np.zeros_like(m)
    if (n,i)==('claw2',7): cut=((x>=104)&(y<80))|(y<34)|((c.min(-1)>200)&(x>=100))|(x>=119)
    if (n,i)==('hurt',2): cut=((x>=89)&(y<82))|(x>=98)
    if (n,i)==('land',3): cut=(x<64)&(y>=127)
    if (n,i)==('land',4): cut=(x<59)&(y>=124)
    a[cut]=0
    if (n,i)==('land',3):   # 돌에 가린 뒷발: 같은 자리에 디딘 다음 장의 발
        q=np.array(Image.open('raw/land/05.png').convert('RGBA')); dx=PAW; b=(x>=56)&(x<=76)&(y>=126); a[b]=np.roll(q,dx,1)[b]
    if n in('hurt',):   # 놀란 흰 눈 → 붉은 눈
        e=m&(c[...,0]>190)&(c[...,0]-c[...,2]>12); a[e]=(*RED[0],255)
    g=np.array(fix(Image.fromarray(a))); m=g[...,3]>0
    l,k=nd.label(m,S4); 
    if k>1:
        s=nd.sum(m,l,range(1,k+1)); g[(l!=1+int(np.argmax(s)))]=0
    if n in OPEN:
        k0=g.copy(); g=membrane(g)
        if (n,i)==('land',3): g[104:]=k0[104:]
    O=Image.new('RGBA',(W,H)); O.paste(Image.fromarray(g),OFF[n])
    if (n,i)==('fly',7):   # 화면 밖으로 잘린 날개 끝을 뾰족하게 이음
        z=np.array(O); X=OFF[n][0]+143; ys=np.nonzero(z[:,X,3])[0]; t0,b0=ys.min(),ys.max(); N=11
        for k in range(1,N):
            t=t0-k*.35; b=b0-(b0-t0+3)*(k/N)**.8-k*.2; t,b=int(round(t)),int(round(b)); xx=X+k
            if b<t: b=t
            z[t:b+1,xx]=(*hx('343a58'),255); z[t,xx]=(2,2,11,255); z[b,xx]=(2,2,11,255)
            if b-t>=3: z[b-1,xx]=(*hx('9eabb2'),255)
        O=Image.fromarray(z)
    return O
FX={('claw2',7),('hurt',1),('hurt',2)}
def membrane(g):
    m=g[...,3]>0; key=g[...,0].astype(int)*65536+g[...,1].astype(int)*256+g[...,2]
    for h in('9eabb2','b1bbbf','8b97a2','7e8997','667185'):
        l,k=nd.label(m&(key==int(h,16)))
        if not k: continue
        s=nd.sum(m,l,range(1,k+1))
        for j in range(k):
            if s[j]>=52: g[l==j+1,:3]=hx('343a58')
    # 막 안에 남은 밝은 점
    mem=(g[...,0]==0x34)&(g[...,1]==0x3a)&m; dark=np.isin(key,[int(h,16) for h in('1b1f36','262a48')])
    lab,k=nd.label(m&~mem&(g[...,:3].sum(-1)>150))
    for j in range(1,k+1):
        q=lab==j
        if q.sum()<=7:
            ring=nd.binary_dilation(q,S4)&~q
            if mem[ring].mean()>.45: g[q,:3]=hx('343a58')
    return g
def shift(im,dx,dy): O=Image.new('RGBA',(W,H)); O.paste(im,(dx,dy)); return O
def ground(im): b=im.getbbox(); return shift(im,0,F-b[3])
def gray(im,k=1.0):
    a=np.array(im); m=a[...,3]>0; q=a[...,:3].astype(float); red=m&(q[...,0]-q[...,2]>25)
    l=(q@np.array([.3,.59,.11]))[...,None]; s=q*.35+l*np.array([1,1,1.02])*.65; s[red]=(14,15,24); a[...,:3]=np.where(m[...,None],(q*(1-k)+s*k).round(),0); return Image.fromarray(a.astype('uint8'))
