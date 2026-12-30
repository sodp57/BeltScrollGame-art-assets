"""헬 하운드 대기 8장(생성 0): 지금 대기 첫 장의 픽셀을 세로로 밀어 숨·머리·꼬리·턱을 움직임. 0번 = 원본 그대로"""
import sys,json,math; sys.path.insert(0,'C:/temp/ek2'); sys.path.insert(0,'C:/temp/fix0')
from rev import *; import numpy as np
S0=Image.open('C:/temp/hnd/idle_old0.png').convert('RGBA'); A0=np.array(S0); H,W=A0.shape[:2]; OUT=(6,2,26,255)
MS=[170,170,190,210,170,170,190,190]; T=8
def w(t,lag=0.): f=lambda u:.5-.5*math.cos(2*math.pi*u/T)-.18*math.sin(4*math.pi*u/T); return f(t-lag)-f(-lag)   # 들숨 오름, 날숨 가라앉음
# 부위별 (x, 오르는 칸, 늦음)
KX=[64,88,100,112,122,134,141,150,165]; KA=[1.2,1.2,2.2,3.6,4.4,4.4,3.6,3.2,3.2]; KL=[.3,.3,.2,.1,0,.1,.8,1.1,1.2]
GX=[64,79,80,92,101,102,118,119,136,137,165]; G0=[150,150,112,109,108,106,106,116,116,122,122]; G1=[160,160,127,126,126,126,126,141,141,134,134]
def frame(t):
    a=A0.copy(); 
    # 턱: 아래턱을 끝으로 갈수록 더 벌림
    jaw=5.2*max(0,w(t,1.6)+w(0,0)) if t else 0
    if jaw:
        b=a.copy()
        for x in range(150,161):
            d=int(round(jaw*min(1,(x-148)/8))); y0=117
            if d<=0: continue
            seg=a[y0:123,x].copy(); 
            under=a[123:123+d,x].copy()
            for y in range(y0,y0+d): b[y,x]=a[116,x] if a[116,x,3] else a[115,x]
            m=seg[:,3]>0
            for i,v in enumerate(seg):
                if m[i]: b[y0+d+i,x]=v
        a=b
    o=np.zeros_like(a); src=np.full((H,W),-1); ys=np.arange(H)
    for x in range(60,168):
        amp=np.interp(x,KX,KA); lag=np.interp(x,KX,KL); s=amp*w(t,lag)
        if x<90:
            q=(90-x)/26; ph=1.3*q; s+=5.*q**1.4*(math.sin(2*math.pi*t/T-ph)-math.sin(-ph))
        s=round(s); g0,g1=np.interp(x,GX,G0),np.interp(x,GX,G1)
        if jaw and 148<=x<=161: g0=127
        D=s*np.clip((g1-ys)/(g1-g0),0,1); pos=ys-D
        Y=np.clip(np.round(np.interp(ys,pos,ys)).astype(int),0,H-1); o[:,x]=a[Y,x]; src[:,x]=Y
    # 새로 드러난 가장자리만 외곽선 색으로
    def edge(z): m=z[...,3]>0; p=np.pad(m,1); return m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    ea=edge(a); eo=edge(o)
    for y,x in zip(*np.where(eo)):
        if src[y,x]>=0 and not ea[src[y,x],x]: o[y,x]=OUT
    return Image.fromarray(o)
F=[frame(t) for t in range(T)]
if __name__=='__main__':
    assert np.array_equal(np.array(F[0]),A0)
    from grid import grid; P=[]
    for i,f in enumerate(F): p=f'C:/temp/hnd/n{i}.png'; f.save(p); P.append(p)
    grid(P,'C:/temp/hnd/idle8.png',5,4,(60,58,168,152))
    for i,f in enumerate(F):
        a=np.array(f)[...,3]>0; tp=lambda x0,x1:int(min(np.argmax(a[:,x]) for x in range(x0,x1)))
        print(i,'등',tp(100,104),'어깨',tp(118,121),'머리',tp(144,150),'꼬리끝',tp(64,70),'턱',int(H-1-np.argmax(a[:128,150:158].any(1)[::-1])-32),'발 같음',bool((np.array(f)[142:]==A0[142:]).all()))
    O='C:/GameDev/BeltScrollGame-art-assets/review_1230_hell_hound/'; d=O+'frames/idle_new'; os.makedirs(d,exist_ok=True)
    for i,f in enumerate(F): f.save(f'{d}/f{i:02d}.png')
    m=[np.array(f)[...,3]>0 for f in F]
    json.dump(dict(ms=MS,total=sum(MS),back_top={str(i):{str(x):int(np.argmax(a[:,x])) for x in range(92,142,2)} for i,a in enumerate(m)},body_dy=[int(np.argmax(a[:,120])-np.argmax(m[0][:,120])) for a in m]),open(O+'frames/idle_new.json','w'),indent=0)
    old=tres('art_preview/hell_hound_frames.tres')['idle']; new=list(zip(F,MS)); B=(56,56,172,154); k=5; w_,h_=(B[2]-B[0])*k,(B[3]-B[1])*k; G=[]
    for t in range(0,sum(MS)*2,40):
        S=Image.new('RGBA',(w_*2,h_),(92,92,108,255)); D=ImageDraw.Draw(S)
        for i,(n,L) in enumerate((('OLD',old),('NEW',new))): S.alpha_composite(at(L,t,True).crop(B).resize((w_,h_),0),(i*w_,0)); D.text((i*w_+8,6),n,fill='yellow')
        G.append(S.convert('RGB').quantize(48))
    G[0].save(O+'idle_compare.gif',save_all=True,append_images=G[1:],duration=40,loop=0); shutil.copy('C:/temp/hnd/idle8.png',O+'idle_new_sheet.png'); shutil.copy('C:/temp/hnd/idle8.py',O+'idle8.py'); print(sum(MS),len(G),[len(set(c for c in f.get_flattened_data() if c[3])-set(c for q,_ in old for c in q.get_flattened_data())) for f in F])
