"""늪 웅덩이 물결·거품 시안(12/29, 생성 0). usage: python swamp.py <출력 폴더>
물결 = 웅덩이마다 반복 애니메이션 하나(웅덩이 그림 안에만), 거품 = 자리마다 하나. 주기가 모두 40초이고 5초씩 어긋나 맵 전체에서 한 번에 하나만 나옴.
진흙 함정은 거품 서너 개와 둥근 물결로 알아보므로, 장식에는 둥근 물결을 쓰지 않음."""
import sys,os,math,random
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
B='C:/GameDev/BeltScrollGame/art_preview/'; BG=B+'maps/stage2/s2_swamp_wide_bg.png'; H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
# 어두운 두 색은 맵 그림의 색, 밝은 색 하나만 새 색. 진흙 함정의 거품(#742026)보다 어둡다
C=dict(L=H('5a1820'),M=H('470e15'),D=H('2c0a10')); WF,WN=6,48; BF=10
MUD=(120,242,260,282)                                                  # 느려지는 진흙 함정(5570,786 가운데, 420x120)
PERIOD=40   # 초
BUB=[(196,124),(231,184),(246,121),(40,222),(345,276),(232,331),(206,122),(222,366)]   # 나오는 순서. (196,124)·(246,121)·(206,122) = 울타리 뒤 연못
b3=('.DDD.','DLMMD','DMMMD'); POSE=dict(a=('DD',),b=('.DD.','DLMD'),c=b3,d=('.DDD.','DMLMD','DMMMD'),p=('D.L.D','.D.D.'),r=('D...D',))
def masks():
    a=np.array(Image.open(BG).convert('RGB')).astype(int); L,n=nd.label((a[...,0]>55)&(a[...,1]<30)&(a[...,2]<40)); o=[]
    for i,s in enumerate(nd.find_objects(L),1):
        m=L==i; y,x=s
        if m.sum()<150 or (x.start>310 and y.stop<150): continue   # 작은 얼룩, 나무 구멍 속 붉은 벽은 물이 아님
        if x.start<MUD[2] and x.stop>MUD[0] and y.start<MUD[3] and y.stop>MUD[1] and m[MUD[1]:MUD[3],MUD[0]:MUD[2]].sum()>20: continue   # 함정 자리 웅덩이는 비움
        o.append((x.start,y.start,m[s]))
    q=(a==np.array(H('370b13'))).all(-1); q[:100]=q[136:]=False; q[:,:172]=q[:,260:]=False; q=nd.binary_opening(q,np.ones((1,3)))   # 울타리 뒤 연못(더 어두운 물)
    y,x=np.where(q); o.append((x.min(),y.min(),q[y.min():y.max()+1,x.min():x.max()+1])); return o
def waves(ms):
    """웅덩이마다 (x, y, [RGBA 장])"""
    out=[]
    for n,(X,Y,m) in enumerate(ms):
        h,w=m.shape; yy,xx=np.mgrid[:h,:w]; e=nd.binary_erosion(m,np.ones((1,3)))&nd.binary_erosion(m,np.ones((3,1))); fr=[]
        for t in range(WN):
            q=2*math.pi*t/WN; p=n*1.7
            v=np.sin(xx*2*math.pi/23+yy*1.9+p-q)+np.sin(xx*2*math.pi/37-yy*1.1+p*2+q)+.5*np.sin(yy*.8+p+q)
            f=np.zeros((h,w,4),np.uint8); row=(yy+Y)%3==0
            f[(v>1.4)&row&e]=(*C['L'],255); f[(v<-1.45)&row&e]=(*C['D'],255); fr.append(Image.fromarray(f))
        out.append((X,Y,fr))
    return out
def pose(k):
    r=POSE[k]; im=Image.new('RGBA',(len(r[0]),len(r)))
    for y,s in enumerate(r):
        for x,c in enumerate(s):
            if c!='.': im.putpixel((x,y),(*C[c],255))
    return im
def bubbles():
    """자리마다 (x, 물 y, [자세|None])"""
    o=[]; n=PERIOD*BF
    for i,(x,y) in enumerate(BUB):
        g=['a']*3+['b']*4+['c']*(4+i%3)+['d']*3+['c']*(3+i%2)+['p']+['r']*3; k=20+i*n//len(BUB); o.append((x,y,[None]*k+g+[None]*(n-k-len(g))))
    return o
def put(im,x,y,k): l=pose(k); im.alpha_composite(l,(x-l.width//2,y-l.height+(1 if k=='r' else 0)))
def at(im,W,U,sec):
    for X,Y,fr in W: im.alpha_composite(fr[int(sec*WF)%WN],(X,Y))
    for x,y,f in U:
        k=f[int(sec*BF)%len(f)]
        if k: put(im,x,y,k)
if __name__=='__main__':
    O=sys.argv[1].rstrip('/')+'/'; os.makedirs(O,exist_ok=True); bg=Image.open(BG).convert('RGBA'); ms=masks(); W=waves(ms); U=bubbles()
    full=np.zeros((384,384),bool)
    for X,Y,m in ms: full[Y:Y+m.shape[0],X:X+m.shape[1]]|=m
    ink=[];act=[]
    for s in range(0,PERIOD*BF):
        im=Image.new('RGBA',bg.size); at(im,[],U,s/10); A=np.array(im)[...,3]>0; ink.append((A&~full).sum()); act.append(sum(bool(f[s%len(f)]) for *_,f in U))
    ww=[sum((np.array(fr[t])[...,3]>0).sum() for *_,fr in W)/full.sum() for t in range(0,WN,6)]
    print('웅덩이',len(W),'거품 자리',len(U),'주기',[round(len(f)/BF,1) for *_,f in U],'웅덩이 밖 거품 픽셀',max(ink),'동시 거품 평균 %.1f 최대 %d'%(np.mean(act),max(act)),'물결 면적 %.0f%%'%(100*np.mean(ww)))
    # 확대 확인표
    S=Image.new('RGB',(1152,1152))
    for j,s in enumerate((0,2,4,6)): im=bg.copy(); at(im,W,U,s+6.0); [put(im,x,y,k) for (x,y,_),k in zip(U,'bcdprcdc')]; S.paste(im.crop((160,90,352,282)).resize((576,576),0).convert('RGB'),(j%2*576,j//2*576))
    S.save(O+'_chk.png')
