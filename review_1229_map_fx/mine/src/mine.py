"""채굴장(MapDig) 화로 불·흙먼지 시안(12/29, 생성 0). usage: python mine.py <출력 폴더>
불 = 이미 쓰는 횃불 그림(torch_flame_head_m)을 빈 쇠 화로의 쇠살 뒤에 넣음 + 빛 일렁임(기존 기능).
흙먼지 = 뒷벽 바위 턱에서 가끔 가는 줄로 흘러 바닥에 닿기 전에 사라짐. 낙하 함정은 바닥 그림자와 돌로 알리므로 그림자·돌·착지는 넣지 않음."""
import sys,os,random,glob
import numpy as np
from PIL import Image
from scipy import ndimage as nd
B='C:/GameDev/BeltScrollGame/art_preview/'; BG=B+'maps/stage3/s3_tier_terraced_dig_bg.png'; H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
FX,FY=648,169; FF=10                                     # 불 그림 왼쪽 위(원본 px)
COL=[H('8f7650'),H('74603f'),H('574832')]; DF=12; PERIOD=36
# (x, 떨어지기 시작하는 y, 사라지는 y). 뒷벽만. 왼쪽 단 바닥은 y 148, 오른쪽 바닥은 y 230부터(아래층에서 싸울 때 화면은 y 130부터라 낮게 시작)
DUST=[(168,26,88),(560,100,214),(322,28,100),(478,95,212),(128,62,112),(630,105,206)]
LIGHT='light = SubResource("mine_light")\n'
def flame():
    bg=np.array(Image.open(BG).convert('RGB')).astype(int); o=[]
    for f in sorted(glob.glob(B+'vfx/torch_flame_head_m/f*.png')):
        a=np.array(Image.open(f).convert('RGBA')); h,w=a.shape[:2]; b=bg[FY:FY+h,FX:FX+w]; yy=np.arange(h)[:,None]+FY
        bar=(b.max(-1)>78)&(yy>=178); L,n=nd.label(bar,np.ones((3,3))); bar&=np.isin(L,[i for i in range(1,n+1) if (L==i).sum()>3]); a[bar]=0; o.append(Image.fromarray(a))          # 쇠살은 불 앞에
    return o
def dust():
    """[(왼쪽 위 x, y, [RGBA|None])]"""
    o=[]; n=PERIOD*DF
    for i,(x,y0,y1) in enumerate(DUST):
        R=random.Random(20+i); h=y1-y0; w=13; fr=[None]*n; T=3.2; st=int(DF*(1.5+i*PERIOD/len(DUST))); G=[]
        for _ in range(44): G.append((R.uniform(0,T)*(R.random()**.5),R.gauss(0,1.1),R.uniform(.55,1.0),R.choice((0,1,1,2)),R.uniform(26,38)))
        for t in range(int((T+3.5)*DF)):
            im=Image.new('RGBA',(w,h)); k=0
            for b,dx,life,c,v in G:
                s=t/DF-b
                if s<0: continue
                y=v*s+14*s*s; q=y/h
                if q>=life: continue
                X=round(6+dx*(1+q*1.4)); c=min(2,c+(q>life*.7))
                if 0<=X<w: im.putpixel((X,int(y)),(*COL[c],255)); k+=1
            fr[(st+t)%n]=im if k else None
        o.append((x-6,y0,fr))
    return o
def anims(ox):
    return [('mine_fire',FF,FX+ox,FY,flame(),-7,LIGHT)]+[(f'mine_dust_{i}',DF,x+ox,y,fr,-7,'') for i,(x,y,fr) in enumerate(dust())]
def at(im,F,D,s):
    im.alpha_composite(F[int(s*FF)%len(F)],(FX,FY))
    for x,y,fr in D:
        f=fr[int(s*DF)%len(fr)]
        if f: im.alpha_composite(f,(x,y))
if __name__=='__main__':
    O=sys.argv[1].rstrip('/')+'/'; os.makedirs(O,exist_ok=True); bg=Image.open(BG).convert('RGBA'); F=flame(); D=dust(); n=PERIOD*DF
    act=[sum(fr[t] is not None for *_,fr in D) for t in range(n)]; px=[sum(int((np.array(fr[t])[...,3]>0).sum()) for *_,fr in D if fr[t]) for t in range(n)]
    print('먼지',len(D),'주기',PERIOD,'동시 평균 %.2f 최대 %d'%(np.mean(act),max(act)),'한 장 알갱이 최대',max(px))
    S=Image.new('RGB',(1152,1296))
    for j,s in enumerate((3.0,9.3)):
        im=bg.copy(); at(im,F,D,s); x=(0,384)[j]; S.paste(im.crop((x,0,x+384,216)).resize((1152,648),0).convert('RGB'),(0,j*648))
    S.save(O+'_chk.png'); Z=Image.new('RGB',(8*180,240)); 
    for j in range(8): im=bg.copy(); at(im,F,[],j/10); Z.paste(im.crop((638,160,668,200)).resize((180,240),0).convert('RGB'),(j*180,0))
    Z.save(O+'_fire.png')
