"""발판 밑선 테두리(rim_*), 물가(shore_*), 거품(bubble_*) 장 만들기. 테두리·물가 = 16장 반복, 거품 = 12장 한 번."""
import numpy as np
from PIL import Image
T='C:/temp/lavafx/tex/';N='C:/GameDev/BeltScrollGame-art-assets/review_1230_stage6_art/native/'
PAL=np.array(Image.open(T+'pal.png'))[0]; K=16
def wave(x,k,p1=17,p2=29,seed=0):       # 16장에 정확히 한 바퀴(왼쪽으로 흐름)
    a=2*np.pi*k/K; return np.sin(2*np.pi*x/p1+a+seed)*.6+np.sin(2*np.pi*x/p2+2*a+seed*2.3)*.5
def save(img,name,k):
    o=np.zeros(img.shape+(4,),np.uint8); m=img>0; o[m,:3]=PAL[img[m]]; o[m,3]=255; Image.fromarray(o).save(f'{T}{name}_{k:02d}.png')
PAD=6
def rim(n):
    a=np.array(Image.open(N+n+'.png'))[...,3]>0; H,W=a.shape
    bot=np.where(a.any(0),H-1-a[::-1].argmax(0),-1); bm=bot.max(); ok=bot>=bm-(10 if n.startswith('sink') else 8)
    sd=sum(map(ord,n))
    for k in range(K):
        g=np.zeros((H+PAD*2,W+PAD*2),int)
        for x in range(W):
            if not ok[x]: continue
            b=bot[x]+PAD; X=x+PAD; w=wave(x,k,seed=sd); up=int(np.round(.9+w*1.1))      # 용암이 돌을 0~2칸 핥음
            up=min(max(up,0),2)
            g[b-up,X]=16 if w>.15 else 15                                           # 밝은 테두리
            g[b-up+1:b+2,X]=14
            g[b+2,X]=12 if w>-.3 else 9
            w2=wave(x+7,k,23,37,sd+1)
            if w2>.35: g[b+4,X]=14                                                   # 떨어져 나가는 물결
            if w2<-.6: g[b+3,X]=8
        cols=np.where(ok)[0]; x0,x1=cols.min(),cols.max()
        for q in range(1,5):                                                       # 양끝을 감싸는 꼬리
            yl=bot[x0]+PAD;yr=bot[x1]+PAD
            if q<=3+int(wave(q,k)>0): g[yl+(q>2),x0+PAD-q]=15 if q<3 else 13; g[yr+(q>2),x1+PAD+q]=15 if q<3 else 13
        save(g,'rim_'+n,k)
def shore(n):
    m=np.array(Image.open(T+n+'_mask.png'))[...,0]>0; H,W=m.shape; xs=np.where(m.any(0))[0]; top=m.argmax(0)
    for k in range(K):
        g=np.zeros((H,W),int)
        for x in xs:
            w=wave(x,k,31,64); t=top[x]
            if n=='bridge' and (x<xs[0]+3 or x>xs[-1]-3): continue
            up=1 if w>.55 else 0
            g[t-up:t+1,x]=13 if up else 11
            g[t-up,x]=15 if w>.1 else (13 if w>-.5 else 10)
            if w<-.45: g[t+2,x]=12
        save(g,'shore_'+n,k)
def bubble():
    # 부풂 → 반짝 → 터짐(방울 셋) → 납작한 자국. 둥근 물결 없음
    S=[(1,1),(2,1),(3,2),(4,3),(5,4),(5,5),(5,5)]
    for name,f in(('bubble_l',1.),('bubble_s',.62)):
        for k in range(12):
            g=np.zeros((20,24),int); cx,cy=12,15
            if k<7:
                rx,h=[max(1,int(round(v*f))) for v in S[k]]
                for x in range(-rx,rx+1):
                    hh=int(round(h*np.sqrt(max(0,1-(x/(rx+.4))**2))))
                    for y in range(hh+1): g[cy-y,cx+x]=9 if (y==hh or abs(x)==rx) else 12
                if h>1:
                    g[cy-h+1,cx-max(1,rx//2)]=17; g[cy-h+1,cx-max(1,rx//2)+1]=16
                    if h>3: g[cy-h+2,cx-rx//2-1]=16
                g[cy+1,cx-rx:cx+rx+1]=15
            else:
                j=k-7; r=max(2,int(round(5*f)))
                if j<4:
                    for dx,vy in((-1.5,2.6),(.3,3.4),(1.6,2.2)):
                        x=cx+int(round(dx*f*(j+1)));y=cy-int(round((h0:=r*.8)+vy*f*(j+1)-.75*f*(j+1)**2))
                        if 0<=y<=cy: g[y,x]=17 if j<2 else 15
                    w=r+1-(j>2); g[cy,cx-w:cx+w+1]=15 if j<2 else 13; g[cy,cx-w//2:cx+w//2+1]=7 if j<3 else 10
                    if j==0: g[cy-2:cy,cx-r]=15; g[cy-2:cy,cx+r]=15
            save(g,name,k)
if __name__=='__main__':
    for n in('big384_1','sink384_1','mid384_1','drift384_1','sink384_4'): rim(n)
    shore('lava');shore('bridge');bubble()
    # 반복 확인: 장과 장 사이 변화량이 15→0에서도 같은지
    for n in('rim_big384_1','shore_lava'):
        f=[np.array(Image.open(f'{T}{n}_{k:02d}.png')).astype(int) for k in range(K)]; d=[(f[k]!=f[(k+1)%K]).any(-1).sum() for k in range(K)]; print(n,'장 사이 변한 칸',min(d),max(d),'끝→처음',d[-1])
